"""KOÜBANK V0.3 private presentation gateway; simulation engine remains client-side."""
import os
from pathlib import Path
from secrets import compare_digest
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials

ROOT = Path(__file__).resolve().parent
ASSETS = {
    "index.html": "text/html",
    "content.js": "text/javascript",
    "academy.js": "text/javascript",
    "app.js": "text/javascript",
}
app = FastAPI(title="KOÜBANK V0.3", docs_url=None, redoc_url=None, openapi_url=None)
basic = HTTPBasic(auto_error=False, realm="KOUBANK Demo")

def config():
    user = os.environ.get("KOUBANK_DEMO_USERNAME", "demo")
    password = os.environ.get("KOUBANK_DEMO_PASSWORD", "")
    # No default password. The service fails closed on absent/weak configuration.
    valid = bool(user and len(password) >= 16 and user.isascii() and password.isascii()
                 and all(c.isprintable() for c in user + password) and ":" not in user)
    return user, password, valid

@app.middleware("http")
async def response_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Robots-Tag"] = "noindex, nofollow, noarchive"
    return response

def authorize(credentials: HTTPBasicCredentials | None = Depends(basic)):
    user, password, valid = config()
    if not valid:
        raise HTTPException(status_code=503, detail="Demo access is not configured.")
    supplied_user = credentials.username if credentials else ""
    supplied_password = credentials.password if credentials else ""
    username_ok = compare_digest(supplied_user.encode("utf-8"), user.encode("utf-8"))
    password_ok = compare_digest(supplied_password.encode("utf-8"), password.encode("utf-8"))
    if not (username_ok and password_ok):
        raise HTTPException(status_code=401, detail="Demo access requires authorization.",
                            headers={"WWW-Authenticate": 'Basic realm="KOUBANK Demo"'})

@app.get("/healthz", include_in_schema=False)
def health():
    ready = config()[2] and all((ROOT / item).is_file() for item in ASSETS)
    return JSONResponse({"status": "ok" if ready else "not_ready"},
                        status_code=200 if ready else 503)

@app.get("/", dependencies=[Depends(authorize)], include_in_schema=False)
def home():
    return FileResponse(ROOT / "index.html", media_type=ASSETS["index.html"])

@app.get("/{filename}", dependencies=[Depends(authorize)], include_in_schema=False)
def asset(filename: str):
    if filename not in ASSETS:
        raise HTTPException(status_code=404, detail="Not found.")
    return FileResponse(ROOT / filename, media_type=ASSETS[filename])

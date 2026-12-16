"""KOUBANK V0.3 public educational simulation."""
from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse

ROOT = Path(__file__).resolve().parent

ASSETS = {
    "index.html": "text/html",
    "content.js": "text/javascript",
    "academy.js": "text/javascript",
    "app.js": "text/javascript",
}

app = FastAPI(
    title="KOUBANK V0.3",
    docs_url=None,
    redoc_url=None,
    openapi_url=None
)

@app.middleware("http")
async def response_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Robots-Tag"] = "noindex, nofollow, noarchive"
    return response

@app.get("/healthz", include_in_schema=False)
def health():
    ready = all((ROOT / item).is_file() for item in ASSETS)
    return JSONResponse(
        {"status": "ok" if ready else "not_ready"},
        status_code=200 if ready else 503
    )

@app.api_route("/", methods=["GET", "HEAD"], include_in_schema=False)
def home():
    return FileResponse(
        ROOT / "index.html",
        media_type=ASSETS["index.html"]
    )

@app.get("/{filename}", include_in_schema=False)
def asset(filename: str):
    if filename not in ASSETS:
        raise HTTPException(status_code=404, detail="Not found.")
    return FileResponse(ROOT / filename, media_type=ASSETS[filename])

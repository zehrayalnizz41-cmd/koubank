"""Run using python -m unittest test_web.py (httpx required for testing)."""
import os
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from main import app, ASSETS

class WebServiceTests(unittest.TestCase):
    def setUp(self):
        self.old = {k: os.environ.get(k) for k in ("KOUBANK_DEMO_USERNAME", "KOUBANK_DEMO_PASSWORD")}
        os.environ["KOUBANK_DEMO_USERNAME"] = "demo"
        os.environ["KOUBANK_DEMO_PASSWORD"] = "OnlyTest-NotProduction-321"
        self.client = TestClient(app)
        self.auth = ("demo", "OnlyTest-NotProduction-321")
    def tearDown(self):
        for key, val in self.old.items():
            if val is None: os.environ.pop(key, None)
            else: os.environ[key] = val
        self.client.close()
    def test_access_gate(self):
        for path in ["/", *["/" + x for x in ASSETS]]:
            for auth in [None, ("demo", "wrong"), ("bad", self.auth[1])]:
                response = self.client.get(path, auth=auth)
                self.assertEqual(response.status_code, 401)
                self.assertIn("Basic", response.headers["WWW-Authenticate"])
                self.assertEqual(response.headers["Cache-Control"], "no-store")
            response = self.client.get(path, auth=self.auth)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.headers["X-Frame-Options"], "DENY")
            self.assertEqual(response.content, Path("index.html" if path == "/" else path[1:]).read_bytes())
    def test_unconfigured(self):
        for pw in ("", "short"):
            os.environ["KOUBANK_DEMO_PASSWORD"] = pw
            self.assertEqual(self.client.get("/", auth=self.auth).status_code, 503)
            self.assertEqual(self.client.get("/app.js", auth=self.auth).status_code, 503)
            self.assertEqual(self.client.get("/healthz").status_code, 503)
    def test_allowlist(self):
        for path in ("/main.py", "/requirements.txt", "/.gitignore", "/README.md", "/docs", "/openapi.json", "/test_web.py"):
            self.assertEqual(self.client.get(path, auth=self.auth).status_code, 404)
        self.assertEqual(self.client.get("/healthz").json(), {"status":"ok"})
if __name__ == "__main__":
    unittest.main()

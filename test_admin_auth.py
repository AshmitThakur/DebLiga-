import os
import tempfile
import unittest
from unittest.mock import patch

# Keep the app's start-up sync away from the real database file.
os.environ.setdefault("DATABASE_PATH", os.path.join(tempfile.mkdtemp(), "test.db"))

from fastapi.testclient import TestClient

from admin_auth import COOKIE_NAME
from main import app

WRITE_METHODS = {"POST", "PUT", "PATCH", "DELETE"}


@patch.dict(os.environ, {"ADMIN_PASSKEY": "test-passkey"})
class AdminAuthTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app, base_url="https://testserver")

    def test_every_write_route_refuses_visitors(self):
        paths = app.openapi()["paths"]
        checked = 0
        for path, methods in paths.items():
            if not path.startswith("/api/"):
                continue
            for method in methods:
                if method.upper() not in WRITE_METHODS:
                    continue
                url = path
                while "{" in url:
                    url = url[:url.index("{")] + "1" + url[url.index("}") + 1:]
                response = self.client.request(method.upper(), url, json={})
                self.assertEqual(response.status_code, 401, f"{method} {path}")
                checked += 1
        self.assertGreater(checked, 15)

    def test_reading_stays_public(self):
        for path in ("/", "/standings", "/speaker-rankings", "/schedule", "/api/teams"):
            self.assertEqual(self.client.get(path).status_code, 200, path)

    def test_made_up_cookies_are_refused(self):
        for name, value in (
            ("admin_access", "allowed"),
            (COOKIE_NAME, "allowed"),
            (COOKIE_NAME, "9999999999.deadbeef"),
            (COOKIE_NAME, "9999999999"),
        ):
            client = TestClient(app, base_url="https://testserver", cookies={name: value})
            self.assertEqual(client.post("/api/pools", json={"name": "X"}).status_code, 401)

    def test_wrong_passkey_gets_no_session(self):
        self.client.post("/admin", data={"passkey": "wrong"})
        self.assertNotIn(COOKIE_NAME, self.client.cookies)

    def test_right_passkey_can_write(self):
        self.client.post("/admin", data={"passkey": "test-passkey"})
        response = self.client.post("/api/pools", json={"name": "Practice"})
        self.assertEqual(response.status_code, 200)

    def test_changing_the_passkey_signs_admins_out(self):
        self.client.post("/admin", data={"passkey": "test-passkey"})
        with patch.dict(os.environ, {"ADMIN_PASSKEY": "new-passkey"}):
            response = self.client.post("/api/pools", json={"name": "Y"})
        self.assertEqual(response.status_code, 401)

    def test_admin_is_locked_when_no_passkey_is_set(self):
        with patch.dict(os.environ, {"ADMIN_PASSKEY": ""}):
            self.client.post("/admin", data={"passkey": ""})
            response = self.client.post("/api/pools", json={"name": "Z"})
        self.assertEqual(response.status_code, 401)


if __name__ == "__main__":
    unittest.main()

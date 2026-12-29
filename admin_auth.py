"""Admin sign-in: a passkey from the environment and a signed, expiring cookie."""
import hashlib
import hmac
import os
import secrets
import time

COOKIE_NAME = "admin_session"
SESSION_SECONDS = 8 * 60 * 60

# With no SESSION_SECRET set, sessions simply end when the server restarts.
_FALLBACK_SECRET = secrets.token_hex(32)


def _signature(expires: str) -> str:
    # The passkey is part of the key, so changing it signs every admin out.
    secret = os.getenv("SESSION_SECRET") or _FALLBACK_SECRET
    key = f"{secret}:{os.getenv('ADMIN_PASSKEY', '')}".encode()
    return hmac.new(key, expires.encode(), hashlib.sha256).hexdigest()


def passkey_matches(attempt: str) -> bool:
    """False when ADMIN_PASSKEY is unset, so a missing setting locks admin."""
    expected = os.getenv("ADMIN_PASSKEY", "")
    if not expected:
        return False
    return hmac.compare_digest(attempt.encode(), expected.encode())


def create_session() -> str:
    expires = str(int(time.time()) + SESSION_SECONDS)
    return f"{expires}.{_signature(expires)}"


def is_admin(request) -> bool:
    if not os.getenv("ADMIN_PASSKEY"):
        return False
    expires, _, signature = request.cookies.get(COOKIE_NAME, "").partition(".")
    if not (expires.isascii() and expires.isdigit()):
        return False
    if not hmac.compare_digest(signature.encode(), _signature(expires).encode()):
        return False
    return int(expires) > time.time()

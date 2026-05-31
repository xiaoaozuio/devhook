"""GitHub webhook verification."""

import hashlib
import hmac
from typing import Optional


def verify_signature(payload: bytes, signature: str, secret: Optional[str]) -> bool:
    """Verify GitHub webhook HMAC SHA256 signature."""
    if not secret:
        return True  # Skip verification if no secret configured

    if not signature.startswith("sha256="):
        return False

    expected = "sha256=" + hmac.new(
        secret.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(signature, expected)


def extract_event_type(headers: dict) -> Optional[str]:
    """Extract event type from GitHub headers."""
    return headers.get("x-github-event")

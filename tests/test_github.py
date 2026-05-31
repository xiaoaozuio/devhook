"""Tests for GitHub webhook verification."""

import pytest
import hmac
import hashlib
from devhook.github import verify_signature, extract_event_type


def test_verify_signature_valid():
    """Test valid signature verification."""
    payload = b'{"action": "opened"}'
    secret = "test-secret"
    signature = "sha256=" + hmac.new(
        secret.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()

    assert verify_signature(payload, signature, secret) is True


def test_verify_signature_invalid():
    """Test invalid signature."""
    payload = b'{"action": "opened"}'
    assert verify_signature(payload, "sha256=invalid", "test-secret") is False


def test_verify_signature_no_secret():
    """Test verification skipped when no secret."""
    payload = b'{"action": "opened"}'
    assert verify_signature(payload, "sha256=invalid", None) is True


def test_extract_event_type():
    """Test extracting event type from headers."""
    headers = {"x-github-event": "pull_request"}
    assert extract_event_type(headers) == "pull_request"


def test_extract_event_type_missing():
    """Test missing event type."""
    assert extract_event_type({}) is None

"""Tests for config loader."""

import pytest
from pathlib import Path
from devhook.config import load_config


def test_load_config(tmp_path):
    """Test loading config from YAML."""
    config_file = tmp_path / "config.yaml"
    config_file.write_text("""
server:
  host: "127.0.0.1"
  port: 9000
  secret: "my-secret"

routes:
  - name: "Test route"
    github:
      events: [pull_request]
      branches: [main]
    slack:
      webhook_url: "https://hooks.slack.com/test"
      channel: "#test"
""")

    config = load_config(config_file)

    assert config.server.host == "127.0.0.1"
    assert config.server.port == 9000
    assert config.server.secret == "my-secret"
    assert len(config.routes) == 1
    assert config.routes[0].name == "Test route"
    assert config.routes[0].github.events == ["pull_request"]
    assert config.routes[0].slack.webhook_url == "https://hooks.slack.com/test"


def test_load_config_env_var(monkeypatch, tmp_path):
    """Test environment variable expansion."""
    monkeypatch.setenv("TEST_SECRET", "env-secret")
    config_file = tmp_path / "config.yaml"
    config_file.write_text("""
server:
  secret: "${TEST_SECRET}"
""")

    config = load_config(config_file)
    assert config.server.secret == "env-secret"


def test_load_config_defaults():
    """Test default values."""
    from devhook.config import Config

    config = Config()
    assert config.server.host == "0.0.0.0"
    assert config.server.port == 8080
    assert config.server.secret is None
    assert config.routes == []

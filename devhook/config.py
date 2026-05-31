"""Configuration loader."""

import os
from pathlib import Path
from typing import Optional

import yaml

from devhook.models import Config, ServerConfig, Route, GitHubConfig, SlackConfig


def load_config(path: str | Path) -> Config:
    """Load config from YAML file."""
    path = Path(path)
    with open(path) as f:
        data = yaml.safe_load(f)

    # Expand env vars
    data = _expand_env_vars(data)

    server_cfg = ServerConfig(
        host=data.get("server", {}).get("host", "0.0.0.0"),
        port=data.get("server", {}).get("port", 8080),
        secret=data.get("server", {}).get("secret"),
    )

    routes = []
    for route_data in data.get("routes", []):
        github_cfg = GitHubConfig(
            events=route_data.get("github", {}).get("events", []),
            branches=route_data.get("github", {}).get("branches", []),
            actions=route_data.get("github", {}).get("actions", []),
            conclusion=route_data.get("github", {}).get("conclusion"),
        )
        slack_cfg = SlackConfig(
            webhook_url=route_data.get("slack", {}).get("webhook_url", ""),
            channel=route_data.get("slack", {}).get("channel", ""),
        )
        routes.append(Route(
            name=route_data.get("name", ""),
            github=github_cfg,
            slack=slack_cfg,
        ))

    return Config(server=server_cfg, routes=routes)


def _expand_env_vars(data):
    """Recursively expand ${VAR} in strings."""
    if isinstance(data, dict):
        return {k: _expand_env_vars(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [_expand_env_vars(item) for item in data]
    elif isinstance(data, str) and data.startswith("${") and data.endswith("}"):
        var_name = data[2:-1]
        return os.environ.get(var_name, "")
    return data

"""Data models."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class GitHubConfig:
    """GitHub webhook filter config."""
    events: list[str] = field(default_factory=list)
    branches: list[str] = field(default_factory=list)
    actions: list[str] = field(default_factory=list)
    conclusion: Optional[list[str]] = None


@dataclass
class SlackConfig:
    """Slack webhook config."""
    webhook_url: str
    channel: str


@dataclass
class Route:
    """Routing rule."""
    name: str
    github: GitHubConfig
    slack: SlackConfig


@dataclass
class ServerConfig:
    """Server config."""
    host: str = "0.0.0.0"
    port: int = 8080
    secret: Optional[str] = None


@dataclass
class Config:
    """App config."""
    server: ServerConfig = field(default_factory=ServerConfig)
    routes: list[Route] = field(default_factory=list)

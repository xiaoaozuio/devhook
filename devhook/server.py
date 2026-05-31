"""FastAPI server."""

import uvicorn
from fastapi import FastAPI, Request, HTTPException, Header

from devhook.config import load_config
from devhook.github import verify_signature
from devhook.slack import send_message, format_pr_message, format_issue_message, format_workflow_message


app = FastAPI()
_config = None


def set_config(cfg):
    """Set global config."""
    global _config
    _config = cfg


@app.on_event("startup")
async def startup():
    """Load config on startup."""
    global _config
    from pathlib import Path
    config_path = Path("config.yaml")
    if config_path.exists():
        _config = load_config(config_path)


@app.post("/webhook")
async def handle_webhook(
    request: Request,
    x_hub_signature_256: str | None = Header(None),
    x_github_event: str | None = Header(None),
    x_github_delivery: str | None = Header(None),
):
    """Handle incoming GitHub webhook."""
    if _config is None:
        raise HTTPException(status_code=500, detail="Config not loaded")

    payload = await request.body()

    # Verify signature
    if not verify_signature(payload, x_hub_signature_256 or "", _config.server.secret):
        raise HTTPException(status_code=401, detail="Invalid signature")

    event_type = x_github_event or "unknown"
    event_data = await request.json()

    # Process each matching route
    for route in _config.routes:
        if event_type in route.github.events or not route.github.events:
            await process_event(route, event_type, event_data)

    return {"status": "ok"}


async def process_event(route, event_type: str, event_data: dict):
    """Process event for a specific route."""
    message = None

    if event_type == "pull_request":
        message = format_pr_message(event_data, route.slack.channel)
    elif event_type == "issues":
        message = format_issue_message(event_data, route.slack.channel)
    elif event_type == "workflow_run":
        message = format_workflow_message(event_data, route.slack.channel)

    if message and route.slack.webhook_url:
        await send_message(route.slack.webhook_url, message)


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "ok"}


def run_server(host: str = "0.0.0.0", port: int = 8080):
    """Run the server."""
    global _config
    if _config:
        uvicorn.run(app, host=_config.server.host, port=_config.server.port)
    else:
        uvicorn.run(app, host=host, port=port)

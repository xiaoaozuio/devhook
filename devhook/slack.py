"""Slack webhook client."""

import httpx
from typing import Optional


async def send_message(webhook_url: str, message: dict) -> bool:
    """Send message to Slack webhook."""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            webhook_url,
            json=message,
            timeout=10.0,
        )
        return response.status_code == 200


def format_pr_message(event_data: dict, channel: str) -> dict:
    """Format pull request event as Slack message."""
    action = event_data.get("action", "")
    pr = event_data.get("pull_request", {})
    repo = event_data.get("repository", {})

    emoji = {
        "opened": "📝",
        "closed": "✅" if pr.get("merged") else "❌",
        "merged": "🔀",
    }.get(action, "📋")

    return {
        "channel": channel,
        "blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"{emoji} *PR {action.capitalize()}*\n"
                            f"*{pr.get('title', 'No title')}*\n"
                            f"Repo: {repo.get('full_name', '')}\n"
                            f"Author: @{pr.get('user', {}).get('login', '')}"
                }
            },
            {
                "type": "actions",
                "elements": [
                    {
                        "type": "button",
                        "text": {"type": "plain_text", "text": "View on GitHub"},
                        "url": pr.get("html_url", "")
                    }
                ]
            }
        ]
    }


def format_issue_message(event_data: dict, channel: str) -> dict:
    """Format issue event as Slack message."""
    action = event_data.get("action", "")
    issue = event_data.get("issue", {})
    repo = event_data.get("repository", {})

    emoji = {"opened": "📋", "closed": "✅"}.get(action, "📋")

    return {
        "channel": channel,
        "blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"{emoji} *Issue {action.capitalize()}*\n"
                            f"*{issue.get('title', 'No title')}*\n"
                            f"Repo: {repo.get('full_name', '')}\n"
                            f"Author: @{issue.get('user', {}).get('login', '')}"
                }
            },
            {
                "type": "actions",
                "elements": [
                    {
                        "type": "button",
                        "text": {"type": "plain_text", "text": "View on GitHub"},
                        "url": issue.get("html_url", "")
                    }
                ]
            }
        ]
    }


def format_workflow_message(event_data: dict, channel: str) -> dict:
    """Format workflow run event as Slack message."""
    workflow_run = event_data.get("workflow_run", {})
    repo = event_data.get("repository", {})
    conclusion = workflow_run.get("conclusion", "")

    emoji = {
        "success": "✅",
        "failure": "❌",
        "cancelled": "⚠️",
    }.get(conclusion, "⏳")

    return {
        "channel": channel,
        "blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"{emoji} *Workflow {conclusion or 'running'}*\n"
                            f"*{workflow_run.get('name', 'Unknown workflow')}*\n"
                            f"Repo: {repo.get('full_name', '')}\n"
                            f"Branch: {workflow_run.get('head_branch', '')}"
                }
            },
            {
                "type": "actions",
                "elements": [
                    {
                        "type": "button",
                        "text": {"type": "plain_text", "text": "View on GitHub"},
                        "url": workflow_run.get("html_url", "")
                    }
                ]
            }
        ]
    }

"""Tests for Slack message formatting."""

import pytest
from devhook.slack import format_pr_message, format_issue_message, format_workflow_message


def test_format_pr_message_opened():
    """Test PR opened message formatting."""
    event_data = {
        "action": "opened",
        "pull_request": {
            "title": "Add new feature",
            "html_url": "https://github.com/owner/repo/pull/1",
            "user": {"login": "testuser"}
        },
        "repository": {"full_name": "owner/repo"}
    }

    message = format_pr_message(event_data, "#test")

    assert message["channel"] == "#test"
    assert "📝" in message["blocks"][0]["text"]["text"]
    assert "PR Opened" in message["blocks"][0]["text"]["text"]
    assert "Add new feature" in message["blocks"][0]["text"]["text"]


def test_format_pr_message_merged():
    """Test PR merged message formatting."""
    event_data = {
        "action": "closed",
        "pull_request": {
            "title": "Fix bug",
            "html_url": "https://github.com/owner/repo/pull/2",
            "user": {"login": "developer"},
            "merged": True
        },
        "repository": {"full_name": "owner/repo"}
    }

    message = format_pr_message(event_data, "#test")

    assert "🔀" in message["blocks"][0]["text"]["text"]
    assert "PR Merged" in message["blocks"][0]["text"]["text"]


def test_format_issue_message():
    """Test issue message formatting."""
    event_data = {
        "action": "opened",
        "issue": {
            "title": "Bug report",
            "html_url": "https://github.com/owner/repo/issues/1",
            "user": {"login": "reporter"}
        },
        "repository": {"full_name": "owner/repo"}
    }

    message = format_issue_message(event_data, "#issues")

    assert message["channel"] == "#issues"
    assert "📋" in message["blocks"][0]["text"]["text"]
    assert "Issue Opened" in message["blocks"][0]["text"]["text"]


def test_format_workflow_message_success():
    """Test workflow success message formatting."""
    event_data = {
        "workflow_run": {
            "name": "CI Tests",
            "html_url": "https://github.com/owner/repo/actions/runs/123",
            "head_branch": "main",
            "conclusion": "success"
        },
        "repository": {"full_name": "owner/repo"}
    }

    message = format_workflow_message(event_data, "#ci")

    assert message["channel"] == "#ci"
    assert "✅" in message["blocks"][0]["text"]["text"]
    assert "CI Tests" in message["blocks"][0]["text"]["text"]


def test_format_workflow_message_failure():
    """Test workflow failure message formatting."""
    event_data = {
        "workflow_run": {
            "name": "Build",
            "html_url": "https://github.com/owner/repo/actions/runs/456",
            "head_branch": "feature/test",
            "conclusion": "failure"
        },
        "repository": {"full_name": "owner/repo"}
    }

    message = format_workflow_message(event_data, "#ci")

    assert "❌" in message["blocks"][0]["text"]["text"]
    assert "workflow failure" in message["blocks"][0]["text"]["text"].lower()

"""CLI entry point."""

import sys
from devhook.server import run_server


def main():
    """Run the DevHook server."""
    run_server()


if __name__ == "__main__":
    main()

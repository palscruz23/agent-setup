#!/usr/bin/env python3
"""Validate that the sample Pi agent workspace has its expected files."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_PATHS = [
    ".env.example",
    "agent/access-policy.md",
    "agent/system-prompt.md",
    "api/server.py",
    "bin/new-task",
    "docs/agent-runbook.md",
    "docs/isolation-checklist.md",
    "docs/network-allowlist.md",
    "memory/current-task.md",
    "memory/decisions.md",
    "memory/project.md",
    "scripts/bootstrap_pi.sh",
    "systemd/agent-api.service",
    "tasks/example-task.md",
]


def main() -> int:
    missing = [path for path in REQUIRED_PATHS if not (ROOT / path).exists()]
    if missing:
        print("Missing required workspace files:")
        for path in missing:
            print(f"- {path}")
        return 1

    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    if ".env" not in gitignore:
        print(".gitignore must exclude .env")
        return 1

    server = (ROOT / "api/server.py").read_text(encoding="utf-8")
    for route in ("/health", "/memory", "/tasks", "/policy"):
        if route not in server:
            print(f"api/server.py must expose {route}")
            return 1

    print("Workspace sample is valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

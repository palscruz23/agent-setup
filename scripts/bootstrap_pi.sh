#!/usr/bin/env sh
set -eu

# Bootstrap a fresh Raspberry Pi OS Lite card for this sample workspace.
# Run from the repository root after cloning.

if [ ! -f "README.md" ] || [ ! -d "agent" ]; then
  echo "Run this script from the repository root." >&2
  exit 1
fi

if command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update
  sudo apt-get install -y git make python3 python3-venv curl ufw
else
  echo "apt-get not found; install git, make, python3, python3-venv, curl, and a firewall manually." >&2
fi

make setup

if [ ! -f ".env" ]; then
  cp .env.example .env
  echo "Created .env from .env.example. Edit it with project-scoped keys before running an agent."
fi

mkdir -p memory/scratch logs
chmod 700 memory logs

echo "Bootstrap complete. Next: edit .env, review docs/isolation-checklist.md, then run make run-api."

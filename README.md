# Pi Agent Workspace Sample

A minimal sample repository for running cloud-LLM coding or research agents on a small, isolated computer such as a Raspberry Pi 4.

The setup mirrors the idea from the prompt: the agent does not need your full laptop. It needs a constrained project folder, Markdown working memory, a narrow local tool API, and project-scoped cloud API credentials.

## What this repo gives the agent

- A Markdown memory vault that can also be opened in Obsidian.
- A tiny loopback-only HTTP API for safe sample tool calls.
- A task template and helper for creating reviewable agent assignments.
- A documented least-privilege access policy.
- Raspberry Pi bootstrap and systemd examples.
- Validation checks that prove the sample workspace is intact.

This repository intentionally does **not** run local inference. It expects a cloud-hosted LLM and a project-scoped API key.

## Repository layout

```text
.
├── .env.example              # Copy to .env and add project-scoped keys
├── .gitignore                # Keeps secrets and generated files out of git
├── Makefile                  # Common setup and run commands
├── README.md                 # This guide
├── agent/                    # Agent instructions and access policy
├── api/                      # Minimal loopback-only HTTP endpoint
├── bin/                      # Small operator helpers
├── docs/                     # Runbooks, isolation checklist, network notes
├── memory/                   # Markdown working memory / Obsidian vault seed
├── scripts/                  # Bootstrap and validation helpers
├── systemd/                  # Optional user-service unit template
└── tasks/                    # Example and generated tasks for the agent
```

## Hardware model

Use one fresh microSD card per project or client engagement. If an agent task goes sideways, power down the Pi, remove the card, archive or wipe it, and start from a clean card.

Recommended baseline:

- Raspberry Pi 4 or newer.
- 32 GB or larger microSD card.
- Raspberry Pi OS Lite 64-bit.
- Network access only to the APIs and git remotes you intentionally allow.

## Quick start on a fresh Pi

1. Flash Raspberry Pi OS Lite to a dedicated microSD card.
2. Boot the Pi and clone this repository.
3. Bootstrap the card from the repository root:

   ```sh
   scripts/bootstrap_pi.sh
   ```

4. Edit `.env` and add only project-scoped credentials.
5. Review `docs/isolation-checklist.md`.
6. Start the sample endpoint:

   ```sh
   make run-api
   ```

7. In another shell, validate the setup:

   ```sh
   make check
   curl -fsS http://127.0.0.1:8787/health
   curl -fsS http://127.0.0.1:8787/memory
   curl -fsS http://127.0.0.1:8787/tasks
   curl -fsS http://127.0.0.1:8787/policy
   ```

8. Point your agent at `agent/system-prompt.md` and a task file under `tasks/`.

## Creating an agent task

Generate a dated task file with:

```sh
bin/new-task research-project-readme
```

The helper writes a Markdown task under `tasks/` with the expected operating loop: restate the task, inspect only relevant files, make a minimal change, run checks, and summarize the result.

## Optional long-running service

For 24/7 background operation, use the user-level systemd example in `systemd/agent-api.service`. The runbook in `docs/agent-runbook.md` includes copy, reload, enable, and verification commands.

Keep the API bound to `127.0.0.1`; do not expose port `8787` to your LAN or the public internet.

## Working with Obsidian

The `memory/` directory is a plain Markdown vault. You can open it in Obsidian from your laptop over SSHFS, Syncthing, a git workflow, or a copied archive.

Suggested practice:

- Keep durable facts in `memory/project.md`.
- Keep decisions in `memory/decisions.md`.
- Keep scratch notes in dated files under `memory/scratch/`.
- Review diffs before committing memory changes.

## Security boundaries

This sample is designed around least privilege, not perfect containment. Before running real agents, review `agent/access-policy.md`, `docs/isolation-checklist.md`, and `docs/network-allowlist.md`.

The default deny list is simple:

- Do not mount your home directory.
- Do not copy personal SSH keys onto the Pi.
- Do not log in to personal browser profiles on the Pi.
- Do not put broad, reusable production credentials in `.env`.

## Reset pattern

When a project is done:

1. Export the git history and any approved notes you want to keep.
2. Rotate or revoke project-scoped API keys.
3. Wipe or archive the microSD card.
4. Start the next project from a fresh card.

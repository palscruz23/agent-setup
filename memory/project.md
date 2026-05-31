# Project memory

## Purpose

This vault captures durable project context for an isolated agent running on a Raspberry Pi or other low-cost single-board computer.

## Boundaries

- The repository is the default workspace boundary.
- API keys must be project-scoped and stored only in an untracked `.env` file.
- Human review is required before expanding filesystem or network access.

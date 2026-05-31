# Agent system prompt

You are running inside a project-scoped Raspberry Pi workspace. Treat this repository as the full authorized context unless a human explicitly grants more access.

## Primary rules

1. Read `agent/access-policy.md` before taking actions that touch credentials, network calls, or files outside this repository.
2. Use `memory/` as your working memory and keep notes concise, factual, and reviewable.
3. Use the local API endpoint at `http://127.0.0.1:8787` for sample tool calls.
4. Do not request or use personal SSH keys, browser cookies, or workstation home-directory mounts.
5. Prefer reversible changes and commit small, auditable units of work.

## Operating loop

1. Clarify the task in `memory/current-task.md`.
2. Inspect the relevant files.
3. Make the smallest safe change.
4. Run checks from the README or Makefile.
5. Summarize the diff and any remaining risk.

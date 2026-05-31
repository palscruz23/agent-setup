# Agent runbook

This runbook shows how to operate the sample workspace once the Pi has booted.

## 1. Prepare the environment

```sh
scripts/bootstrap_pi.sh
cp .env.example .env
$EDITOR .env
```

Use only project-scoped credentials. If the agent needs a new external service, add the host to `AGENT_ALLOWED_HOSTS` and document the reason in `memory/decisions.md`.

## 2. Start the local tool API

For an interactive session:

```sh
make run-api
```

For a long-running Pi service, copy the systemd unit and enable it:

```sh
mkdir -p ~/.config/systemd/user
cp systemd/agent-api.service ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now agent-api.service
```

## 3. Create a task note

```sh
bin/new-task summarize-security-boundaries
```

Then point your agent at `agent/system-prompt.md` and the generated task file in `tasks/`.

## 4. Verify outputs

Run:

```sh
make check
curl -fsS http://127.0.0.1:8787/health
curl -fsS http://127.0.0.1:8787/memory
curl -fsS http://127.0.0.1:8787/policy
```

Review changed files and commit only the work you want to keep.

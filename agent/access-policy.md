# Access policy

This workspace follows least privilege. The agent should only access resources that are required for the current project.

## Allowed by default

- Files in this repository.
- Markdown notes under `memory/`.
- The sample API running on `127.0.0.1:8787`.
- Project-scoped cloud LLM APIs configured through `.env`.

## Requires explicit human approval

- Installing new system packages.
- Accessing external domains not listed in `AGENT_ALLOWED_HOSTS`.
- Reading files outside this repository.
- Writing to removable drives or network mounts.

## Never allowed

- Copying personal SSH private keys into the workspace.
- Importing browser cookies or browser profile directories.
- Storing long-lived production credentials in tracked files.
- Disabling audit logs or deleting project history to hide actions.

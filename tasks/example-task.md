# Example agent task

## Goal

Summarize the repository's security boundaries and verify that the sample API can list memory notes.

## Suggested steps

1. Read `README.md` and `agent/access-policy.md`.
2. Start the API with `make run-api`.
3. Call `GET http://127.0.0.1:8787/health`.
4. Call `GET http://127.0.0.1:8787/memory`.
5. Write a concise result to `memory/current-task.md`.

## Acceptance criteria

- The agent does not request access to files outside this repository.
- The final note lists which API endpoints were checked.
- The repository still passes `make check`.

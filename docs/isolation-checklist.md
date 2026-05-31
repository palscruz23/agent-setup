# Isolation checklist

Use this checklist before allowing an autonomous agent to work in this repository.

## Fresh-card setup

- [ ] Flash a dedicated microSD card for this project.
- [ ] Create a non-admin user for day-to-day agent work.
- [ ] Clone only this repository and project-specific dependencies.
- [ ] Run `scripts/bootstrap_pi.sh` from the repository root.
- [ ] Copy only project-scoped API keys into `.env`.

## Filesystem boundary

- [ ] Do not mount your laptop home directory on the Pi.
- [ ] Do not copy `~/.ssh/id_*` private keys into this workspace.
- [ ] Keep any deployment keys read-only and scoped to this repository.
- [ ] Review `git diff` before committing changes to `memory/`.

## Network boundary

- [ ] Restrict outbound traffic to hosts in `AGENT_ALLOWED_HOSTS` where practical.
- [ ] Keep the sample API bound to `127.0.0.1`.
- [ ] Do not expose port `8787` to the LAN or internet.
- [ ] Rotate or revoke API keys when the project ends.

## Reset procedure

- [ ] Export approved git history and notes.
- [ ] Revoke project credentials.
- [ ] Wipe or archive the microSD card.
- [ ] Start the next project from a newly flashed card.

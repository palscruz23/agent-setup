# Network allowlist

The sample repository does not enforce a firewall by itself because network controls differ by operating system and deployment model. Treat `.env` as the source of truth for the hosts the agent is expected to use.

## Default hosts

| Host | Purpose |
| --- | --- |
| `api.example.com` | Placeholder cloud LLM endpoint from `.env.example`. Replace with your provider. |
| `localhost` | Local development and API checks. |
| `127.0.0.1` | Sample API bound to loopback. |

## Example UFW posture

```sh
sudo ufw default deny incoming
sudo ufw default deny outgoing
sudo ufw allow out to any port 53 proto udp
sudo ufw allow out to any port 443 proto tcp
sudo ufw allow in from 127.0.0.1 to any port 8787 proto tcp
sudo ufw enable
```

This is a starting point, not a complete policy. Tighten it for your provider IP ranges, DNS strategy, and update process.

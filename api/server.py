#!/usr/bin/env python3
"""Tiny local API endpoint for an isolated Pi agent workspace."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEMORY_DIR = ROOT / "memory"
TASKS_DIR = ROOT / "tasks"
POLICY_FILE = ROOT / "agent" / "access-policy.md"
PORT = int(os.environ.get("AGENT_API_PORT", "8787"))


class Handler(BaseHTTPRequestHandler):
    """Serve health and memory index endpoints."""

    def _send_json(self, payload, status=200):
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send_json({"status": "ok", "workspace": ROOT.name})
            return

        if self.path == "/memory":
            notes = sorted(
                str(path.relative_to(ROOT))
                for path in MEMORY_DIR.rglob("*.md")
                if path.is_file()
            )
            self._send_json({"notes": notes})
            return

        if self.path == "/tasks":
            tasks = sorted(
                str(path.relative_to(ROOT))
                for path in TASKS_DIR.rglob("*.md")
                if path.is_file()
            )
            self._send_json({"tasks": tasks})
            return

        if self.path == "/policy":
            self._send_json({"policy": str(POLICY_FILE.relative_to(ROOT))})
            return

        self._send_json({"error": "not found"}, status=404)

    def log_message(self, format, *args):
        # Keep logs compact for agent transcripts.
        print("api", self.address_string(), format % args)


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Sample agent API listening on http://127.0.0.1:{PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()

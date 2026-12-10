"""Fly deployment helpers for subtrax-agentbridge.

Runs inside the Fly machine (via fly ssh console) so the admin key
never leaves Fly. Never prints secret values.
"""

from __future__ import annotations

import json
import os
import stat
import sys
import urllib.request

BASE = "http://localhost:8000"
AGENT_ID = "subtrax-control-plane"
IDENTITY_PATH = "/data/subtrax-identity.json"


def call(method: str, path: str, body: dict | None = None) -> tuple[int, dict]:
    key = os.environ["AGENTBRIDGE_ADMIN_KEY"]
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("X-Admin-Key", key)
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode() or "{}")


def register() -> int:
    if os.path.exists(IDENTITY_PATH):
        print(f"identity file already exists at {IDENTITY_PATH}; not re-registering")
        return 0
    status, payload = call("POST", "/control/identities", {"agent_id": AGENT_ID})
    print(f"POST /control/identities -> {status}")
    if status != 201:
        print("registration failed; response keys:", sorted(payload.keys()))
        return 1
    fd = os.open(IDENTITY_PATH, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as fh:
        json.dump(payload, fh, indent=2)
    os.chmod(IDENTITY_PATH, stat.S_IRUSR | stat.S_IWUSR)
    print(f"registered agent_id={payload.get('agent_id')} saved to {IDENTITY_PATH} (mode 600)")
    return 0


def smoke() -> int:
    status, payload = call("PUT", f"/control/budgets/{AGENT_ID}", {"spend_limit": 120})
    print(f"PUT /control/budgets/{AGENT_ID} -> {status} spend_limit={payload.get('spend_limit')}")
    if status != 200:
        return 1
    status, payload = call("GET", "/control/audit/export")
    events = payload.get("events", []) if isinstance(payload, dict) else []
    print(f"GET /control/audit/export -> {status} events={len(events)}")
    return 0 if status == 200 else 1


if __name__ == "__main__":
    task = sys.argv[1] if len(sys.argv) > 1 else ""
    if task == "register":
        raise SystemExit(register())
    if task == "smoke":
        raise SystemExit(smoke())
    print("usage: fly_ops.py register|smoke")
    raise SystemExit(2)

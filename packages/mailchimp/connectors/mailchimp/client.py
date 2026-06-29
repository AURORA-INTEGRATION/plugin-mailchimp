"""Shared client for the `mailchimp` connector (Marketing API v3)."""
from __future__ import annotations

from typing import Any

import httpx


def request(config: dict[str, Any], method: str, path: str,
            json_body: dict | None = None, params: dict | None = None) -> dict[str, Any]:
    dc = config.get("server_prefix", "")
    url = f"https://{dc}.api.mailchimp.com/3.0/{path.lstrip('/')}"
    auth = ("anystring", config.get("api_key", ""))
    with httpx.Client(timeout=30) as client:
        resp = client.request(method.upper(), url, auth=auth, json=json_body, params=params)
    try:
        body = resp.json() if resp.content else None
    except ValueError:
        body = resp.text
    return {"status_code": resp.status_code, "body": body}


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    r = request(config, "GET", "ping")
    return {"ok": r["status_code"] < 400, "status_code": r["status_code"]}

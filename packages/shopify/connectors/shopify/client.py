"""Shared client for the `shopify` connector (Admin REST API)."""
from __future__ import annotations

from typing import Any

import httpx


def _base(config: dict[str, Any]) -> str:
    shop = (config.get("shop_domain") or "").rstrip("/")
    version = config.get("api_version") or "2024-04"
    return f"https://{shop}/admin/api/{version}"


def request(config: dict[str, Any], method: str, path: str,
            json_body: dict | None = None, params: dict | None = None) -> dict[str, Any]:
    url = f"{_base(config)}/{path.lstrip('/')}"
    headers = {"X-Shopify-Access-Token": config.get("access_token", "")}
    with httpx.Client(timeout=30) as client:
        resp = client.request(method.upper(), url, headers=headers, json=json_body, params=params)
    try:
        body = resp.json() if resp.content else None
    except ValueError:
        body = resp.text
    return {"status_code": resp.status_code, "body": body}


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    r = request(config, "GET", "shop.json")
    return {"ok": r["status_code"] < 400, "status_code": r["status_code"]}

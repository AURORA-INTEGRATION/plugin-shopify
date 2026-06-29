"""Shopify connector — List products."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.shopify.client import request


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("shopify", input["shopify_alias"])
    return request(config, "GET", "products.json", params={"limit": input.get("limit", 50)})

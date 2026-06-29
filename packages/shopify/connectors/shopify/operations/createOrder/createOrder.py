"""Shopify connector — Create order."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.shopify.client import request


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("shopify", input["shopify_alias"])
    return request(config, "POST", "orders.json", json_body={"order": input["order"]})

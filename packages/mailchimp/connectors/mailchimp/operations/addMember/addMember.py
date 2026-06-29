"""mailchimp connector — addMember."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.mailchimp.client import request


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("mailchimp", input["mailchimp_alias"])
    member = {"email_address": input["email"], "status": input.get("status", "subscribed")}
    if input.get("merge_fields"):
        member["merge_fields"] = input["merge_fields"]
    return request(config, "POST", f"lists/{input['list_id']}/members", json_body=member)

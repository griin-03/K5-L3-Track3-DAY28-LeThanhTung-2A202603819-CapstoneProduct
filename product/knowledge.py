"""Tri thức → lõi: chỉ nguồn policy_db, hiệu lực tại ngày giao, không phụ thuộc thứ tự."""
from __future__ import annotations

import re
from datetime import date


def lookup(policies: list[dict], day: str | None) -> dict:
    if not isinstance(day, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
        return {"policy_id": None, "abstain": True, "reason": "thiếu hoặc sai dạng ngày giao"}
    try:
        date.fromisoformat(day)
    except ValueError:
        return {"policy_id": None, "abstain": True, "reason": "ngày giao không hợp lệ"}
    eligible = [p for p in policies if p.get("source") == "policy_db"
                and p["valid_from"] <= day and (p.get("valid_to") is None or day <= p["valid_to"])]
    if not eligible:
        return {"policy_id": None, "abstain": True, "reason": "không có điều khoản hiệu lực"}
    policy = max(eligible, key=lambda p: (p["valid_from"], p["policy_id"]))
    return {**policy, "abstain": False}

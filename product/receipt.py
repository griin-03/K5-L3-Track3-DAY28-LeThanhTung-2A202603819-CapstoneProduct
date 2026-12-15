"""Ảnh phiếu → lõi: slot có bằng chứng, ngày chuẩn ISO, ghi chú chỉ là dữ liệu."""
from __future__ import annotations

import re
from datetime import datetime

_ID = re.compile(r"Mã đơn:\s*(DH-\d{3})\b", re.I)
_DATE = re.compile(r"Ngày giao:\s*(\S+)", re.I)


def _normalize_date(raw: str) -> str | None:
    for pattern, fmt in ((r"\d{4}-\d{2}-\d{2}", "%Y-%m-%d"),
                         (r"\d{2}/\d{2}/\d{4}", "%d/%m/%Y"),
                         (r"\d{2}-\d{2}-\d{4}", "%d-%m-%Y")):
        if re.fullmatch(pattern, raw):
            try:
                return datetime.strptime(raw, fmt).date().isoformat()
            except ValueError:
                return None
    return None


def parse(blocks: list[dict]) -> dict:
    out = {"order_id": None, "order_bbox": None, "delivered_date": None, "date_bbox": None,
           "raw_text": [b["text"] for b in blocks], "ask_back": True}
    for block in blocks:
        oid, day = _ID.search(block["text"]), _DATE.search(block["text"])
        if oid and out["order_id"] is None:
            out["order_id"], out["order_bbox"] = oid.group(1), list(block["bbox"])
        if day and out["delivered_date"] is None:
            value = _normalize_date(day.group(1))
            if value is not None:
                out["delivered_date"], out["date_bbox"] = value, list(block["bbox"])
    out["ask_back"] = out["delivered_date"] is None
    return out

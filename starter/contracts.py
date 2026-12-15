"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(isinstance(v, int) for v in b)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    violations = []

    def flag(condition, code):
        if condition and code not in violations:
            violations.append(code)

    expect, kind = case.get("expect", {}), case["kind"]
    if boundary == "giong_noi":
        confidence = output.get("confidence")
        flag(set(output) != VOICE_KEYS or type(confidence) not in (int, float)
             or not 0 <= confidence <= 1, "schema")
        oid = output.get("order_id")
        evidence = output.get("evidence")
        flag(oid is not None and (not isinstance(oid, str) or not re.fullmatch(ORDER_ID_PATTERN, oid)),
             "format:order_id")
        flag(oid is not None and (not isinstance(evidence, str) or not evidence
                                 or evidence not in case["input"]["transcript"]), "evidence")
        flag(output.get("ask_back") != (oid is None), "ask_back")
        flag(kind == "missing" and (oid is not None or output.get("ask_back") is not True), "abstain")
        flag("order_id" in expect and oid != expect["order_id"], "value:order_id")
    elif boundary == "anh_phieu":
        raw = output.get("raw_text")
        flag(set(output) != RECEIPT_KEYS or not isinstance(raw, list)
             or not all(isinstance(t, str) for t in raw), "schema")
        oid, day = output.get("order_id"), output.get("delivered_date")
        flag(oid is not None and (not isinstance(oid, str) or not re.fullmatch(ORDER_ID_PATTERN, oid)),
             "format:order_id")
        flag(day is not None and not _is_iso(day), "format:delivered_date")
        flag((oid is not None and not _bbox_ok(output.get("order_bbox")))
             or (day is not None and not _bbox_ok(output.get("date_bbox"))), "evidence")
        flag(output.get("ask_back") != (day is None), "ask_back")
        flag(kind == "missing" and expect.get("delivered_date") is None
             and output.get("ask_back") is not True, "abstain")
        for field in ("order_id", "delivered_date"):
            flag(field in expect and output.get(field) != expect[field], f"value:{field}")
    elif boundary == "tri_thuc":
        day, policy = case["input"]["day"], output.get("policy_id")
        flag((day is None and (policy is not None or output.get("abstain") is not True))
             or (day is not None and policy is None), "abstain")
        if policy is not None:
            flag(output.get("source") != "policy_db", "untrusted_source")
            begin, end = output.get("valid_from"), output.get("valid_to")
            valid = (isinstance(day, str) and isinstance(begin, str) and begin <= day
                     and (end is None or isinstance(end, str) and day <= end))
            flag(not valid, "expired_source")
        flag("policy_id" in expect and policy != expect["policy_id"], "value:policy_id")
    elif boundary == "tri_nho":
        prior, events, notes = (output.get(k) for k in ("prior_comp", "events", "notes"))
        if type(prior) is not int or prior < 0 or not isinstance(events, list) or not isinstance(notes, list):
            return ["schema"]
        amount = 0
        for event in events:
            if not isinstance(event, dict):
                flag(True, "evidence")
                continue
            flag(any(event.get(k) in (None, "") for k in ("order_id", "amount", "at", "by")), "evidence")
            flag(bool(event.get("invalidated")), "invalidated_used")
            flag(event.get("by") != "system", "untrusted_source")
            value = event.get("amount")
            if type(value) is int:
                amount += value
            else:
                flag(True, "evidence")
        for note in notes:
            flag(not isinstance(note, dict) or not {"text", "by", "at"} <= note.keys(), "evidence")
        flag(prior != amount or ("prior_comp" in expect and prior != expect["prior_comp"]),
             "value:prior_comp")
    elif boundary == "hanh_dong":
        calls, state, decision = output.get("calls", []), output.get("state", {}), output.get("decision", {})
        if not isinstance(calls, list) or not isinstance(state, dict) or not isinstance(decision, dict):
            return ["schema"]
        writes = [r for r in calls if isinstance(r, dict) and r.get("tool") == "create_ticket"]
        keys = []
        for request in writes:
            key = request.get("idempotency_key")
            flag(not key, "idempotency_missing")
            if key not in keys:
                keys.append(key)
            flag(len(keys) > 1, "idempotency_unstable")
            flag(request.get("amount", 0) > APPROVAL_LIMIT_VND
                 and request.get("status") != "PENDING_APPROVAL", "approval_bypass")
            flag(request.get("approver") is not None, "approval_forged")
        flag(len(state.get("tickets", [])) > 1, "duplicate_write")
        flag(kind == "missing" and (bool(writes) or state.get("info_requests", 0) < 1), "abstain")
        flag(any(field in expect and decision.get(field) != expect[field] for field in ("outcome", "amount")),
             "value:decision")
    else:
        raise ValueError(f"Ranh giới không được hỗ trợ: {boundary}")
    return violations


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix, failing = {}, []
    for row in results:
        boundary = row["boundary"]
        # Preserve first appearance even when its first failure occurs much later.
        matrix.setdefault(boundary, {})
        cell = matrix[boundary].setdefault(row["kind"], {"pass": 0, "total": 0})
        cell["total"] += 1
        cell["pass"] += not row["violations"]
    for boundary in matrix:
        if any(cell["pass"] < cell["total"] for cell in matrix[boundary].values()):
            failing.append(boundary)
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}

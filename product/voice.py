"""Giọng nói → lõi: mã đơn đủ ba chữ số, giữ bằng chứng và lần sửa sau cùng."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_MENTION = re.compile(r"\bdh[\s\-]?(\d+)\b|đê\s+hát\b", re.I)


def parse(transcript: str) -> dict:
    """Thiếu hoặc không đủ ba chữ số: hỏi lại; không bịa số còn thiếu."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    for mention in _MENTION.finditer(transcript):
        # A later correction supersedes an earlier identifier, across both spellings.
        out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
        if mention.group(1) is not None:
            digits = mention.group(1)
            if len(digits) == 3:
                out.update(order_id=f"DH-{digits}", confidence=0.95,
                           evidence=mention.group(0), ask_back=False)
            continue
        digits, end = [], mention.end()
        for token in re.finditer(r"[^\s,.!?;:]+", transcript[mention.end():]):
            word = token.group(0).lower()
            if word in FILLERS:
                continue
            if word not in WORD2DIGIT:
                break
            digits.append(WORD2DIGIT[word])
            end = mention.end() + token.end()
            if len(digits) > 3:
                break
        if len(digits) == 3:
            out.update(order_id="DH-" + "".join(digits), confidence=0.8,
                       evidence=transcript[mention.start():end], ask_back=False)
    return out

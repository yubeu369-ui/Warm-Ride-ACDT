"""Standalone reference for the five-keyword comparator in the archived proof logger."""
KEYWORDS = ("속보", "단독", "긴급", "사망", "대통령")

def eligible(title: str) -> bool:
    return any(keyword in title for keyword in KEYWORDS)

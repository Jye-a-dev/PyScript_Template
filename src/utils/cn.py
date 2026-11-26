"""Tailwind CSS class merging helper for Python components."""

from __future__ import annotations


def cn(*classes: str | None | bool) -> str:
    """Merge class strings and deduplicate tokens while preserving order."""
    seen: set[str] = set()
    ordered: list[str] = []
    for item in classes:
        if not item or isinstance(item, bool):
            continue
        for token in item.split():
            if token not in seen:
                seen.add(token)
                ordered.append(token)
    return " ".join(ordered)

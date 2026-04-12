from __future__ import annotations

from .schema import PUBLISHABLE_REVIEW_STATUSES


def is_publishable(metadata: dict) -> bool:
    return metadata.get("review_status", "").lower() in PUBLISHABLE_REVIEW_STATUSES

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Entry:
    source_path: str
    title_ko: str
    title_en: str
    date: str
    slug: str
    summary_ko: str
    summary_en: str
    status: str
    next_action_ko: str
    next_action_en: str
    body_html: str
    document_type: str = "research-note"
    linked_note: str = ""
    linked_transcript_slug: str = ""
    sort_key: str = ""

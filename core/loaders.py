from __future__ import annotations

import pathlib
import re
from datetime import datetime
from typing import Tuple

from core.models import Entry
from core.publish_rules import is_publishable
from views.renderers import simple_markdown_to_html


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9가-힣]+', '-', text)
    text = re.sub(r'-+', '-', text).strip('-')
    return text or 'entry'


def parse_frontmatter(text: str) -> Tuple[dict, str]:
    if not text.startswith('---\n'):
        return {}, text
    parts = text.split('\n---\n', 1)
    if len(parts) != 2:
        return {}, text
    raw_meta = parts[0][4:]
    body = parts[1]
    meta = {}
    for line in raw_meta.splitlines():
        if ':' not in line:
            continue
        key, value = line.split(':', 1)
        meta[key.strip()] = value.strip().strip('"')
    return meta, body


def build_sort_key(meta: dict, path: pathlib.Path, date: str) -> str:
    explicit = meta.get('datetime') or meta.get('published_at') or meta.get('updated_at') or meta.get('created_at')
    if explicit:
        return explicit
    timestamp = datetime.fromtimestamp(path.stat().st_mtime)
    if date:
        return f"{date}T{timestamp.strftime('%H:%M:%S')}"
    return timestamp.isoformat(timespec='seconds')


def load_entries(root: pathlib.Path, research_dir: pathlib.Path):
    entries = []
    if not research_dir.exists():
        return entries
    for path in sorted(research_dir.rglob('*.md')):
        if path.name in {'README.md', '.gitkeep'}:
            continue
        text = path.read_text(encoding='utf-8')
        meta, body = parse_frontmatter(text)
        if not is_publishable(meta):
            continue
        title_ko = meta.get('title_ko') or meta.get('title') or path.stem
        title_en = meta.get('title_en') or title_ko
        date = meta.get('date', '')
        slug = meta.get('slug') or slugify(f"{date}-{title_en}")
        summary_ko = meta.get('summary_ko', '')
        summary_en = meta.get('summary_en', '')
        status = meta.get('status', 'accepted')
        next_action_ko = meta.get('next_action_ko', '')
        next_action_en = meta.get('next_action_en', '')
        document_type = meta.get('document_type', 'research-note')
        linked_note = meta.get('linked_note', '')
        sort_key = build_sort_key(meta, path, date)
        entries.append(
            Entry(
                source_path=str(path.relative_to(root)),
                title_ko=title_ko,
                title_en=title_en,
                date=date,
                slug=slug,
                summary_ko=summary_ko,
                summary_en=summary_en,
                status=status,
                next_action_ko=next_action_ko,
                next_action_en=next_action_en,
                body_html=simple_markdown_to_html(body),
                document_type=document_type,
                linked_note=linked_note,
                sort_key=sort_key,
            )
        )
    entries.sort(key=lambda x: x.sort_key or x.date, reverse=True)
    slug_map = {entry.source_path.split('/')[-1]: entry.slug for entry in entries}
    for entry in entries:
        if entry.document_type == 'research-note':
            candidate = entry.source_path.replace('.md', '-roundtable.md').split('/')[-1]
            entry.linked_transcript_slug = slug_map.get(candidate, '')
    return entries

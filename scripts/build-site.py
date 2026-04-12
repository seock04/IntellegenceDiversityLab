#!/usr/bin/env python3
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.loaders import load_entries
from views.renderers import render_entry, render_index

RESEARCH_DIR = ROOT / 'research'
SITE_DIR = ROOT / 'site'
ENTRIES_DIR = SITE_DIR / 'entries'
DATA_DIR = ROOT / 'data'
INDEX_JSON = DATA_DIR / 'index.json'


def main():
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    ENTRIES_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    entries = load_entries(ROOT, RESEARCH_DIR)
    INDEX_JSON.write_text(
        json.dumps([entry.__dict__ for entry in entries], ensure_ascii=False, indent=2),
        encoding='utf-8',
    )
    (SITE_DIR / 'index.html').write_text(render_index(entries), encoding='utf-8')
    for entry in entries:
        (ENTRIES_DIR / f"{entry.slug}.html").write_text(render_entry(entry), encoding='utf-8')


if __name__ == '__main__':
    main()

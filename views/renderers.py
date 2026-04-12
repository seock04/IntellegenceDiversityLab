from __future__ import annotations

import html
from datetime import datetime


def simple_markdown_to_html(text: str) -> str:
    lines = text.splitlines()
    out = []
    in_list = False
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if in_list:
                out.append('</ul>')
                in_list = False
            continue
        if stripped.startswith('### '):
            if in_list:
                out.append('</ul>')
                in_list = False
            out.append(f"<h3>{html.escape(stripped[4:])}</h3>")
        elif stripped.startswith('## '):
            if in_list:
                out.append('</ul>')
                in_list = False
            out.append(f"<h2>{html.escape(stripped[3:])}</h2>")
        elif stripped.startswith('# '):
            if in_list:
                out.append('</ul>')
                in_list = False
            out.append(f"<h1>{html.escape(stripped[2:])}</h1>")
        elif stripped.startswith('- '):
            if not in_list:
                out.append('<ul>')
                in_list = True
            out.append(f"<li>{html.escape(stripped[2:])}</li>")
        else:
            if in_list:
                out.append('</ul>')
                in_list = False
            out.append(f"<p>{html.escape(stripped)}</p>")
    if in_list:
        out.append('</ul>')
    return '\n'.join(out)


def render_entry(entry) -> str:
    return f"""<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>{html.escape(entry.title_en)} | Intelligence Diversity Lab</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; max-width: 860px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #222; }}
    .meta {{ color: #666; font-size: 14px; margin-bottom: 24px; }}
    .block {{ margin: 28px 0; padding: 20px; background: #f7f7f7; border-radius: 12px; }}
    a {{ color: #0b57d0; text-decoration: none; }}
  </style>
</head>
<body>
  <p><a href=\"../index.html\">← Back to archive</a></p>
  <h1>{html.escape(entry.title_ko)}</h1>
  <div class=\"meta\">{html.escape(entry.date)} · {html.escape(entry.status)}</div>

  <div class=\"block\">
    <h2>Korean Summary</h2>
    <p>{html.escape(entry.summary_ko)}</p>
    <p><strong>다음 액션:</strong> {html.escape(entry.next_action_ko)}</p>
  </div>

  <div class=\"block\">
    <h2>English Summary</h2>
    <p>{html.escape(entry.summary_en)}</p>
    <p><strong>Next action:</strong> {html.escape(entry.next_action_en)}</p>
  </div>

  <article>
    {entry.body_html}
  </article>

  {f'''<div class="block"><h2>Roundtable Transcript</h2><p><a href="{entry.linked_transcript_slug}.html">View the roundtable conversation record</a></p></div>''' if entry.linked_transcript_slug else ''}
</body>
</html>
"""


def render_index(entries) -> str:
    cards = []
    for entry in entries:
        cards.append(f"""
        <article class=\"card\">
          <div class=\"meta\">{html.escape(entry.date)} · {html.escape(entry.status)} · {html.escape(entry.document_type)}</div>
          <h2><a href=\"entries/{html.escape(entry.slug)}.html\">{html.escape(entry.title_ko)}</a></h2>
          <p>{html.escape(entry.summary_ko)}</p>
          <p><strong>Next:</strong> {html.escape(entry.next_action_ko)}</p>
        </article>
        """)
    cards_html = '\n'.join(cards) if cards else '<p>아직 게시 가능한 승인 문서가 없습니다.</p>'
    generated_at = datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')
    return f"""<!doctype html>
<html lang=\"ko\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>Intelligence Diversity Lab</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; max-width: 960px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #222; }}
    .meta {{ color: #666; font-size: 14px; margin-bottom: 8px; }}
    .card {{ margin: 20px 0; padding: 20px; border: 1px solid #e5e5e5; border-radius: 14px; }}
    a {{ color: #0b57d0; text-decoration: none; }}
  </style>
</head>
<body>
  <h1>Intelligence Diversity Lab</h1>
  <p>승인된 CAL-IDL 결과물을 누적하는 공개 아카이브입니다.</p>
  <p class=\"meta\">Generated at {generated_at}</p>
  {cards_html}
</body>
</html>
"""

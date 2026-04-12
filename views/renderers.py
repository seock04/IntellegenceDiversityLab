from __future__ import annotations

import html
import re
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


def _extract_section_list(body_html: str, heading: str):
    pattern = re.compile(rf'<h3>{re.escape(heading)}</h3>\s*<ul>(.*?)</ul>', re.DOTALL)
    match = pattern.search(body_html)
    if not match:
        return []
    return re.findall(r'<li>(.*?)</li>', match.group(1), re.DOTALL)


def _strip_section(body_html: str, heading: str) -> str:
    pattern = re.compile(rf'<h3>{re.escape(heading)}</h3>\s*<ul>.*?</ul>', re.DOTALL)
    return pattern.sub('', body_html)


def _clean_body_html(body_html: str) -> str:
    cleaned = body_html
    for heading in [
        '현재 시점 자료 (Current window sources)',
        '배경 앵커 (Background anchors)',
        'Current window sources',
        'Background anchors',
        '호석님 리뷰 요청',
        'Review request for Hoseock',
    ]:
        cleaned = _strip_section(cleaned, heading)
    cleaned = cleaned.replace('<p>---</p>', '')
    return cleaned


def _render_language_script() -> str:
    return """
  <script>
    function applyLanguage(lang) {
      document.documentElement.lang = lang;
      document.body.dataset.lang = lang;
      localStorage.setItem('idl-lang', lang);
      document.querySelectorAll('[data-lang]').forEach((el) => {
        el.style.display = el.dataset.lang === lang ? '' : 'none';
      });
    }

    function toggleMenu() {
      const menu = document.getElementById('menu-panel');
      menu.classList.toggle('open');
    }

    document.addEventListener('DOMContentLoaded', () => {
      const saved = localStorage.getItem('idl-lang') || 'ko';
      applyLanguage(saved);
    });
  </script>
"""


def _render_page_style() -> str:
    return """
  <style>
    :root {
      --bg: #fcfbf7;
      --surface: #ffffff;
      --surface-soft: #f4f1e8;
      --text: #1e1d1a;
      --muted: #6f6a5f;
      --line: #e4ddcf;
      --accent: #805d20;
      --accent-soft: #efe6d4;
      --shadow: 0 10px 30px rgba(30, 29, 26, 0.06);
    }

    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.75;
    }
    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }
    .shell {
      max-width: 1040px;
      margin: 0 auto;
      padding: 28px 20px 64px;
    }
    .topbar {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      margin-bottom: 20px;
    }
    .brand {
      font-size: 14px;
      color: var(--muted);
      letter-spacing: 0.02em;
      text-transform: uppercase;
    }
    .menu-wrap {
      position: relative;
    }
    .menu-button {
      border: 1px solid var(--line);
      background: var(--surface);
      border-radius: 12px;
      padding: 10px 14px;
      cursor: pointer;
      box-shadow: var(--shadow);
      font-size: 14px;
    }
    .menu-panel {
      display: none;
      position: absolute;
      right: 0;
      top: 52px;
      width: 220px;
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 16px;
      box-shadow: var(--shadow);
      padding: 14px;
      z-index: 10;
    }
    .menu-panel.open { display: block; }
    .menu-group { margin-bottom: 12px; }
    .menu-label { font-size: 12px; color: var(--muted); margin-bottom: 8px; text-transform: uppercase; }
    .menu-link, .menu-action {
      display: block;
      width: 100%;
      padding: 8px 10px;
      border-radius: 10px;
      color: var(--text);
      background: transparent;
      border: 0;
      text-align: left;
      font-size: 14px;
      cursor: pointer;
    }
    .menu-link:hover, .menu-action:hover { background: var(--surface-soft); text-decoration: none; }
    .hero, .panel, .post-card, .footer-archive {
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 20px;
      box-shadow: var(--shadow);
    }
    .hero {
      padding: 24px;
      margin-bottom: 24px;
    }
    .hero h1 { margin: 0 0 12px; font-size: 34px; line-height: 1.2; }
    .hero p { margin: 0; color: var(--muted); }
    .meta { color: var(--muted); font-size: 14px; }
    .main-grid {
      display: grid;
      grid-template-columns: minmax(0, 1fr);
      gap: 20px;
    }
    .section-title {
      margin: 0 0 14px;
      font-size: 22px;
      line-height: 1.3;
    }
    .panel, .post-card, .footer-archive {
      padding: 24px;
    }
    .post-card h2, .panel h2 { margin-top: 0; }
    .article-body h1:first-child,
    .article-body h2:first-child { margin-top: 0; }
    .article-body h1,
    .article-body h2,
    .article-body h3 { line-height: 1.3; margin-top: 28px; }
    .article-body ul { padding-left: 22px; }
    .article-body p, .article-body li { margin: 0 0 10px; }
    .chip-row {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 14px;
    }
    .chip {
      display: inline-block;
      padding: 6px 10px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent);
      font-size: 13px;
    }
    .reference-list, .archive-list { margin: 0; padding-left: 20px; }
    .reference-list li, .archive-list li { margin-bottom: 8px; }
    .subtle { color: var(--muted); }
    [data-lang] { display: none; }
    @media (max-width: 700px) {
      .hero h1 { font-size: 28px; }
      .shell { padding-left: 16px; padding-right: 16px; }
    }
  </style>
"""


def render_entry(entry) -> str:
    references_ko = _extract_section_list(entry.body_html, '현재 시점 자료 (Current window sources)')
    anchors_ko = _extract_section_list(entry.body_html, '배경 앵커 (Background anchors)')
    references_en = _extract_section_list(entry.body_html, 'Current window sources')
    anchors_en = _extract_section_list(entry.body_html, 'Background anchors')
    article_html = _clean_body_html(entry.body_html)
    transcript_block = ''
    if entry.linked_transcript_slug:
        transcript_block = f'''
      <section class="panel">
        <h2 class="section-title" data-lang="ko">라운드테이블 대화록</h2>
        <h2 class="section-title" data-lang="en">Roundtable Transcript</h2>
        <p data-lang="ko">이 연구 결과가 어떤 관점들의 긴장과 토론을 거쳐 나왔는지 보려면 아래 기록을 확인할 수 있습니다.</p>
        <p data-lang="en">To see how this result emerged through tension and dialogue across perspectives, read the linked roundtable record below.</p>
        <p><a href="{entry.linked_transcript_slug}.html" data-lang="ko">대화록 보기</a><a href="{entry.linked_transcript_slug}.html" data-lang="en">View transcript</a></p>
      </section>
'''
    return f'''<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(entry.title_en)} | Intelligence Diversity Lab</title>
{_render_page_style()}
{_render_language_script()}
</head>
<body data-lang="ko">
  <div class="shell">
    <div class="topbar">
      <div>
        <div class="brand">Intelligence Diversity Lab</div>
        <div class="meta">{html.escape(entry.date)} · {html.escape(entry.status)} · {html.escape(entry.document_type)}</div>
      </div>
      <div class="menu-wrap">
        <button class="menu-button" onclick="toggleMenu()">☰ Menu</button>
        <div id="menu-panel" class="menu-panel">
          <div class="menu-group">
            <div class="menu-label">Language</div>
            <button class="menu-action" onclick="applyLanguage('ko')">한국어</button>
            <button class="menu-action" onclick="applyLanguage('en')">English</button>
          </div>
          <div class="menu-group">
            <div class="menu-label">Navigate</div>
            <a class="menu-link" href="../index.html">Home / Archive</a>
          </div>
        </div>
      </div>
    </div>

    <header class="hero">
      <h1 data-lang="ko">{html.escape(entry.title_ko)}</h1>
      <h1 data-lang="en">{html.escape(entry.title_en)}</h1>
      <p data-lang="ko">이 문서는 최근 1주 자료를 바탕으로 한 리서치, 구조화된 원탁회의, 정리 문서화, 그리고 사람의 리뷰를 거쳐 반영된 Intelligence Diversity Lab의 최신 연구 결과입니다.</p>
      <p data-lang="en">This document presents a recent Intelligence Diversity Lab result shaped through last-week source research, a structured roundtable, synthesis, and human review before reflection.</p>
      <div class="chip-row">
        <span class="chip">{html.escape(entry.document_type)}</span>
        <span class="chip">latest weekly note</span>
      </div>
    </header>

    <main class="main-grid">
      <section class="post-card">
        <h2 class="section-title" data-lang="ko">최신 주차 메인 포스팅</h2>
        <h2 class="section-title" data-lang="en">Latest Weekly Post</h2>
        <p class="subtle" data-lang="ko">{html.escape(entry.summary_ko)}</p>
        <p class="subtle" data-lang="en">{html.escape(entry.summary_en)}</p>
        <div class="article-body">
          {article_html}
        </div>
      </section>

{transcript_block}

      <section class="panel">
        <h2 class="section-title" data-lang="ko">연구 레퍼런스</h2>
        <h2 class="section-title" data-lang="en">Reference Documents</h2>
        <div data-lang="ko">
          <h3>Current window sources</h3>
          <ul class="reference-list">
            {''.join(f'<li>{item}</li>' for item in references_ko) or '<li>이번 문서에 별도 정리된 current window source가 없습니다.</li>'}
          </ul>
          <h3>Background anchors</h3>
          <ul class="reference-list">
            {''.join(f'<li>{item}</li>' for item in anchors_ko) or '<li>이번 문서에 별도 정리된 background anchor가 없습니다.</li>'}
          </ul>
        </div>
        <div data-lang="en">
          <h3>Current window sources</h3>
          <ul class="reference-list">
            {''.join(f'<li>{item}</li>' for item in references_en) or '<li>No explicit current-window references are listed in this document.</li>'}
          </ul>
          <h3>Background anchors</h3>
          <ul class="reference-list">
            {''.join(f'<li>{item}</li>' for item in anchors_en) or '<li>No explicit background anchors are listed in this document.</li>'}
          </ul>
        </div>
      </section>
    </main>
  </div>
</body>
</html>
'''


def render_index(entries) -> str:
    research_notes = [
        entry for entry in entries
        if entry.document_type == 'research-note' and 'mvp-test' not in entry.slug and 'test' not in entry.slug
    ]
    fallback_notes = [entry for entry in entries if entry.document_type == 'research-note']
    latest = research_notes[0] if research_notes else (fallback_notes[0] if fallback_notes else (entries[0] if entries else None))
    previous = [entry for entry in (research_notes if research_notes else fallback_notes) if not latest or entry.slug != latest.slug]
    generated_at = datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')

    latest_block = ''
    if latest:
        latest_block = f'''
      <section class="post-card">
        <div class="meta">{html.escape(latest.date)} · {html.escape(latest.status)}</div>
        <h2 class="section-title" data-lang="ko">최신 주차 메인 내용</h2>
        <h2 class="section-title" data-lang="en">Latest Weekly Feature</h2>
        <h3 data-lang="ko"><a href="entries/{html.escape(latest.slug)}.html">{html.escape(latest.title_ko)}</a></h3>
        <h3 data-lang="en"><a href="entries/{html.escape(latest.slug)}.html">{html.escape(latest.title_en)}</a></h3>
        <p data-lang="ko">{html.escape(latest.summary_ko)}</p>
        <p data-lang="en">{html.escape(latest.summary_en)}</p>
        <p><a href="entries/{html.escape(latest.slug)}.html" data-lang="ko">전체 글 보기</a><a href="entries/{html.escape(latest.slug)}.html" data-lang="en">Read full post</a></p>
      </section>
'''
        if latest.linked_transcript_slug:
            latest_block += f'''
      <section class="panel">
        <h2 class="section-title" data-lang="ko">라운드테이블 대화록</h2>
        <h2 class="section-title" data-lang="en">Roundtable Transcript</h2>
        <p data-lang="ko">최신 주차 결과의 토론 과정을 함께 볼 수 있습니다.</p>
        <p data-lang="en">You can also read the roundtable conversation behind this week’s result.</p>
        <p><a href="entries/{latest.linked_transcript_slug}.html" data-lang="ko">대화록 보기</a><a href="entries/{latest.linked_transcript_slug}.html" data-lang="en">View transcript</a></p>
      </section>
'''
    else:
        latest_block = '<section class="post-card"><p>아직 게시 가능한 승인 문서가 없습니다.</p></section>'

    previous_html = ''.join(
        f'<li><a href="entries/{html.escape(entry.slug)}.html">{html.escape(entry.title_ko)}</a></li>'
        for entry in previous
    ) or '<li>이전 주차 연구가 아직 없습니다.</li>'

    return f'''<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Intelligence Diversity Lab</title>
{_render_page_style()}
{_render_language_script()}
</head>
<body data-lang="ko">
  <div class="shell">
    <div class="topbar">
      <div>
        <div class="brand">Intelligence Diversity Lab</div>
        <div class="meta">Generated at {generated_at}</div>
      </div>
      <div class="menu-wrap">
        <button class="menu-button" onclick="toggleMenu()">☰ Menu</button>
        <div id="menu-panel" class="menu-panel">
          <div class="menu-group">
            <div class="menu-label">Language</div>
            <button class="menu-action" onclick="applyLanguage('ko')">한국어</button>
            <button class="menu-action" onclick="applyLanguage('en')">English</button>
          </div>
          <div class="menu-group">
            <div class="menu-label">Navigate</div>
            <a class="menu-link" href="index.html">Home</a>
          </div>
        </div>
      </div>
    </div>

    <header class="hero">
      <h1 data-lang="ko">Intelligence Diversity Lab</h1>
      <h1 data-lang="en">Intelligence Diversity Lab</h1>
      <p data-lang="ko">이 페이지는 Intelligence Diversity Lab의 최신 연구 결과를 보여줍니다. 각 결과는 최근 1주 자료를 바탕으로 리서치, 원탁회의, 정리 문서화, 사람의 리뷰 과정을 거쳐 반영됩니다.</p>
      <p data-lang="en">This page presents the latest output from the Intelligence Diversity Lab. Each result is shaped through recent-source research, a structured roundtable, synthesis, and human review before publication.</p>
    </header>

    <main class="main-grid">
{latest_block}
      <section class="footer-archive">
        <h2 class="section-title" data-lang="ko">이전 주차 연구</h2>
        <h2 class="section-title" data-lang="en">Previous Weekly Research</h2>
        <ul class="archive-list">
          {previous_html}
        </ul>
      </section>
    </main>
  </div>
</body>
</html>
'''

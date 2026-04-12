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
        if (el.dataset.lang === lang) {
          el.removeAttribute('hidden');
        } else {
          el.setAttribute('hidden', 'hidden');
        }
      });
      document.querySelectorAll('[data-lang-toggle]').forEach((el) => {
        if (el.dataset.langToggle === lang) {
          el.setAttribute('hidden', 'hidden');
        } else {
          el.removeAttribute('hidden');
        }
      });
    }

    function toggleMenu() {
      const menu = document.getElementById('menu-panel');
      menu.classList.toggle('open');
    }

    document.addEventListener('click', (event) => {
      const menu = document.getElementById('menu-panel');
      const wrap = document.querySelector('.menu-wrap');
      if (menu && wrap && !wrap.contains(event.target)) {
        menu.classList.remove('open');
      }
    });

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
      --bg: linear-gradient(180deg, #f8f4ec 0%, #fcfbf7 24%, #fcfbf7 100%);
      --surface: rgba(255, 255, 255, 0.9);
      --surface-strong: #ffffff;
      --surface-soft: #f4ede1;
      --text: #1f1b16;
      --muted: #6d6458;
      --line: rgba(136, 112, 73, 0.16);
      --line-strong: rgba(136, 112, 73, 0.28);
      --accent: #7a5724;
      --accent-strong: #5d4016;
      --accent-soft: #efe2cc;
      --shadow: 0 18px 60px rgba(39, 31, 20, 0.08);
      --hero-shadow: 0 24px 80px rgba(58, 44, 27, 0.08);
      --radius-xl: 30px;
      --radius-lg: 24px;
      --radius-md: 18px;
      --content-width: 1120px;
    }

    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0;
      font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.8;
      letter-spacing: -0.01em;
    }
    a { color: var(--accent); text-decoration: none; }
    a:hover { color: var(--accent-strong); text-decoration: none; }
    .shell {
      max-width: var(--content-width);
      margin: 0 auto;
      padding: 28px 24px 80px;
    }
    .topbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      margin-bottom: 28px;
    }
    .brand-stack { display: flex; flex-direction: column; gap: 6px; }
    .brand {
      font-size: 12px;
      color: var(--muted);
      letter-spacing: 0.18em;
      text-transform: uppercase;
      font-weight: 700;
    }
    .brand-sub {
      font-size: 13px;
      color: var(--muted);
    }
    .menu-wrap {
      position: relative;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .lang-toggle {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 76px;
      height: 44px;
      padding: 0 14px;
      border-radius: 999px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.72);
      backdrop-filter: blur(14px);
      color: var(--text);
      font-size: 14px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 10px 30px rgba(40, 31, 20, 0.06);
    }
    .menu-button {
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.72);
      backdrop-filter: blur(14px);
      border-radius: 999px;
      padding: 11px 16px;
      cursor: pointer;
      box-shadow: 0 10px 30px rgba(40, 31, 20, 0.06);
      font-size: 13px;
      color: var(--text);
      transition: transform 0.18s ease, box-shadow 0.18s ease, background 0.18s ease;
    }
    .menu-button:hover {
      transform: translateY(-1px);
      box-shadow: 0 14px 36px rgba(40, 31, 20, 0.1);
      background: rgba(255,255,255,0.92);
    }
    .menu-panel {
      display: none;
      position: absolute;
      right: 0;
      top: 56px;
      width: 240px;
      background: rgba(255,255,255,0.94);
      backdrop-filter: blur(18px);
      border: 1px solid var(--line);
      border-radius: 22px;
      box-shadow: 0 24px 70px rgba(44, 35, 22, 0.14);
      padding: 16px;
      z-index: 10;
    }
    .menu-panel.open { display: block; }
    .menu-group { margin-bottom: 12px; }
    .menu-group:last-child { margin-bottom: 0; }
    .menu-label {
      font-size: 11px;
      color: var(--muted);
      margin-bottom: 8px;
      text-transform: uppercase;
      letter-spacing: 0.14em;
      font-weight: 700;
    }
    .menu-link, .menu-action {
      display: block;
      width: 100%;
      padding: 10px 12px;
      border-radius: 14px;
      color: var(--text);
      background: transparent;
      border: 0;
      text-align: left;
      font-size: 14px;
      cursor: pointer;
      transition: background 0.18s ease, color 0.18s ease;
    }
    .menu-link:hover, .menu-action:hover {
      background: var(--surface-soft);
      color: var(--accent-strong);
    }
    .hero, .panel, .post-card, .footer-archive {
      background: var(--surface);
      backdrop-filter: blur(12px);
      border: 1px solid var(--line);
      border-radius: var(--radius-lg);
      box-shadow: var(--shadow);
    }
    .hero {
      position: relative;
      overflow: hidden;
      padding: 42px 40px 38px;
      margin-bottom: 26px;
      box-shadow: var(--hero-shadow);
    }
    .hero::before {
      content: '';
      position: absolute;
      inset: 0;
      background: radial-gradient(circle at top right, rgba(189, 152, 91, 0.17), transparent 34%),
                  linear-gradient(135deg, rgba(255,255,255,0.72), rgba(255,255,255,0.18));
      pointer-events: none;
    }
    .hero-inner {
      position: relative;
      z-index: 1;
      max-width: 760px;
    }
    .eyebrow {
      display: inline-block;
      margin-bottom: 16px;
      padding: 6px 12px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent-strong);
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }
    .hero h1 {
      margin: 0 0 18px;
      font-size: clamp(2.4rem, 5vw, 4.6rem);
      line-height: 1.02;
      letter-spacing: -0.04em;
      max-width: 10ch;
    }
    .hero-copy {
      max-width: 680px;
      font-size: 18px;
      color: var(--muted);
      margin: 0 0 22px;
    }
    .hero-copy strong { color: var(--text); }
    .hero-metrics {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px;
      margin-top: 28px;
      max-width: 760px;
    }
    .metric {
      padding: 16px 18px;
      background: rgba(255,255,255,0.58);
      border: 1px solid rgba(122, 87, 36, 0.1);
      border-radius: 18px;
    }
    .metric-label {
      display: block;
      font-size: 11px;
      color: var(--muted);
      letter-spacing: 0.12em;
      text-transform: uppercase;
      font-weight: 700;
      margin-bottom: 8px;
    }
    .metric-value {
      font-size: 15px;
      color: var(--text);
      font-weight: 600;
      line-height: 1.45;
    }
    .meta {
      color: var(--muted);
      font-size: 13px;
      letter-spacing: 0.01em;
    }
    .main-grid {
      display: grid;
      grid-template-columns: minmax(0, 1.45fr) minmax(300px, 0.75fr);
      gap: 22px;
      align-items: start;
    }
    .main-column,
    .side-column {
      display: grid;
      gap: 22px;
    }
    .section-kicker {
      display: inline-block;
      margin-bottom: 14px;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--muted);
    }
    .section-title {
      margin: 0 0 14px;
      font-size: 28px;
      line-height: 1.15;
      letter-spacing: -0.03em;
    }
    .section-copy {
      margin: 0 0 18px;
      color: var(--muted);
      font-size: 15px;
    }
    .panel, .post-card, .footer-archive {
      padding: 30px;
    }
    .feature-card {
      padding: 34px;
      background: linear-gradient(180deg, rgba(255,255,255,0.95), rgba(255,255,255,0.82));
      border: 1px solid var(--line-strong);
    }
    .feature-title {
      margin: 8px 0 16px;
      font-size: clamp(1.8rem, 3vw, 2.8rem);
      line-height: 1.08;
      letter-spacing: -0.035em;
    }
    .feature-summary {
      margin: 0 0 22px;
      font-size: 17px;
      color: var(--muted);
      max-width: 54ch;
    }
    .feature-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 20px;
    }
    .button-primary,
    .button-secondary {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 12px 18px;
      border-radius: 999px;
      font-size: 14px;
      font-weight: 600;
      transition: transform 0.18s ease, box-shadow 0.18s ease, background 0.18s ease;
    }
    .button-primary {
      background: var(--accent);
      color: #fff;
      box-shadow: 0 12px 28px rgba(122, 87, 36, 0.22);
    }
    .button-primary:hover {
      transform: translateY(-1px);
      color: #fff;
      box-shadow: 0 16px 34px rgba(122, 87, 36, 0.28);
    }
    .button-secondary {
      background: rgba(255,255,255,0.9);
      color: var(--accent-strong);
      border: 1px solid var(--line);
    }
    .button-secondary:hover {
      transform: translateY(-1px);
      background: #fff;
    }
    .article-body h1:first-child,
    .article-body h2:first-child { margin-top: 0; }
    .article-body h1,
    .article-body h2,
    .article-body h3 {
      line-height: 1.18;
      margin-top: 34px;
      letter-spacing: -0.03em;
    }
    .article-body h1 { font-size: 2rem; }
    .article-body h2 { font-size: 1.5rem; }
    .article-body h3 { font-size: 1.15rem; }
    .article-body ul { padding-left: 22px; }
    .article-body p, .article-body li {
      margin: 0 0 12px;
      color: #302a22;
      font-size: 16px;
    }
    .chip-row {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 18px;
    }
    .chip {
      display: inline-block;
      padding: 7px 11px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent-strong);
      font-size: 12px;
      font-weight: 600;
      letter-spacing: 0.02em;
    }
    .reference-list, .archive-list {
      margin: 0;
      padding-left: 18px;
    }
    .reference-list li, .archive-list li {
      margin-bottom: 10px;
      color: #2f291f;
    }
    .archive-list a {
      color: var(--text);
      font-weight: 500;
    }
    .archive-list a:hover { color: var(--accent-strong); }
    .subtle { color: var(--muted); }
    .stack-tight > * + * { margin-top: 10px; }
    .footer-archive {
      grid-column: 1 / -1;
      padding-top: 24px;
      padding-bottom: 24px;
      background: rgba(255,255,255,0.72);
    }
    [hidden] { display: none !important; }
    @media (max-width: 960px) {
      .main-grid {
        grid-template-columns: minmax(0, 1fr);
      }
      .hero-metrics {
        grid-template-columns: 1fr;
      }
      .footer-archive {
        grid-column: auto;
      }
    }
    @media (max-width: 700px) {
      .shell {
        padding-left: 16px;
        padding-right: 16px;
      }
      .topbar {
        align-items: flex-start;
      }
      .hero {
        padding: 30px 22px 26px;
      }
      .hero h1 {
        max-width: none;
      }
      .panel, .post-card, .footer-archive, .feature-card {
        padding: 22px;
      }
      .section-title {
        font-size: 24px;
      }
      .feature-title {
        font-size: 2rem;
      }
      .feature-actions {
        flex-direction: column;
      }
      .button-primary,
      .button-secondary,
      .lang-toggle {
        width: 100%;
      }
      .menu-wrap {
        width: 100%;
      }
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
        <span class="section-kicker" data-lang="ko">Conversation Layer</span>
        <span class="section-kicker" data-lang="en">Conversation Layer</span>
        <h2 class="section-title" data-lang="ko">라운드테이블 대화록</h2>
        <h2 class="section-title" data-lang="en">Roundtable Transcript</h2>
        <p class="section-copy" data-lang="ko">이 연구 결과가 어떤 관점들의 긴장과 토론을 거쳐 나왔는지 보려면 아래 기록을 확인할 수 있습니다.</p>
        <p class="section-copy" data-lang="en">To see how this result emerged through tension and dialogue across perspectives, read the linked roundtable record below.</p>
        <div class="feature-actions">
          <a class="button-secondary" href="{entry.linked_transcript_slug}.html" data-lang="ko">대화록 보기</a>
          <a class="button-secondary" href="{entry.linked_transcript_slug}.html" data-lang="en">View transcript</a>
        </div>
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
      <div class="brand-stack">
        <div class="brand">Intelligence Diversity Lab</div>
        <div class="brand-sub" data-lang="ko">research surface for reviewed weekly thinking</div>
        <div class="brand-sub" data-lang="en">research surface for reviewed weekly thinking</div>
      </div>
      <div class="menu-wrap">
        <button class="lang-toggle" data-lang-toggle="ko" hidden onclick="applyLanguage('ko')">한글</button>
        <button class="lang-toggle" data-lang-toggle="en" hidden onclick="applyLanguage('en')">English</button>
        <button class="menu-button" onclick="toggleMenu()">☰ Menu</button>
        <div id="menu-panel" class="menu-panel">
          <div class="menu-group">
            <div class="menu-label">Language</div>
            <div class="menu-action">Use the visible toggle beside the menu</div>
          </div>
          <div class="menu-group">
            <div class="menu-label">Navigate</div>
            <a class="menu-link" href="../index.html">Home / Archive</a>
          </div>
        </div>
      </div>
    </div>

    <header class="hero">
      <div class="hero-inner">
        <span class="eyebrow" data-lang="ko">Reviewed Research Output</span>
        <span class="eyebrow" data-lang="en">Reviewed Research Output</span>
        <h1 data-lang="ko">{html.escape(entry.title_ko)}</h1>
        <h1 data-lang="en">{html.escape(entry.title_en)}</h1>
        <p class="hero-copy" data-lang="ko"><strong>최근 1주 자료 기반 리서치</strong>, 구조화된 원탁회의, 정리 문서화, 그리고 사람의 리뷰를 거쳐 반영된 IDL 연구 결과입니다.</p>
        <p class="hero-copy" data-lang="en">A reviewed IDL result shaped through <strong>last-week source research</strong>, a structured roundtable, synthesis, and human review before publication.</p>
        <div class="chip-row">
          <span class="chip">{html.escape(entry.document_type)}</span>
          <span class="chip">{html.escape(entry.date)}</span>
          <span class="chip">{html.escape(entry.status)}</span>
        </div>
      </div>
    </header>

    <main class="main-grid">
      <div class="main-column">
        <section class="post-card feature-card">
          <span class="section-kicker" data-lang="ko">Featured Note</span>
          <span class="section-kicker" data-lang="en">Featured Note</span>
          <h2 class="section-title" data-lang="ko">최신 주차 메인 포스팅</h2>
          <h2 class="section-title" data-lang="en">Latest Weekly Post</h2>
          <p class="feature-summary" data-lang="ko">{html.escape(entry.summary_ko)}</p>
          <p class="feature-summary" data-lang="en">{html.escape(entry.summary_en)}</p>
          <div class="article-body">
            {article_html}
          </div>
        </section>
      </div>

      <aside class="side-column">
{transcript_block}
        <section class="panel">
          <span class="section-kicker" data-lang="ko">Reference Layer</span>
          <span class="section-kicker" data-lang="en">Reference Layer</span>
          <h2 class="section-title" data-lang="ko">연구 레퍼런스</h2>
          <h2 class="section-title" data-lang="en">Reference Documents</h2>
          <div class="stack-tight" data-lang="ko">
            <div>
              <h3>Current window sources</h3>
              <ul class="reference-list">
                {''.join(f'<li>{item}</li>' for item in references_ko) or '<li>이번 문서에 별도 정리된 current window source가 없습니다.</li>'}
              </ul>
            </div>
            <div>
              <h3>Background anchors</h3>
              <ul class="reference-list">
                {''.join(f'<li>{item}</li>' for item in anchors_ko) or '<li>이번 문서에 별도 정리된 background anchor가 없습니다.</li>'}
              </ul>
            </div>
          </div>
          <div class="stack-tight" data-lang="en">
            <div>
              <h3>Current window sources</h3>
              <ul class="reference-list">
                {''.join(f'<li>{item}</li>' for item in references_en) or '<li>No explicit current-window references are listed in this document.</li>'}
              </ul>
            </div>
            <div>
              <h3>Background anchors</h3>
              <ul class="reference-list">
                {''.join(f'<li>{item}</li>' for item in anchors_en) or '<li>No explicit background anchors are listed in this document.</li>'}
              </ul>
            </div>
          </div>
        </section>
      </aside>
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
      <section class="post-card feature-card">
        <span class="section-kicker" data-lang="ko">Latest Weekly Feature</span>
        <span class="section-kicker" data-lang="en">Latest Weekly Feature</span>
        <div class="meta">{html.escape(latest.date)} · {html.escape(latest.status)} · {html.escape(latest.document_type)}</div>
        <h2 class="feature-title" data-lang="ko">{html.escape(latest.title_ko)}</h2>
        <h2 class="feature-title" data-lang="en">{html.escape(latest.title_en)}</h2>
        <p class="feature-summary" data-lang="ko">{html.escape(latest.summary_ko)}</p>
        <p class="feature-summary" data-lang="en">{html.escape(latest.summary_en)}</p>
        <div class="chip-row">
          <span class="chip">reviewed weekly note</span>
          <span class="chip">featured</span>
        </div>
        <div class="feature-actions">
          <a class="button-primary" href="entries/{html.escape(latest.slug)}.html" data-lang="ko">전체 글 보기</a>
          <a class="button-primary" href="entries/{html.escape(latest.slug)}.html" data-lang="en">Read full post</a>
          {f'<a class="button-secondary" href="entries/{latest.linked_transcript_slug}.html" data-lang="ko">대화록 보기</a><a class="button-secondary" href="entries/{latest.linked_transcript_slug}.html" data-lang="en">View transcript</a>' if latest.linked_transcript_slug else ''}
        </div>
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
      <div class="brand-stack">
        <div class="brand">Intelligence Diversity Lab</div>
        <div class="brand-sub" data-lang="ko">human-reviewed weekly research for multi-intelligence futures</div>
        <div class="brand-sub" data-lang="en">human-reviewed weekly research for multi-intelligence futures</div>
      </div>
      <div class="menu-wrap">
        <button class="lang-toggle" data-lang-toggle="ko" hidden onclick="applyLanguage('ko')">한글</button>
        <button class="lang-toggle" data-lang-toggle="en" hidden onclick="applyLanguage('en')">English</button>
        <button class="menu-button" onclick="toggleMenu()">☰ Menu</button>
        <div id="menu-panel" class="menu-panel">
          <div class="menu-group">
            <div class="menu-label">Language</div>
            <div class="menu-action">Use the visible toggle beside the menu</div>
          </div>
          <div class="menu-group">
            <div class="menu-label">Navigate</div>
            <a class="menu-link" href="index.html">Home</a>
          </div>
        </div>
      </div>
    </div>

    <header class="hero">
      <div class="hero-inner">
        <span class="eyebrow" data-lang="ko">Living Research Surface</span>
        <span class="eyebrow" data-lang="en">Living Research Surface</span>
        <h1 data-lang="ko">사람과 다양한 지능이 함께 번영하는 미래를 연구합니다.</h1>
        <h1 data-lang="en">Studying how humans can flourish with diverse forms of intelligence.</h1>
        <p class="hero-copy" data-lang="ko">이 페이지는 IDL의 <strong>최신 주간 연구 결과</strong>를 보여줍니다. 각 결과는 최근 1주 자료를 바탕으로 리서치, 원탁회의, 정리 문서화, 그리고 사람의 리뷰를 거쳐 반영됩니다.</p>
        <p class="hero-copy" data-lang="en">This page presents the <strong>latest weekly research output</strong> from IDL. Each result is shaped through recent-source research, a structured roundtable, synthesis, and human review before publication.</p>
        <div class="hero-metrics">
          <div class="metric">
            <span class="metric-label" data-lang="ko">Research Basis</span>
            <span class="metric-label" data-lang="en">Research Basis</span>
            <div class="metric-value" data-lang="ko">최근 1주 자료 + 배경 앵커</div>
            <div class="metric-value" data-lang="en">Last-week sources plus background anchors</div>
          </div>
          <div class="metric">
            <span class="metric-label" data-lang="ko">Review Method</span>
            <span class="metric-label" data-lang="en">Review Method</span>
            <div class="metric-value" data-lang="ko">원탁회의, 정리, 인간 리뷰</div>
            <div class="metric-value" data-lang="en">Roundtable, synthesis, and human review</div>
          </div>
          <div class="metric">
            <span class="metric-label" data-lang="ko">Archive Shape</span>
            <span class="metric-label" data-lang="en">Archive Shape</span>
            <div class="metric-value" data-lang="ko">최신 연구, 대화록, 누적 아카이브</div>
            <div class="metric-value" data-lang="en">Latest note, transcript, and growing archive</div>
          </div>
        </div>
      </div>
    </header>

    <main class="main-grid">
      <div class="main-column">
{latest_block}
      </div>
      <aside class="side-column">
        <section class="panel">
          <span class="section-kicker" data-lang="ko">How to Read</span>
          <span class="section-kicker" data-lang="en">How to Read</span>
          <h2 class="section-title" data-lang="ko">이 페이지를 보는 방법</h2>
          <h2 class="section-title" data-lang="en">How to read this homepage</h2>
          <p class="section-copy" data-lang="ko">먼저 최신 주차 메인 노트를 읽고, 필요하면 라운드테이블 대화록과 레퍼런스 층으로 내려가세요. 아래 footer에는 이전 주차 연구가 짧게 연결됩니다.</p>
          <p class="section-copy" data-lang="en">Start with the latest weekly note, then move into the roundtable transcript and references when you want more depth. The footer links quietly extend the archive backward.</p>
        </section>
        <section class="panel">
          <span class="section-kicker" data-lang="ko">Archive Status</span>
          <span class="section-kicker" data-lang="en">Archive Status</span>
          <h2 class="section-title" data-lang="ko">현재 상태</h2>
          <h2 class="section-title" data-lang="en">Current status</h2>
          <p class="section-copy" data-lang="ko">가장 최근 반영 시각은 {generated_at} 기준입니다. 최신 index 정렬은 날짜와 시간 기준으로 계산됩니다.</p>
          <p class="section-copy" data-lang="en">The latest generated state reflects {generated_at}. Index ordering now follows date-and-time recency rather than date alone.</p>
        </section>
      </aside>

      <section class="footer-archive">
        <span class="section-kicker" data-lang="ko">Archive</span>
        <span class="section-kicker" data-lang="en">Archive</span>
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
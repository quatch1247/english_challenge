#!/usr/bin/env python3
"""HTML template and generation utilities for 100-Day English Challenge."""

import os

PHASES = {
    1: "기초 일상 회화",
    2: "직장 기본 회화",
    3: "개발자 & 테크 회화",
    4: "비즈니스 커뮤니케이션",
    5: "소셜 & 관계 구축",
    6: "관용어 & 고급 표현",
    7: "실전 시나리오 & 마스터리",
}

PHASE_RANGES = {
    1: (1, 14),
    2: (15, 28),
    3: (29, 42),
    4: (43, 56),
    5: (57, 70),
    6: (71, 84),
    7: (85, 100),
}

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;500;600;700&display=swap');

:root {
    --primary: #4361ee;
    --primary-dark: #3a0ca3;
    --primary-light: #e8edff;
    --accent: #f72585;
    --bg: #f5f6fa;
    --card-bg: #ffffff;
    --text: #1a1a2e;
    --text-secondary: #5a6178;
    --border: #e4e7f1;
    --shadow: 0 2px 12px rgba(67, 97, 238, 0.08);
    --shadow-hover: 0 4px 20px rgba(67, 97, 238, 0.15);
    --radius: 14px;
    --tip-bg: #fffbeb;
    --tip-border: #f59e0b;
    --tip-text: #92400e;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: 'Inter', 'Noto Sans KR', -apple-system, BlinkMacSystemFont, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.7;
    padding: 2rem 1rem;
    max-width: 780px;
    margin: 0 auto;
    -webkit-font-smoothing: antialiased;
}

/* Header */
.header {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
    color: #fff;
    padding: 2.5rem 2rem;
    border-radius: var(--radius);
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}

.header::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 300px;
    height: 300px;
    background: rgba(255,255,255,0.06);
    border-radius: 50%;
}

.header::after {
    content: '';
    position: absolute;
    bottom: -30%;
    left: -10%;
    width: 200px;
    height: 200px;
    background: rgba(255,255,255,0.04);
    border-radius: 50%;
}

.phase-badge {
    display: inline-block;
    background: rgba(255,255,255,0.18);
    color: #fff;
    font-size: 0.75rem;
    font-weight: 600;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    letter-spacing: 0.5px;
    margin-bottom: 0.75rem;
    backdrop-filter: blur(4px);
}

.day-number {
    font-size: 0.85rem;
    font-weight: 500;
    opacity: 0.85;
    text-transform: uppercase;
    letter-spacing: 3px;
    margin-bottom: 0.3rem;
}

.title {
    font-size: 1.75rem;
    font-weight: 800;
    margin-bottom: 0.4rem;
    line-height: 1.3;
}

.subtitle {
    font-size: 1rem;
    opacity: 0.88;
    font-weight: 400;
}

/* Progress bar */
.progress-container {
    background: var(--card-bg);
    border-radius: var(--radius);
    padding: 1rem 1.5rem;
    margin-bottom: 2rem;
    box-shadow: var(--shadow);
    display: flex;
    align-items: center;
    gap: 1rem;
}

.progress-label {
    font-size: 0.8rem;
    font-weight: 600;
    color: var(--text-secondary);
    white-space: nowrap;
}

.progress-bar {
    flex: 1;
    height: 8px;
    background: var(--border);
    border-radius: 4px;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--primary), var(--accent));
    border-radius: 4px;
    transition: width 0.5s ease;
}

.progress-text {
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--primary);
    white-space: nowrap;
}

/* Sections */
.section {
    margin-bottom: 2rem;
}

.section-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: var(--primary-dark);
    padding: 0.6rem 0;
    margin-bottom: 0.8rem;
    border-bottom: 2px solid var(--border);
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* Expression Pairs */
.pair {
    background: var(--card-bg);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin-bottom: 0.6rem;
    box-shadow: var(--shadow);
    border-left: 4px solid var(--primary);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.pair:hover {
    transform: translateX(4px);
    box-shadow: var(--shadow-hover);
}

.pair .en {
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--text);
    margin-bottom: 0.2rem;
    line-height: 1.5;
}

.pair .kr {
    font-size: 0.92rem;
    font-weight: 400;
    color: var(--text-secondary);
    line-height: 1.5;
}

/* Tip */
.tip {
    background: var(--tip-bg);
    border-radius: var(--radius);
    padding: 1.5rem;
    border-left: 4px solid var(--tip-border);
    margin-top: 2rem;
}

.tip-header {
    font-size: 1rem;
    font-weight: 700;
    color: var(--tip-text);
    margin-bottom: 0.5rem;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}

.tip-content {
    font-size: 0.9rem;
    color: var(--tip-text);
    line-height: 1.8;
}

/* Navigation */
.nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 2.5rem;
    padding-top: 1.5rem;
    border-top: 2px solid var(--border);
    gap: 1rem;
}

.nav a {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    color: var(--primary);
    text-decoration: none;
    font-weight: 600;
    font-size: 0.9rem;
    padding: 0.6rem 1.2rem;
    border-radius: 10px;
    background: var(--primary-light);
    transition: all 0.2s ease;
}

.nav a:hover {
    background: var(--primary);
    color: #fff;
}

.nav-center a {
    background: none;
    color: var(--text-secondary);
    font-weight: 500;
}

.nav-center a:hover {
    background: var(--border);
    color: var(--text);
}

.nav-placeholder {
    width: 140px;
}

/* Footer */
.footer {
    text-align: center;
    margin-top: 2rem;
    padding: 1rem;
    font-size: 0.8rem;
    color: var(--text-secondary);
}

/* ===== PRINT STYLES ===== */
@media print {
    body {
        padding: 0;
        background: #fff;
        font-size: 11pt;
        max-width: 100%;
        color: #000;
    }

    .header {
        background: none !important;
        color: #000;
        border: 2px solid #333;
        padding: 1rem 1.5rem;
        border-radius: 0;
        page-break-after: avoid;
    }

    .header::before, .header::after {
        display: none;
    }

    .phase-badge {
        background: #eee;
        color: #333;
    }

    .day-number {
        color: #555;
    }

    .title {
        font-size: 1.4rem;
        color: #000;
    }

    .subtitle {
        color: #444;
    }

    .progress-container {
        display: none;
    }

    .section-title {
        color: #000;
        font-size: 1.1rem;
        border-bottom-color: #999;
    }

    .pair {
        box-shadow: none;
        border: 1px solid #ddd;
        border-left: 3px solid #333;
        border-radius: 0;
        padding: 0.5rem 0.8rem;
        margin-bottom: 0.4rem;
        page-break-inside: avoid;
    }

    .pair:hover {
        transform: none;
    }

    .pair .en {
        font-size: 10.5pt;
        color: #000;
    }

    .pair .kr {
        font-size: 9.5pt;
        color: #444;
    }

    .tip {
        border: 1px solid #ccc;
        border-left: 3px solid #f59e0b;
        border-radius: 0;
        page-break-inside: avoid;
    }

    .nav, .footer {
        display: none;
    }

    a {
        color: #000 !important;
        text-decoration: none !important;
    }
}

@media print and (max-width: 210mm) {
    .pair {
        padding: 0.4rem 0.6rem;
    }
}
"""


def generate_html(day_data, total_days=100):
    """Generate a complete HTML page for a single day."""
    d = day_data
    day_num = d["day"]
    phase_num = d.get("phase", 1)
    phase_name = PHASES.get(phase_num, "")
    progress_pct = round((day_num / total_days) * 100)

    # Build sections HTML
    sections_html = ""
    for sec in d["sections"]:
        pairs_html = ""
        for en, kr in sec["pairs"]:
            pairs_html += f'            <div class="pair"><div class="en">{en}</div><div class="kr">{kr}</div></div>\n'
        sections_html += f"""
        <div class="section">
            <div class="section-title">{sec["title"]}</div>
{pairs_html}
        </div>
"""

    # Tip
    tip_html = ""
    if d.get("tip"):
        tip_lines = d["tip"].replace("\n", "<br>")
        tip_html = f"""
        <div class="tip">
            <div class="tip-header">💡 오늘의 TIP</div>
            <div class="tip-content">{tip_lines}</div>
        </div>
"""

    # Navigation
    prev_link = f'<a href="day_{day_num-1:03d}.html">← Day {day_num-1}</a>' if day_num > 1 else '<span class="nav-placeholder"></span>'
    next_link = f'<a href="day_{day_num+1:03d}.html">Day {day_num+1} →</a>' if day_num < total_days else '<span class="nav-placeholder"></span>'

    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Day {day_num:03d}: {d["title_en"]} | 100일 영어 챌린지</title>
    <style>{CSS}</style>
</head>
<body>
    <div class="header">
        <div class="phase-badge">Phase {phase_num} · {phase_name}</div>
        <div class="day-number">Day {day_num:03d} / {total_days}</div>
        <div class="title">{d["title_en"]}</div>
        <div class="subtitle">🎯 {d["title_kr"]} — {d.get("desc", "")}</div>
    </div>

    <div class="progress-container">
        <span class="progress-label">진행률</span>
        <div class="progress-bar"><div class="progress-fill" style="width: {progress_pct}%"></div></div>
        <span class="progress-text">{day_num}/{total_days}</span>
    </div>

{sections_html}
{tip_html}

    <div class="nav">
        {prev_link}
        <span class="nav-center"><a href="index.html">📋 목차</a></span>
        {next_link}
    </div>

    <div class="footer">100일 영어 회화 챌린지 · Day {day_num}</div>
</body>
</html>"""
    return html


def write_days(days_list, output_dir=None):
    """Write HTML files for a list of day data dicts."""
    if output_dir is None:
        output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)
    for d in days_list:
        html = generate_html(d)
        filepath = os.path.join(output_dir, f"day_{d['day']:03d}.html")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"  ✅ day_{d['day']:03d}.html")


def generate_index(total_days_data, output_dir=None):
    """Generate index.html with table of contents."""
    if output_dir is None:
        output_dir = os.path.dirname(os.path.abspath(__file__))

    rows = ""
    current_phase = 0
    for d in sorted(total_days_data, key=lambda x: x["day"]):
        phase = d.get("phase", 1)
        if phase != current_phase:
            current_phase = phase
            phase_name = PHASES.get(phase, "")
            rows += f"""
            <tr class="phase-row">
                <td colspan="3">Phase {phase}: {phase_name} (Day {PHASE_RANGES[phase][0]}~{PHASE_RANGES[phase][1]})</td>
            </tr>"""
        rows += f"""
            <tr>
                <td class="day-col"><a href="day_{d['day']:03d}.html">Day {d['day']:03d}</a></td>
                <td class="title-col"><a href="day_{d['day']:03d}.html">{d['title_en']}</a></td>
                <td class="kr-col">{d['title_kr']}</td>
            </tr>"""

    index_html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>100일 영어 회화 챌린지 - 목차</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;500;600;700&display=swap');
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: 'Inter', 'Noto Sans KR', sans-serif;
            background: #f5f6fa; color: #1a1a2e;
            padding: 2rem 1rem; max-width: 900px; margin: 0 auto;
            line-height: 1.6;
        }}
        .hero {{
            background: linear-gradient(135deg, #4361ee 0%, #3a0ca3 50%, #f72585 100%);
            color: #fff; padding: 3rem 2.5rem; border-radius: 16px;
            margin-bottom: 2rem; text-align: center;
            position: relative; overflow: hidden;
        }}
        .hero::before {{
            content: ''; position: absolute; top: -50%; right: -30%;
            width: 400px; height: 400px;
            background: rgba(255,255,255,0.05); border-radius: 50%;
        }}
        .hero h1 {{ font-size: 2.2rem; font-weight: 800; margin-bottom: 0.5rem; }}
        .hero p {{ font-size: 1.05rem; opacity: 0.9; }}
        .hero .stats {{
            display: flex; justify-content: center; gap: 2rem; margin-top: 1.5rem;
        }}
        .hero .stat {{
            background: rgba(255,255,255,0.15); padding: 0.8rem 1.5rem;
            border-radius: 12px; backdrop-filter: blur(4px);
        }}
        .hero .stat-num {{ font-size: 1.5rem; font-weight: 800; }}
        .hero .stat-label {{ font-size: 0.75rem; opacity: 0.8; text-transform: uppercase; letter-spacing: 1px; }}
        table {{ width: 100%; border-collapse: collapse; background: #fff;
            border-radius: 14px; overflow: hidden; box-shadow: 0 2px 16px rgba(0,0,0,0.06); }}
        .phase-row td {{
            background: linear-gradient(90deg, #4361ee, #3a0ca3);
            color: #fff; font-weight: 700; font-size: 0.9rem;
            padding: 0.8rem 1.2rem; letter-spacing: 0.5px;
        }}
        tr:not(.phase-row) td {{
            padding: 0.6rem 1.2rem; border-bottom: 1px solid #f0f1f5;
        }}
        tr:not(.phase-row):hover td {{ background: #f8f9ff; }}
        .day-col {{ width: 90px; font-weight: 700; font-size: 0.85rem; color: #4361ee; }}
        .title-col {{ font-weight: 500; }}
        .kr-col {{ color: #5a6178; font-size: 0.9rem; }}
        a {{ color: inherit; text-decoration: none; }}
        a:hover {{ color: #4361ee; }}
        .footer {{ text-align: center; margin-top: 2rem; font-size: 0.8rem; color: #999; }}
        @media print {{
            body {{ padding: 0; background: #fff; }}
            .hero {{ background: none !important; color: #000; border: 2px solid #000; }}
            .hero::before {{ display: none; }}
            .stat {{ background: #eee !important; color: #000; }}
            table {{ box-shadow: none; }}
            .phase-row td {{ background: #ddd !important; color: #000; }}
            tr:not(.phase-row):hover td {{ background: none; }}
        }}
        @media (max-width: 600px) {{
            .hero .stats {{ flex-direction: column; gap: 0.5rem; }}
            .kr-col {{ display: none; }}
        }}
    </style>
</head>
<body>
    <div class="hero">
        <h1>🚀 100일 영어 회화 챌린지</h1>
        <p>교과서 영어가 아닌, 원어민이 실제로 쓰는 표현만 모았습니다</p>
        <div class="stats">
            <div class="stat"><div class="stat-num">100</div><div class="stat-label">Days</div></div>
            <div class="stat"><div class="stat-num">7</div><div class="stat-label">Phases</div></div>
            <div class="stat"><div class="stat-num">1,500+</div><div class="stat-label">Expressions</div></div>
        </div>
    </div>
    <table>
{rows}
    </table>
    <div class="footer">100일 영어 회화 챌린지 · 화이팅! 💪</div>
</body>
</html>"""

    filepath = os.path.join(output_dir, "index.html")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(index_html)
    print("  ✅ index.html")

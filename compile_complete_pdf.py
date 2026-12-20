import os
import sys
import re
import subprocess
from pathlib import Path
import markdown

BASE_DIR = Path(r"e:\University\10th sem\research")
MD_PATH = BASE_DIR / "thesis_code_explanation_and_viva_defense_master.md"
HTML_PATH = BASE_DIR / "thesis_defense_guide.html"
PDF_PATH = BASE_DIR / "thesis_code_explanation_and_viva_defense.pdf"

def build_html_with_math_and_styling(md_content: str) -> str:
    # Convert markdown to HTML with standard extensions
    raw_html = markdown.markdown(
        md_content,
        extensions=['extra', 'tables', 'fenced_code', 'nl2br']
    )

    # Post-process questions and answers for clean cards
    # Pattern: <h4>(\d+\..*?)</h4> followed by <p><strong>Answer:</strong> (.*?)</p>
    def qa_replacer(match):
        q_text = match.group(1)
        rest = match.group(2)
        return f'<div class="qa-card"><div class="qa-header"><h4>{q_text}</h4></div><div class="qa-body">{rest}</div></div>'

    # Wrap h4 numbered questions and answers
    processed_html = re.sub(
        r'<h4>(\d+\..*?)</h4>\s*(<p><strong>(?:Answer|Defense Answer):</strong>.*?</p>)',
        r'<div class="qa-card"><div class="qa-header"><h4>\1</h4></div><div class="qa-body">\2</div></div>',
        raw_html,
        flags=re.DOTALL
    )

    # Wrap Section 1-26 subsections cleanly
    processed_html = re.sub(
        r'<h4>(Section \d+.*?)</h4>',
        r'<div class="section-card"><h4 class="sec-title">\1</h4>',
        processed_html
    )

    full_document = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Thesis Code Architecture & Exhaustive Viva Voce Defense Compendium</title>

<!-- KaTeX support for mathematical equations -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body, {{
        delimiters: [
            {{left: '$$', right: '$$', display: true}},
            {{left: '$', right: '$', display: false}}
        ]
    }});"></script>

<style>
    @page {{
        size: A4 portrait;
        margin: 20mm 16mm 20mm 16mm;
        @bottom-right {{
            content: "Page " counter(page);
            font-size: 8pt;
            color: #718096;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }}
        @bottom-left {{
            content: "ICDAR 2019 SROIE v2 • Qwen2.5-VL-3B LoRA • Document Intelligence Thesis";
            font-size: 8pt;
            color: #718096;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }}
    }}

    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        font-size: 9.5pt;
        line-height: 1.55;
        color: #1a202c;
        background-color: #ffffff;
        margin: 0;
        padding: 0;
    }}

    /* Title & Headers */
    h1 {{
        color: #1a365d;
        font-size: 18pt;
        font-weight: 800;
        line-height: 1.25;
        margin-top: 24pt;
        margin-bottom: 8pt;
        border-bottom: 2.5px solid #2b6cb0;
        padding-bottom: 6pt;
        page-break-after: avoid;
    }}

    h1:first-of-type {{
        margin-top: 0;
    }}

    h2 {{
        color: #2b6cb0;
        font-size: 13pt;
        font-weight: 700;
        margin-top: 18pt;
        margin-bottom: 6pt;
        border-bottom: 1px solid #e2e8f0;
        padding-bottom: 4pt;
        page-break-after: avoid;
    }}

    h3 {{
        color: #2d3748;
        font-size: 11pt;
        font-weight: 700;
        margin-top: 14pt;
        margin-bottom: 4pt;
        page-break-after: avoid;
    }}

    h4 {{
        color: #2b6cb0;
        font-size: 10pt;
        font-weight: 700;
        margin: 0 0 4pt 0;
        page-break-after: avoid;
    }}

    p {{
        margin: 0 0 6pt 0;
    }}

    hr {{
        border: 0;
        height: 1px;
        background: #cbd5e0;
        margin: 16pt 0;
    }}

    /* QA Cards */
    .qa-card {{
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-left: 4px solid #3182ce;
        border-radius: 4px;
        padding: 8pt 10pt;
        margin-bottom: 10pt;
        page-break-inside: avoid;
        box-shadow: 0 1px 2px rgba(0,0,0,0.03);
    }}

    .qa-header {{
        margin-bottom: 4pt;
    }}

    .qa-header h4 {{
        color: #1a365d;
        font-size: 9.8pt;
        margin: 0;
    }}

    .qa-body {{
        background-color: #ffffff;
        border-left: 3px solid #38a169;
        border-radius: 2px;
        padding: 6pt 8pt;
        font-size: 9.2pt;
        color: #2d3748;
    }}

    .qa-body p:last-child {{
        margin-bottom: 0;
    }}

    /* Section Cards */
    .section-card {{
        margin-bottom: 12pt;
        page-break-inside: avoid;
    }}

    .sec-title {{
        color: #2b6cb0;
        font-size: 10.5pt;
        margin-top: 10pt;
        margin-bottom: 4pt;
        border-left: 3px solid #2b6cb0;
        padding-left: 6pt;
    }}

    /* Code & Pre */
    pre {{
        background-color: #1a202c;
        color: #edf2f7;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 8pt;
        line-height: 1.4;
        padding: 8pt 10pt;
        border-radius: 4px;
        overflow-x: auto;
        page-break-inside: avoid;
        margin: 6pt 0 8pt 0;
    }}

    code {{
        font-family: "Consolas", "Courier New", monospace;
        font-size: 8.5pt;
        background-color: #edf2f7;
        color: #c53030;
        padding: 1pt 3pt;
        border-radius: 2px;
    }}

    pre code {{
        background-color: transparent;
        color: #edf2f7;
        padding: 0;
        font-size: 8pt;
    }}

    /* Lists */
    ul, ol {{
        margin: 4pt 0 8pt 16pt;
        padding: 0;
    }}

    li {{
        margin-bottom: 3pt;
    }}

    /* Tables */
    table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 8.8pt;
        margin: 8pt 0 12pt 0;
        page-break-inside: avoid;
    }}

    th, td {{
        border: 1px solid #cbd5e0;
        padding: 5pt 7pt;
        text-align: left;
    }}

    th {{
        background-color: #edf2f7;
        color: #1a365d;
        font-weight: 700;
    }}

    tr:nth-child(even) {{
        background-color: #f7fafc;
    }}

    /* Math Formula Blocks */
    .katex-display {{
        margin: 6pt 0 !important;
        font-size: 1.05em;
    }}

    /* Part Page Breaks */
    #part-i-complete-line-by-line-code-architecture-system-design,
    #part-ii-exhaustive-viva-voce-defense-compendium-all-125-questions,
    #part-iii-the-10-critical-supervisor-audit-questions-defense-strategies,
    #part-iv-the-top-15-priority-viva-questions-defense-scripts,
    #part-v-empirical-verification-result-archive-synthesis {{
        page-break-before: always;
        margin-top: 0;
        padding-top: 10pt;
    }}
</style>
</head>
<body>

{processed_html}

</body>
</html>
"""
    return full_document

def generate_pdf():
    print(f">> Loading: {MD_PATH}")
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md_text = f.read()

    print(">> Transforming Markdown to Structured Academic HTML...")
    html_content = build_html_with_math_and_styling(md_text)

    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f">> HTML saved: {HTML_PATH} ({len(html_content):,} chars)")

    # Execute Chrome Headless compilation
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        raise FileNotFoundError(f"Chrome not found at {chrome_path}")

    print(">> Invoking Google Chrome Headless Vector PDF Engine...")
    cmd = [
        chrome_path,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--virtual-time-budget=8000",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={PDF_PATH}",
        str(HTML_PATH)
    ]

    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.stderr:
        print(f"   [Chrome Log] {res.stderr.strip()}")

    if PDF_PATH.exists() and PDF_PATH.stat().st_size > 0:
        pdf_size_mb = PDF_PATH.stat().st_size / (1024 * 1024)
        print(f"\n=======================================================")
        print(f" SUCCESS: PDF COMPILED SUCCESSFULLY!")
        print(f" File: {PDF_PATH}")
        print(f" Size: {pdf_size_mb:.2f} MB ({PDF_PATH.stat().st_size:,} bytes)")
        print(f"=======================================================\n")
    else:
        raise RuntimeError("PDF generation failed: Output file not created or 0 bytes.")

if __name__ == "__main__":
    generate_pdf()

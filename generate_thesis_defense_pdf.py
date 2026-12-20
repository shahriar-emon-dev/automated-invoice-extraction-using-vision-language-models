#!/usr/bin/env python3
"""
Thesis Code Architecture & Viva Voce Defense PDF Generator
=========================================================
Converts `thesis_code_explanation_and_viva_defense_master.md` into:
1. `thesis_defense_guide.html`: A publication-grade, KaTeX-enabled, printable HTML manual.
2. `thesis_code_explanation_and_viva_defense.pdf`: Direct PDF generation via WeasyPrint / ReportLab / Edge/Chrome headless.
"""

import os
import sys
import re
import html
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MD_PATH = BASE_DIR / "thesis_code_explanation_and_viva_defense_master.md"
HTML_OUTPUT = BASE_DIR / "thesis_defense_guide.html"
PDF_OUTPUT = BASE_DIR / "thesis_code_explanation_and_viva_defense.pdf"

# If markdown file not in current directory, check system brain directory
if not MD_PATH.exists():
    fallback = Path(r"C:\Users\ASUS\.gemini\antigravity\brain\118f25f2-d26b-403c-9d1e-78c0cff9eea9\thesis_code_explanation_and_viva_defense_master.md")
    if fallback.exists():
        MD_PATH = fallback

def markdown_to_html_academic(md_text: str) -> str:
    """Converts the defense markdown text into structured academic HTML with math support."""
    lines = md_text.splitlines()
    html_lines = []
    in_code_block = False
    in_list = False

    for line in lines:
        stripped = line.strip()

        # Code blocks
        if stripped.startswith("```"):
            if in_code_block:
                html_lines.append("</code></pre>")
                in_code_block = False
            else:
                lang = stripped[3:].strip()
                html_lines.append(f'<pre><code class="language-{lang}">')
                in_code_block = True
            continue

        if in_code_block:
            html_lines.append(html.escape(line))
            continue

        # End list if non-list line
        if in_list and not (stripped.startswith("- ") or stripped.startswith("* ") or re.match(r"^\d+\.\s+", stripped)):
            html_lines.append("</ul>")
            in_list = False

        # Blank lines
        if not stripped:
            html_lines.append("<p></p>")
            continue

        # Headers
        if stripped.startswith("# "):
            html_lines.append(f'<h1 class="part-title">{html.escape(stripped[2:])}</h1>')
            continue
        if stripped.startswith("## "):
            html_lines.append(f'<h2 class="section-title">{html.escape(stripped[3:])}</h2>')
            continue
        if stripped.startswith("### "):
            html_lines.append(f'<h3 class="subsection-title">{html.escape(stripped[4:])}</h3>')
            continue
        if stripped.startswith("#### "):
            header_text = html.escape(stripped[5:])
            if "Question" in header_text or re.match(r"^\d+\.", header_text):
                html_lines.append(f'<div class="question-card"><div class="question-header">{header_text}</div>')
            else:
                html_lines.append(f'<h4 class="subsubsection-title">{header_text}</h4>')
            continue

        # Horizontal rule
        if stripped == "---":
            html_lines.append("<hr class='section-divider'/>")
            continue

        # Unordered list
        if stripped.startswith("- ") or stripped.startswith("* "):
            if not in_list:
                html_lines.append("<ul>")
                in_list = True
            item_text = stripped[2:]
            # Format bold prefix
            item_text = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", item_text)
            item_text = re.sub(r"`(.*?)`", r"<code>\1</code>", item_text)
            html_lines.append(f"<li>{item_text}</li>")
            continue

        # Numbered list
        num_match = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if num_match:
            if not in_list:
                html_lines.append("<ol>")
                in_list = True
            item_text = num_match.group(2)
            item_text = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", item_text)
            item_text = re.sub(r"`(.*?)`", r"<code>\1</code>", item_text)
            html_lines.append(f"<li>{item_text}</li>")
            continue

        # Answer formatting
        if stripped.startswith("**Answer:**") or stripped.startswith("**Defense Answer:**"):
            ans_text = stripped
            ans_text = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", ans_text)
            ans_text = re.sub(r"`(.*?)`", r"<code>\1</code>", ans_text)
            html_lines.append(f'<div class="answer-box">{ans_text}</div></div>')
            continue

        # General text styling
        formatted = stripped
        formatted = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", formatted)
        formatted = re.sub(r"`(.*?)`", r"<code>\1</code>", formatted)
        html_lines.append(f"<p>{formatted}</p>")

    if in_list:
        html_lines.append("</ul>")

    body_content = "\n".join(html_lines)

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Thesis Architecture & Viva Voce Defense Compendium</title>
<!-- KaTeX for high-precision math rendering -->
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
        size: A4;
        margin: 18mm 16mm 18mm 16mm;
        @bottom-right {{
            content: "Page " counter(page);
            font-size: 8pt;
            color: #718096;
        }}
    }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        font-size: 10pt;
        line-height: 1.55;
        color: #1a202c;
        background-color: #ffffff;
        margin: 0;
        padding: 24px;
    }}
    .part-title {{
        font-size: 18pt;
        color: #1a365d;
        border-bottom: 2px solid #2b6cb0;
        padding-bottom: 6px;
        margin-top: 36px;
        page-break-before: always;
    }}
    .part-title:first-of-type {{
        page-break-before: avoid;
    }}
    .section-title {{
        font-size: 13pt;
        color: #2b6cb0;
        border-bottom: 1px solid #e2e8f0;
        padding-bottom: 4px;
        margin-top: 24px;
    }}
    .subsection-title {{
        font-size: 11pt;
        color: #2d3748;
        margin-top: 18px;
    }}
    .subsubsection-title {{
        font-size: 10.5pt;
        color: #4a5568;
        margin-top: 12px;
    }}
    .section-divider {{
        border: 0;
        height: 1px;
        background: #cbd5e0;
        margin: 20px 0;
    }}
    .question-card {{
        background-color: #f7fafc;
        border-left: 4px solid #3182ce;
        border-radius: 4px;
        padding: 10px 14px;
        margin: 14px 0;
        page-break-inside: avoid;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }}
    .question-header {{
        font-weight: 700;
        color: #2b6cb0;
        font-size: 10pt;
        margin-bottom: 6px;
    }}
    .answer-box {{
        background-color: #ffffff;
        border-left: 3px solid #38a169;
        padding: 8px 12px;
        margin-top: 6px;
        border-radius: 2px;
        font-size: 9.5pt;
        color: #2d3748;
    }}
    pre {{
        background-color: #2d3748;
        color: #edf2f7;
        padding: 10px 14px;
        border-radius: 6px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 8.5pt;
        overflow-x: auto;
        page-break-inside: avoid;
    }}
    code {{
        font-family: "Consolas", "Courier New", monospace;
        font-size: 8.8pt;
        background-color: #edf2f7;
        color: #c53030;
        padding: 1px 4px;
        border-radius: 3px;
    }}
    pre code {{
        background-color: transparent;
        color: #edf2f7;
        padding: 0;
    }}
    ul, ol {{
        margin: 6px 0 10px 20px;
        padding: 0;
    }}
    li {{
        margin-bottom: 4px;
    }}
    .no-print {{
        display: block;
        margin-bottom: 20px;
        padding: 14px;
        background: #ebf8ff;
        border: 1px solid #bee3f8;
        border-radius: 6px;
        color: #2c5282;
    }}
    @media print {{
        .no-print {{
            display: none !important;
        }}
        body {{
            padding: 0;
        }}
    }}
</style>
</head>
<body>

<div class="no-print">
    <strong>Academic Print Guide:</strong> To export as a perfect PDF with vectorized KaTeX math and full page numbering:
    <ol>
        <li>Press <code>Ctrl + P</code> (or right-click &gt; Print) in Chrome / Edge.</li>
        <li>Set <strong>Destination:</strong> Save as PDF.</li>
        <li>Set <strong>Margins:</strong> Default or Minimum.</li>
        <li>Check <strong>Background graphics</strong>.</li>
        <li>Click <strong>Save</strong>.</li>
    </ol>
</div>

{body_content}

</body>
</html>
"""
    return full_html

def compile_pdf():
    if not MD_PATH.exists():
        print(f"Error: Markdown file not found at {MD_PATH}")
        sys.exit(1)

    print(f">> Reading source markdown: {MD_PATH}")
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md_text = f.read()

    print(f">> Compiling high-definition HTML: {HTML_OUTPUT}")
    html_content = markdown_to_html_academic(md_text)
    with open(HTML_OUTPUT, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"   [SUCCESS] HTML exported: {HTML_OUTPUT}")

    # Check for WeasyPrint
    try:
        import weasyprint
        print(f">> Generating PDF via WeasyPrint: {PDF_OUTPUT}...")
        weasyprint.HTML(str(HTML_OUTPUT)).write_pdf(str(PDF_OUTPUT))
        print(f"   [SUCCESS] PDF generated: {PDF_OUTPUT}")
        return
    except ImportError:
        pass

    # Check for Chrome / Edge headless CLI
    browsers = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    ]
    for b in browsers:
        if os.path.exists(b):
            try:
                print(f">> Rendering headless PDF via browser ({Path(b).name})...")
                cmd = [
                    b,
                    "--headless",
                    "--disable-gpu",
                    f"--print-to-pdf={PDF_OUTPUT}",
                    str(HTML_OUTPUT)
                ]
                subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                if PDF_OUTPUT.exists():
                    print(f"   [SUCCESS] PDF generated: {PDF_OUTPUT}")
                    return
            except Exception as e:
                print(f"   [Notice] Browser headless render skipped: {e}")

    # ReportLab fallback if available
    try:
        import reportlab
        print(">> ReportLab detected. Note: For full KaTeX formula rendering, open thesis_defense_guide.html in browser and press Ctrl+P -> Save as PDF.")
    except ImportError:
        pass

    print("\n" + "="*70)
    print("READY FOR INSTANT PDF EXPORT:")
    print(f"1. Open '{HTML_OUTPUT}' in Chrome or Microsoft Edge.")
    print("2. Press Ctrl + P.")
    print("3. Destination: 'Save as PDF'. Check 'Background graphics'.")
    print("4. Click Save to get your publication-grade PDF manual.")
    print("="*70)

if __name__ == "__main__":
    compile_pdf()

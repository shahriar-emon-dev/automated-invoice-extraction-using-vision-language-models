import os
import sys
import re
import html
from pathlib import Path

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_header_footer(self, page_count):
        self.saveState()
        if self._pageNumber > 1:
            # Header
            self.setFont("Helvetica-Bold", 8)
            self.setFillColor(colors.HexColor("#2B6CB0"))
            self.drawString(40, 802, "AUTOMATED INVOICE EXTRACTION USING VISION-LANGUAGE MODELS")
            self.setFont("Helvetica", 7.5)
            self.setFillColor(colors.HexColor("#718096"))
            self.drawRightString(555, 802, "Master Thesis Code Architecture & Viva Voce Compendium")
            self.setStrokeColor(colors.HexColor("#CBD5E0"))
            self.setLineWidth(0.6)
            self.line(40, 796, 555, 796)

        # Footer on all pages
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.6)
        self.line(40, 42, 555, 42)
        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#718096"))
        self.drawString(40, 30, "Document Intelligence & VLM Research • ICDAR 2019 SROIE v2 Benchmark • Qwen2.5-VL-3B LoRA")
        self.drawRightString(555, 30, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()

def clean_for_reportlab(text):
    """Safely escapes text for ReportLab Paragraph XML while supporting bold, italic, and code."""
    # Escape basic XML chars first
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # Convert markdown bold
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    # Convert markdown code back
    text = re.sub(r"`(.*?)`", r'<font face="Courier" color="#C53030">\1</font>', text)
    # Convert markdown italics
    text = re.sub(r"\*(.*?)\*", r"<i>\1</i>", text)
    return text

def parse_and_build_pdf():
    md_path = Path(r"e:\University\10th sem\research\thesis_code_explanation_and_viva_defense_master.md")
    pdf_path = Path(r"e:\University\10th sem\research\thesis_code_explanation_and_viva_defense.pdf")

    print(f">> Reading source markdown: {md_path}")
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#1A365D"),
        spaceAfter=6
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#2B6CB0"),
        spaceAfter=14
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#1A365D"),
        spaceBefore=16,
        spaceAfter=8,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11.5,
        leading=15,
        textColor=colors.HexColor("#2B6CB0"),
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    h3_style = ParagraphStyle(
        'Heading3_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#2D3748"),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#2D3748"),
        spaceAfter=4
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        leftIndent=12,
        firstLineIndent=-8,
        textColor=colors.HexColor("#2D3748"),
        spaceAfter=3
    )

    question_title_style = ParagraphStyle(
        'QuestionTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#1A365D")
    )

    answer_style = ParagraphStyle(
        'AnswerBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#1A202C")
    )

    code_style = ParagraphStyle(
        'CodeSnippet',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#E2E8F0")
    )

    meta_label_style = ParagraphStyle(
        'MetaLabel',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#2B6CB0")
    )

    meta_val_style = ParagraphStyle(
        'MetaVal',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#2D3748")
    )

    story = []

    # Title Banner
    story.append(Paragraph("AUTOMATED INVOICE INFORMATION EXTRACTION USING VISION-LANGUAGE MODELS", title_style))
    story.append(Paragraph("A Unified Sequential Framework with Spatial Macro-Region Anchoring, PEFT LoRA Adaptation & Deterministic Validation", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#2B6CB0"), spaceAfter=10))

    # Parse markdown line by line
    lines = md_text.splitlines()
    i = 0
    total_lines = len(lines)

    in_meta_box = False
    meta_rows = []

    while i < total_lines:
        line = lines[i].strip()

        if not line:
            i += 1
            continue

        # Executive Metadata block
        if line.startswith("### Executive Metadata"):
            i += 1
            meta_data = []
            while i < total_lines and lines[i].strip().startswith("- "):
                mline = lines[i].strip()[2:]
                if ":" in mline:
                    k, v = mline.split(":", 1)
                    meta_data.append([
                        Paragraph(clean_for_reportlab(k.strip()), meta_label_style),
                        Paragraph(clean_for_reportlab(v.strip()), meta_val_style)
                    ])
                i += 1
            
            t = Table(meta_data, colWidths=[150, 365])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F7FAFC")),
                ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('TOPPADDING', (0,0), (-1,-1), 4),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('LEFTPADDING', (0,0), (-1,-1), 8),
                ('RIGHTPADDING', (0,0), (-1,-1), 8),
                ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor("#E2E8F0")),
            ]))
            story.append(t)
            story.append(Spacer(1, 10))
            continue

        # Major Part Header
        if line.startswith("# PART "):
            story.append(PageBreak())
            part_title = clean_for_reportlab(line[2:])
            story.append(Paragraph(part_title, h1_style))
            story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2B6CB0"), spaceAfter=8))
            i += 1
            continue

        # Level Header
        if line.startswith("## LEVEL ") or line.startswith("## "):
            sec_title = clean_for_reportlab(line[3:])
            story.append(Spacer(1, 6))
            story.append(Paragraph(sec_title, h2_style))
            story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#CBD5E0"), spaceAfter=6))
            i += 1
            continue

        # Subsections (Section 1, Section 2, etc.)
        if line.startswith("#### ") and not re.match(r"^#### \d+\.", line):
            sub_title = clean_for_reportlab(line[5:])
            story.append(Paragraph(sub_title, h3_style))
            i += 1
            continue

        # Question card: #### <number>. <question>
        q_match = re.match(r"^#### (\d+)\.\s*(.*)$", line)
        if q_match:
            q_num = q_match.group(1)
            q_text = q_match.group(2)
            i += 1
            
            # Read following lines until next header or answer
            answer_text = ""
            while i < total_lines:
                curr = lines[i].strip()
                if curr.startswith("#### ") or curr.startswith("## ") or curr.startswith("# ") or curr == "---":
                    break
                if curr.startswith("**Answer:**") or curr.startswith("**Defense Answer:**"):
                    ans_prefix, ans_content = curr.split(":**", 1) if ":**" in curr else ("**Answer", curr)
                    answer_text = ans_content.strip()
                    i += 1
                    # Collect multi-line answer if needed
                    while i < total_lines:
                        sub_curr = lines[i].strip()
                        if sub_curr.startswith("#### ") or sub_curr.startswith("## ") or sub_curr.startswith("# ") or sub_curr == "---":
                            break
                        if sub_curr:
                            answer_text += " " + sub_curr
                        i += 1
                    break
                else:
                    if curr:
                        q_text += " " + curr
                    i += 1

            # Format Question & Answer Box
            q_clean = clean_for_reportlab(f"Q{q_num}: {q_text}")
            ans_clean = clean_for_reportlab(answer_text if answer_text else "Pending empirical evaluation.")
            
            card_content = [
                [Paragraph(q_clean, question_title_style)],
                [Paragraph(ans_clean, answer_style)]
            ]
            
            card_table = Table(card_content, colWidths=[515])
            card_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (0,0), colors.HexColor("#EDF2F7")),
                ('BACKGROUND', (0,1), (0,1), colors.HexColor("#FFFFFF")),
                ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor("#CBD5E0")),
                ('LINEBELOW', (0,0), (0,0), 0.6, colors.HexColor("#CBD5E0")),
                ('TOPPADDING', (0,0), (-1,-1), 4),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('LEFTPADDING', (0,0), (-1,-1), 8),
                ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ]))
            story.append(KeepTogether([card_table, Spacer(1, 6)]))
            continue

        # Code block
        if line.startswith("```"):
            i += 1
            code_lines = []
            while i < total_lines and not lines[i].strip().startswith("```"):
                code_lines.append(html.escape(lines[i]))
                i += 1
            i += 1 # skip ending ```
            code_text = "<br/>".join(code_lines)
            code_table = Table([[Paragraph(code_text, code_style)]], colWidths=[515])
            code_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#2D3748")),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 8),
                ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ]))
            story.append(KeepTogether([code_table, Spacer(1, 5)]))
            continue

        # Bullet points
        if line.startswith("- ") or line.startswith("* "):
            b_text = clean_for_reportlab(line[2:])
            story.append(Paragraph(f"• {b_text}", bullet_style))
            i += 1
            continue

        # Numbered list (in text, not questions)
        num_match = re.match(r"^(\d+)\.\s*(.*)$", line)
        if num_match:
            n_num = num_match.group(1)
            n_text = clean_for_reportlab(num_match.group(2))
            story.append(Paragraph(f"<b>{n_num}.</b> {n_text}", bullet_style))
            i += 1
            continue

        # Horizontal rule
        if line == "---":
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#E2E8F0"), spaceAfter=6, spaceBefore=6))
            i += 1
            continue

        # General paragraph
        p_clean = clean_for_reportlab(line)
        story.append(Paragraph(p_clean, body_style))
        i += 1

    print(f">> Building PDF with NumberedCanvas to: {pdf_path}")
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f">> [SUCCESS] Generated: {pdf_path} ({os.path.getsize(pdf_path):,} bytes)")

if __name__ == "__main__":
    parse_and_build_pdf()

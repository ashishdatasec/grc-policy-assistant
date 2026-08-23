from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import date

print("Step 1: Reading gap analysis results...")
with open("gap_analysis_results.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

# Split the file into sections using our "====" separator
sections = raw_text.split("=" * 80)

print("Step 2: Building the PDF...")
doc = SimpleDocTemplate("Regulatory_Gap_Analysis_Report.pdf", pagesize=letter,
                         topMargin=0.75*inch, bottomMargin=0.75*inch)
styles = getSampleStyleSheet()

title_style = ParagraphStyle('TitleStyle', parent=styles['Title'], fontSize=18, spaceAfter=6)
subtitle_style = ParagraphStyle('SubtitleStyle', parent=styles['Normal'], fontSize=10,
                                 textColor=colors.grey, spaceAfter=24)
heading_style = ParagraphStyle('HeadingStyle', parent=styles['Heading2'], fontSize=13,
                                spaceBefore=16, spaceAfter=8, textColor=colors.HexColor('#1a3c6e'))
body_style = ParagraphStyle('BodyStyle', parent=styles['Normal'], fontSize=10.5, leading=15, spaceAfter=6)

story = []
story.append(Paragraph("Regulatory Compliance Gap Analysis Report", title_style))
story.append(Paragraph(f"Generated on {date.today().strftime('%d %B %Y')} | Comparing: DPDP Circular 2026/014 vs Company BYOD Policy", subtitle_style))

for section in sections:
    section = section.strip()
    if not section:
        continue
    lines = section.split("\n")
    topic_line = lines[0].replace("TOPIC:", "").strip()
    body_text = "\n".join(lines[1:]).strip()

    story.append(Paragraph(topic_line.title(), heading_style))
    # Replace newlines with line breaks for PDF, escape special chars minimally
    body_text_html = body_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>")
    story.append(Paragraph(body_text_html, body_style))

doc.build(story)
print("Step 3: Report saved as Regulatory_Gap_Analysis_Report.pdf")
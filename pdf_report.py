import re
from fpdf import FPDF

def clean_text(text):
    return text.encode("latin-1", "replace").decode("latin-1")

def split_bold(text):
    text = re.sub(r'\*(?!\*)([^*]+?)\*(?!\*)', r'\1', text)
    segments = []
    last_end = 0
    for m in re.finditer(r'\*\*(.+?)\*\*', text):
        if m.start() > last_end:
            segments.append((text[last_end:m.start()], False))
        segments.append((m.group(1), True))
        last_end = m.end()
    if last_end < len(text):
        segments.append((text[last_end:], False))
    if not segments:
        segments.append((text, False))
    return segments

def write_rich_line(pdf, text, base_size=10):
    text = clean_text(text)
    for part, bold in split_bold(text):
        if part == "":
            continue
        pdf.set_font("Helvetica", "B" if bold else "", base_size)
        pdf.write(6, part)
    pdf.ln(6)

def is_horizontal_rule(line):
    stripped = line.strip()
    return len(stripped) >= 3 and all(ch in "-*_" for ch in stripped)

def generate_pdf(results_dict):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(30, 30, 90)
    pdf.cell(0, 12, "Regulatory Gap Analysis Report", ln=True)
    pdf.set_draw_color(30, 30, 90)
    pdf.set_line_width(0.6)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(8)
    pdf.set_text_color(0, 0, 0)
    pdf.set_line_width(0.2)

    for topic, analysis in results_dict.items():
        pdf.set_font("Helvetica", "B", 13)
        pdf.set_text_color(180, 60, 20)
        pdf.multi_cell(0, 8, clean_text(topic.title()))
        pdf.set_text_color(0, 0, 0)
        pdf.ln(2)

        for raw_line in analysis.split("\n"):
            line = raw_line.strip()

            if not line:
                pdf.ln(2)
                continue

            if is_horizontal_rule(line):
                continue

            heading_match = re.match(r'^#{1,4}\s*(.*)$', line)
            if heading_match:
                heading_text = heading_match.group(1)
                pdf.ln(1)
                for part, bold in split_bold(heading_text):
                    if part == "":
                        continue
                    pdf.set_font("Helvetica", "B", 11)
                    pdf.write(6, clean_text(part))
                pdf.ln(7)
                continue

            if line.startswith(">"):
                quote_text = line.lstrip(">").strip()
                pdf.set_text_color(90, 90, 90)
                pdf.write(6, "    ")
                write_rich_line(pdf, quote_text, base_size=10)
                pdf.set_text_color(0, 0, 0)
                continue

            bullet_match = re.match(r'^[-*]\s+(.*)$', line)
            if bullet_match:
                bullet_text = bullet_match.group(1)
                pdf.write(6, "   -  ")
                write_rich_line(pdf, bullet_text, base_size=10)
                continue

            write_rich_line(pdf, line, base_size=10)

        pdf.ln(4)
        pdf.set_draw_color(200, 200, 200)
        pdf.set_line_width(0.2)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(6)

    return bytes(pdf.output())
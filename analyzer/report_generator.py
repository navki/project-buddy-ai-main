from fpdf import FPDF
from io import BytesIO
import unicodedata

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Project Buddy - Feedback Report", ln=True, align="C")

    def chapter_body(self, text):
        self.set_font("Arial", "", 12)
        clean_text = unicodedata.normalize('NFKD', text).encode('latin-1', 'ignore').decode('latin-1')
        self.multi_cell(0, 10, clean_text)
        self.ln()

    def add_feedback(self, feedback_list):
        for i, fb in enumerate(feedback_list, 1):
            self.set_font("Arial", "B", 12)
            self.cell(0, 10, f"Issue {i}:", ln=True)
            issue_text = fb["issue"] if isinstance(fb, dict) and "issue" in fb else str(fb)
            self.chapter_body(issue_text)

def generate_feedback_pdf(feedback_list):
    pdf = PDF()
    pdf.add_page()
    pdf.add_feedback(feedback_list)

    buffer = BytesIO()
    # 'S' returns the content as bytes
    pdf_output = pdf.output(dest='S').encode('latin-1')
    buffer.write(pdf_output)
    buffer.seek(0)
    return buffer

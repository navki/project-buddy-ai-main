# analyzer/doc_parser.py

from PyPDF2 import PdfReader
from docx import Document

def extract_text_from_pdf(file):
    reader = PdfReader(file)
    paragraphs = []

    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            for para in text.split('\n'):
                if para.strip():
                    paragraphs.append({"page": i + 1, "text": para.strip()})

    return paragraphs

def extract_text_from_docx(file):
    doc = Document(file)
    paragraphs = []

    for i, para in enumerate(doc.paragraphs):
        if para.text.strip():
            # Since DOCX doesn't have clear pages, assign all as page 1 or simulate based on breaks
            paragraphs.append({"page": 1, "text": para.text.strip()})

    return paragraphs

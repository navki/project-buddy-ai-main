import streamlit as st
from analyzer.doc_parser import extract_text_with_pages
from analyzer.verifier import verify_document_format
from analyzer.report_generator import generate_feedback_pdf

st.set_page_config(page_title="Project Buddy", layout="centered")
st.title("📘 Project Buddy - Your AI Documentation Assistant")

instr_file = st.file_uploader("📥 Upload Instruction PDF (Optional)", type=["pdf"])
proj_file = st.file_uploader("📥 Upload Your Project Document", type=["pdf"])
skip_input = st.text_input("🔍 Optional: Sections to Skip Border Check\n(Declaration, Acknowledgement, etc.)", "Declaration, Acknowledgement")

# 👉 Function to extract rules from instruction PDF
def extract_rules_from_instruction(instr_file):
    instruction_paragraphs = extract_text_with_pages(instr_file)
    rules = []

    for para in instruction_paragraphs:
        text = para['text'].lower()

        if "font size" in text:
            if "12" in text:
                rules.append({"check": "font_size", "value": 12})
            elif "11" in text:
                rules.append({"check": "font_size", "value": 11})

        if "border" in text:
            if "must have" in text or "required" in text:
                rules.append({"check": "border", "value": True})
            elif "no border" in text or "not required" in text:
                rules.append({"check": "border", "value": False})

        # Expand to detect bold, alignment, spacing, etc., if needed
        if "bold" in text and "title" in text:
            rules.append({"check": "title_bold", "value": True})

        if "center" in text and "title" in text:
            rules.append({"check": "title_align", "value": "center"})

    return rules


if instr_file and proj_file:
    st.success("✅ Files uploaded successfully.")
    skip_keywords = [s.strip() for s in skip_input.split(",") if s.strip()]

    with st.spinner("🔍 Analyzing your documentation..."):
        paragraphs = extract_text_with_pages(proj_file)
        rules = extract_rules_from_instruction(instr_file)

        feedback = verify_document_format(paragraphs, rules, skip_keywords)

    st.subheader("📋 Feedback:")
    if feedback:
        for item in feedback:
            msg = item["message"]
            page = item["page"]
            highlight = item["highlight"]

            st.markdown(
                f"<a href='#page-{page}' style='color:red;'>{msg} (See Page {page})</a>",
                unsafe_allow_html=True
            )
            with st.expander(f"📝 Highlight from Page {page}"):
                st.markdown(f"<div style='background-color:#fff3cd;padding:10px;border-radius:10px;'>{highlight}</div>", unsafe_allow_html=True)
    else:
        st.success("🎉 All formatting matches perfectly!")

    pdf_buffer = generate_feedback_pdf([item['message'] for item in feedback])
    st.download_button(
        label="📥 Download PDF Report",
        data=pdf_buffer,
        file_name="project_feedback_report.pdf",
        mime="application/pdf"
    )
    
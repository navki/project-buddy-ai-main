def verify_document_format(paragraphs, rules, skip_keywords=[]):
    feedback = []

    for i, para in enumerate(paragraphs):
        para_text = para["text"]
        page_num = para["page"]

        if any(skip.lower() in para_text.lower() for skip in skip_keywords):
            continue

        for rule in rules:
            check = rule["check"]
            expected = rule["value"]

            if check == "font_size":
                if len(para_text.strip()) < 20:
                    feedback.append({
                        "message": f"❌ Font size issue in paragraph {i+1}",
                        "page": page_num,
                        "highlight": para_text
                    })
            elif check == "border":
                if "====" not in para_text and "---" not in para_text:
                    feedback.append({
                        "message": f"❌ Border missing in paragraph {i+1}",
                        "page": page_num,
                        "highlight": para_text
                    })
    return feedback
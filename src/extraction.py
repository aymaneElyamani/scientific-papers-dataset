"""Extraction utilities for the scientific papers dataset."""

def extract_pdf_text(pdf_path):

    try:
        reader = PdfReader(pdf_path)

        all_text = []

        for page in reader.pages:
            text = page.extract_text()

            if text:
                all_text.append(text)
            else:
                all_text.append("")

        full_text = "\n".join(all_text)

        if not full_text.strip():
            return {
                "text": "",
                "status": "empty_text",
                "page_count": len(reader.pages)
            }

        return {
            "text": full_text,
            "status": "success",
            "page_count": len(reader.pages)
        }

    except Exception as e:
        return {
            "text": "",
            "status": "error",
            "page_count": 0,
            "error": str(e)
        }
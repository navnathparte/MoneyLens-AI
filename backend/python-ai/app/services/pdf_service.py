import fitz


def extract_text_from_pdf(file_path: str) -> dict:
    try:
        document = fitz.open(file_path)

        pages = []
        total_characters = 0

        for page_number, page in enumerate(document):
            text = page.get_text("text").strip()

            pages.append({"page": page_number + 1, "text": text, "characters": len(text)})

            total_characters += len(text)

        document.close()

        return {
            "success": True,
            "page_count": len(pages),
            "total_characters": total_characters,
            "pages": pages,
        }

    except Exception as error:
        return {"success": False, "message": str(error)}

from PyPDF2 import PdfReader

def extract_text_from_pdf(file_path: str) -> str:
    """
    Reads a PDF file and extracts text from all pages.
    """
    reader = PdfReader(file_path)
    text = ""

    for page_number, page in enumerate(reader.pages):
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text

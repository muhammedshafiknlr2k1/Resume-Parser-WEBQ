from PyPDF2 import PdfReader
from .ocr import extract_text_from_image_pdf

def parse_pdf(path):
    try:
        reader = PdfReader(path)
        text = ''
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + '\n'

        if not text.strip():
            text = extract_text_from_image_pdf(path)

        return text
    except:
        return ''

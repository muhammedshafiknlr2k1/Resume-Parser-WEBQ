import pytesseract
from pdf2image import convert_from_path

def extract_text_from_image_pdf(path):
    text = ''
    images = convert_from_path(path)
    for img in images:
        text += pytesseract.image_to_string(img) + '\n'
    return text

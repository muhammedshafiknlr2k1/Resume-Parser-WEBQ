from docx import Document

def parse_word(path):
    try:
        doc = Document(path)
        text = ''
        for para in doc.paragraphs:
            text += para.text + '\n'
        return text
    except:
        return ''

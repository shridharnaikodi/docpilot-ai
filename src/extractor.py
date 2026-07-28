from pypdf import PdfReader
from docx import Document


def extract_pdf(uploaded_file):
    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_docx(uploaded_file):
    doc = Document(uploaded_file)

    text = ""

    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_txt(uploaded_file):
    return uploaded_file.read().decode("utf-8")
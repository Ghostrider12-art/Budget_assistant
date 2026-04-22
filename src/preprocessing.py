from PyPDF2 import PdfReader

def load_pdfs(file_paths):
    text = ""
    for path in file_paths:
        pdf_reader = PdfReader(path)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text
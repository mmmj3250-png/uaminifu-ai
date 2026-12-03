import hashlib
from pypdf import PdfReader
import io

def calculate_file_hash(file_bytes):
    return hashlib.sha256(file_bytes).hexdigest()

def extract_pdf_text(file_bytes):
    reader = PdfReader(io.BytesIO(file_bytes))
    pages = []
    full_text = []

    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = text.strip()
        pages.append({"page": i, "text": text})
        if text:
            full_text.append(f"--- Page {i} ---\n{text}")

    return {
        "pages": pages,
        "full_text": "\n\n".join(full_text),
        "page_count": len(pages)
    }

def process_pdf(file_bytes, filename):
    file_hash = calculate_file_hash(file_bytes)
    extracted = extract_pdf_text(file_bytes)

    return {
        "filename": filename,
        "file_hash": file_hash,
        "full_text": extracted["full_text"],
        "pages": extracted["pages"],
        "page_count": extracted["page_count"]
    }

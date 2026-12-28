from io import BytesIO
from typing import BinaryIO

from pypdf import PdfReader

MAX_PDF_BYTES = 5 * 1024 * 1024


class PDFValidationError(ValueError):
    """Raised when an uploaded PDF is invalid or unreadable."""


def validate_and_extract(uploaded_file: BinaryIO):
    """Validate an uploaded PDF and extract readable text."""
    if uploaded_file is None:
        raise PDFValidationError("Please upload your resume PDF.")

    filename = getattr(uploaded_file, "name", "resume.pdf")
    if not filename.lower().endswith(".pdf"):
        raise PDFValidationError("Invalid file type. Please upload a PDF file.")

    data = uploaded_file.getvalue()
    if len(data) > MAX_PDF_BYTES:
        raise PDFValidationError("PDF exceeds the 5 MB size limit.")
    if len(data) == 0:
        raise PDFValidationError("The uploaded PDF is empty.")
    if not data.lstrip().startswith(b"%PDF-"):
        raise PDFValidationError("The uploaded file is not a valid PDF document.")

    try:
        reader = PdfReader(BytesIO(data))
        if getattr(reader, "is_encrypted", False):
            try:
                reader.decrypt("")
            except Exception as exc:
                raise PDFValidationError("This PDF is password protected and cannot be read.") from exc

        text_parts = []
        for page in reader.pages:
            page_text = page.extract_text() or ""
            if page_text:
                text_parts.append(page_text)
        text = "\n".join(text_parts).strip()
    except PDFValidationError:
        raise
    except Exception as exc:
        raise PDFValidationError("Could not read this PDF. Please upload a standard text-based PDF.") from exc

    if len(text) < 40:
        raise PDFValidationError("No readable text found. The PDF may be blank or scanned as an image.")

    # Normalize and limit whitespace while preserving useful structure.
    lines = [" ".join(line.split()) for line in text.splitlines()]
    return "\n".join(line for line in lines if line)

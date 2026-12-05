from csv import reader
from io import BytesIO
from pathlib import Path
import zipfile

import pymupdf
import pytesseract
from docx import Document
from PIL import Image
from pypdf import PdfReader


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def extract_text_with_ocr(file_bytes: bytes) -> tuple[str, int]:
    """
    Extract text from scanned PDF pages using Tesseract OCR.
    Returns the extracted text and the number of pages processed.
    """
    pdf_document = pymupdf.open(stream=file_bytes, filetype="pdf")

    extracted_pages = []

    try:
        for page in pdf_document:
            # Render PDF page into an image
            pixmap = page.get_pixmap(
                matrix=pymupdf.Matrix(2, 2),
                alpha=False,
            )

            image = Image.open(
                BytesIO(pixmap.tobytes("png"))
            )

            # Extract text using Tesseract
            page_text = pytesseract.image_to_string(
                image,
                lang="eng",
            )

            extracted_pages.append(page_text)

        text = "\n".join(extracted_pages).strip()
        return text, len(pdf_document)

    finally:
        pdf_document.close()


def validate_file_content(
    file_bytes: bytes,
    extension: str,
) -> str | None:
    """
    Check whether the uploaded file content matches its extension.
    Returns an error message if invalid, otherwise None.
    """
    if extension == ".pdf":
        if b"%PDF-" not in file_bytes[:1024]:
            return "File content does not appear to be a valid PDF."

    elif extension == ".docx":
        try:
            with zipfile.ZipFile(BytesIO(file_bytes)) as archive:
                if "word/document.xml" not in archive.namelist():
                    return "Invalid DOCX structure."

                if archive.testzip() is not None:
                    return "DOCX file contains corrupted data."

        except zipfile.BadZipFile:
            return "File content is not a valid DOCX document."

    elif extension == ".txt":
        try:
            file_bytes.decode("utf-8-sig")
        except UnicodeDecodeError:
            return "TXT file must use UTF-8 encoding."

    return None


def extract_document_text(
    file_bytes: bytes,
    filename: str,
) -> dict:
    """
    Extract text from PDF, DOCX or TXT documents.
    Returns extracted text and basic document metadata.
    """
    extension = Path(filename).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        return {
            "success": False,
            "filename": filename,
            "document_type": extension or "unknown",
            "text": None,
            "character_count": 0,
            "error": "Unsupported document format.",
        }

    validation_error = validate_file_content(
        file_bytes,
        extension,
    )

    if validation_error:
        return {
            "success": False,
            "filename": filename,
            "document_type": extension[1:],
            "text": None,
            "character_count": 0,
            "page_count": None,
            "error": validation_error,
        }

    try:
        extraction_method = "native"

        
        if extension == ".pdf":
            pdf_reader = PdfReader(BytesIO(file_bytes))

            if pdf_reader.is_encrypted:
                return {
                    "success": False,
                    "filename": filename,
                    "document_type": "pdf",
                    "text": None,
                    "character_count": 0,
                    "page_count": None,
                    "error": (
                        "Password-protected PDF. "
                        "Human review required."
                    ),
                }

            extracted_pages = []
            ocr_used = False
            page_count = len(pdf_reader.pages)

            pdf_document = pymupdf.open(
                stream=file_bytes,
                filetype="pdf"
            )

            try:
                for index, page in enumerate(pdf_reader.pages):

                    page_text = page.extract_text() or ""

                    if not page_text.strip():
                        # Render only the page that needs OCR
                        pixmap = pdf_document[index].get_pixmap(
                            matrix=pymupdf.Matrix(2, 2),
                            alpha=False
                        )

                        image = Image.open(
                            BytesIO(pixmap.tobytes("png"))
                        )

                        page_text = pytesseract.image_to_string(
                            image,
                            lang="eng"
                        )

                        ocr_used = True

                    extracted_pages.append(page_text)

            finally:
                pdf_document.close()

            text = "\n".join(extracted_pages).strip()

            extraction_method = "ocr" if ocr_used else "native"


        elif extension == ".docx":
            document = Document(BytesIO(file_bytes))

            content = []

            # Extract ordinary paragraphs
            for paragraph in document.paragraphs:
                if paragraph.text.strip():
                    content.append(
                        paragraph.text.strip()
                    )

            # Extract text from tables
            for table in document.tables:
                for row in table.rows:
                    row_content = []

                    for cell in row.cells:
                        cell_text = cell.text.strip()

                        if cell_text:
                            row_content.append(cell_text)

                    if row_content:
                        content.append(
                            " | ".join(row_content)
                        )

            text = "\n".join(content)
            page_count = None

        else:
            text = file_bytes.decode("utf-8-sig")
            page_count = None

        text = text.strip()

        if not text:
            return {
                "success": False,
                "filename": filename,
                "document_type": extension[1:],
                "text": None,
                "character_count": 0,
                "page_count": page_count,
                "error": (
                    "No readable text found. "
                    "The document may be scanned or empty."
                ),
            }

        return {
            "success": True,
            "filename": filename,
            "document_type": extension[1:],
            "text": text,
            "extraction_method": extraction_method,
            "character_count": len(text),
            "page_count": page_count,
            "error": None,
        }

    except Exception as error:
        return {
            "success": False,
            "filename": filename,
            "document_type": extension[1:],
            "text": None,
            "character_count": 0,
            "page_count": None,
            "error": f"Document extraction failed: {error}",
        }
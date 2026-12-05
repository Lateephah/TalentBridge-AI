
from fastapi import FastAPI, UploadFile, File, HTTPException

from app.document_processor import extract_document_text, SUPPORTED_EXTENSIONS


app = FastAPI(
    title="TalentBridge Document Processing API",
    description="Document extraction service for TalentBridge AI.",
    version="1.1.0"
)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB



@app.get("/")
def home():
    return {
        "message": "TalentBridge Document Processing API is running.",
        "status": "healthy"
    }


@app.post("/extract-document")
async def extract_document(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No filename provided."
        )

    from pathlib import Path

    extension = Path(file.filename).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=415,
            detail="Unsupported file format. Upload PDF, DOCX or TXT."
        )

    file_bytes = await file.read(MAX_FILE_SIZE + 1)

    if not file_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the maximum allowed size of 10 MB."
        )

    result = extract_document_text(
        file_bytes=file_bytes,
        filename=file.filename
    )

    return result

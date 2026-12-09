
from fastapi import FastAPI, UploadFile, File, HTTPException,Depends, Header
from pydantic import BaseModel
from pathlib import Path
from dotenv import load_dotenv
import os
import secrets
import logging


from app.document_processor import extract_document_text, SUPPORTED_EXTENSIONS
from app.nlp_engine import assess_candidate
from app.gemini_engine import assess_candidate_with_gemini

load_dotenv(dotenv_path=".env")
api_key = os.getenv("TALENTBRIDGE_API_KEY")
if not api_key:
    raise RuntimeError("TalentBridge API key was not loaded.")


app = FastAPI(
    title="TalentBridge Document Processing API",
    description="Document extraction service for TalentBridge AI.",
    version="1.1.0"
)


class CandidateAssessmentRequest(BaseModel):
    cv_text: str
    job_description: str

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def verify_api_key(x_api_key: str = Header(...)):
    expected_key = os.getenv("TALENTBRIDGE_API_KEY")

    if not expected_key:
        raise HTTPException(
            status_code=500,
            detail="API authentication is not configured."
        )

    if not secrets.compare_digest(x_api_key, expected_key):
        raise HTTPException(
            status_code=401,
            detail="Invalid API key."
        )


@app.get("/")
def home():
    return {
        "message": "TalentBridge Document Processing API is running.",
        "status": "healthy"
    }

@app.post("/extract-document",dependencies=[Depends(verify_api_key)])
async def extract_document(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No filename provided."
        )

    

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


@app.post("/assess-candidate",dependencies=[Depends(verify_api_key)])
@app.post("/assess-candidate")
def assess_candidate_endpoint(request: CandidateAssessmentRequest):

    result = assess_candidate(
        cv_text=request.cv_text,
        job_description=request.job_description
    )
    return result


@app.post("/assess-candidate-llm")
def assess_candidate_llm(request: CandidateAssessmentRequest, _: None = Depends(verify_api_key)):
    try:
        result = assess_candidate_with_gemini(
            cv_text=request.cv_text,
            job_description=request.job_description
        )

        return {
            "success": True,
            "assessment": result.model_dump()
        }

    except Exception:
        import logging
        logging.exception("Gemini assessment failed")

        raise HTTPException(
            status_code=502,
            detail="Gemini assessment failed. Please try again."
        )
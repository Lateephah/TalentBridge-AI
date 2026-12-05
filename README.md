# TalentBridge AI – Document Processing & NLP Service

A Python-based document processing service for TalentBridge AI, an evidence-driven recruitment intelligence platform.

## Overview

This service handles candidate document uploads, extracts CV content and prepares the extracted text for downstream NLP and candidate matching.

## Current Features

### Document Processing
- FastAPI document processing API.
- PDF, DOCX and TXT support.
- File extension and content validation.
- Maximum upload size of 10 MB.
- PDF text extraction using PyPDF.
- DOCX paragraph and table extraction.
- TXT extraction with UTF-8 validation.
- OCR fallback for scanned PDF pages using Tesseract and PyMuPDF.
- Handles password-protected PDFs and extraction errors.

### NLP Development
- Text cleaning and normalisation.
- Preservation of technical terminology such as C++, C#, Node.js and CI/CD.
- Basic text tokenisation.

## Technology Stack

- Python 3.14.6
- FastAPI
- Uvicorn
- PyPDF
- python-docx
- PyMuPDF
- Tesseract OCR
- pytesseract
- Pillow
- scikit-learn

## Local Setup

Clone the repository:

```bash
git clone https://github.com/Lateephah/TalentBridge-AI.git
cd TalentBridge-AI
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Install the Tesseract OCR application separately on Windows and ensure it is available in PATH.

## Run the API

```powershell
python -m uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## Planned Development

- Improved OCR quality assessment.
- Advanced text preprocessing.
- Skills and competency extraction.
- Job description analysis.
- TF-IDF and cosine similarity.
- Evidence-based candidate matching.
- Structured candidate assessment reports.
- Integration with the n8n automation workflow.

## Development Status

**Work in progress.**

The document processing API is implemented and tested. NLP preprocessing is under development. Candidate matching and the wider recruitment workflow are planned stages.

TalentBridge is designed to support recruiter decisions, not replace human judgement. Matching scores will be accompanied by supporting evidence and limitations.
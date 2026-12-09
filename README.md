# TalentBridge

**An AI-assisted recruitment workflow for CV processing, evidence-based job matching, identity checks and recruiter review.**

TalentBridge connects an n8n application workflow to a local Python FastAPI service and Gemini. It extracts CV text, compares the candidate's stated evidence with a position-specific job description, flags identity discrepancies for human review, and stores the assessment for a recruiter to review.

> **Project status:** Working prototype / MVP demonstration. Some production and end-to-end verification tasks remain; see [Known limitations](#known-limitations-and-responsible-use).

## The problem

Recruitment teams often receive CVs in different formats and need to compare applicants against role-specific requirements. Manual review can be repetitive, and a basic keyword match can hide whether a requirement is actually supported by evidence.

TalentBridge aims to make this review process more organised by extracting CV content, presenting evidence against job requirements, recording identity checks and keeping the final decision with a human recruiter.

## What TalentBridge does

1. **Collects applications** through an n8n form, including applicant details, selected role and an uploaded CV.
2. **Processes CV documents** through a Python FastAPI service and extracts text for assessment.
3. **Checks duplicate applications** using the application workflow's existing duplicate-detection path.
4. **Looks up the selected role** in an n8n Data Table containing active job descriptions.
5. **Assesses CV evidence with Gemini** against the retrieved job description, returning structured fields such as relevant skills, experience, matched/partially supported/not-evidenced requirements, evidence excerpts, limitations and a human-review flag.
6. **Checks identity consistency** by comparing the applicant's submitted name with the name extracted from the CV. A mismatch or missing name is routed for human review, not automatic rejection.
7. **Stores the assessment** in `TalentBridge_Assessment_Review`, alongside the role description used for that assessment.
8. **Supports recruiter review** in a separate n8n workflow. A recruiter supplies an Application ID, selects a decision and adds notes; the workflow retrieves and updates the existing assessment row rather than inserting a second record.

## Architecture

```mermaid
flowchart TD
    A[Applicant submits form and CV] --> B[n8n application workflow]
    B --> C[Duplicate check and applicant registration]
    B --> D[Find active job description]
    B --> E[Python FastAPI document processing]
    E --> F[Extracted CV text]
    D --> G[Merge applicant, CV and role data]
    F --> G
    G --> H[Gemini structured CV assessment]
    H --> I[Merge assessment with application context]
    I --> J[Compare submitted name with CV name]
    J --> K{Identity requires review?}
    K -->|Yes| L[Save human-review status]
    K -->|No| M[Save pending recruiter review]
    L --> N[(TalentBridge Assessment Review)]
    M --> N
    N --> O[Separate recruiter review workflow]
    O --> P[Find existing assessment by application_id]
    P --> Q[Merge assessment and recruiter decision]
    Q --> R[Update existing assessment row]
```

The local FastAPI service is exposed to n8n Cloud during development through a Cloudflare Quick Tunnel. The tunnel URL is temporary and must not be treated as a permanent production endpoint.

## Technology

- Python 3.14.6 and a project virtual environment (as used during development)
- FastAPI and Uvicorn
- Pydantic request/response models
- Google Gemini API via the Google Gen AI Python SDK
- n8n Cloud: forms, workflow orchestration, HTTP Request, Merge, IF, Code and Data Table nodes
- Cloudflare Tunnel for temporary development access

## Repository layout

The project repository should contain at least the following source files (adjust this list to match the actual repository):

```text
TalentBridge-Python/
├── app/
│   ├── main.py
│   └── gemini_engine.py
├── tests/
│   └── test_gemini.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Do not add `.venv/`, `.env`, uploaded CVs, private applicant data, API keys, tunnel credentials or execution exports containing personal data to a public repository.

## Local setup

1. Clone or open the Python project.
2. Create and activate a virtual environment.
3. Install dependencies from the committed `requirements.txt`.
4. Copy `.env.example` to `.env` and fill in the required values locally.
5. Start the API:

   ```powershell
   python -m uvicorn app.main:app --reload
   ```

6. Check the health endpoint at `http://127.0.0.1:8000/`.
7. For a temporary n8n Cloud test, start a Quick Tunnel in a separate terminal:

   ```powershell
   & "C:\Program Files (x86)\cloudflared\cloudflared.exe" tunnel --url http://localhost:8000
   ```

8. Update the HTTP Request URL and the allowed hostname in the n8n Header Auth credential whenever a new Quick Tunnel hostname is generated.

**Important:** The exact Python package versions must come from the working environment. From the activated virtual environment, generate/update the dependency list with:

```powershell
python -m pip freeze > requirements.txt
```

Review the generated file before committing it. Do not copy secrets into it.

## Environment variables

Create `.env.example` with variable names only. Keep real values in the untracked `.env` file.

```dotenv
GEMINI_API_KEY=replace-with-your-own-key
TALENTBRIDGE_API_KEY=replace-with-a-long-random-secret
MODEL_NAME=replace-with-the-model-configured-in-your-project
```

Verify the exact variable names used in the source before publishing this example. Never commit real API keys.

## n8n data tables

The workflow uses these tables:

- `TalentBridge_Candidates` — initial applicant registration (as configured in the workflow).
- `TalentBridge_Assessment_Review` — assessment, identity-check and recruiter-review record.
- `TalentBridge_Job_Descriptions` — active role descriptions used during dynamic assessment.

The assessment review row is matched using the string column `application_id`, not the internal numeric Data Table `id`.

## Recruiter decisions

The recruiter review workflow accepts an existing Application ID, a recruiter decision and recruiter notes. It finds the matching row in `TalentBridge_Assessment_Review`, combines the review submission with the retrieved assessment and updates that existing row.

Example decisions configured during development:

- Advance to Next Stage
- Request More Information
- Hold for Further Review
- Do Not Advance – Human Decision

The recruiter workflow is intended for authenticated, authorised reviewers. Confirm the form's access settings before sharing it.

## Responsible use

- Gemini output is decision support, not a hiring decision.
- Identity mismatches and missing CV names are routed to human review; they are not automatic rejection reasons.
- Recruiters must independently verify the evidence and make all advancement/rejection decisions.
- Do not send real applicant CVs through an API plan until its data-use terms, billing status, consent and privacy obligations have been checked.
- Use synthetic or appropriately redacted CVs for demonstrations.
- Restrict access to applicant records and apply a defined retention/deletion policy before production use.

## Known limitations and remaining verification

- The local service is exposed through a temporary Cloudflare Quick Tunnel during development. A stable, secured deployment is needed for production.
- A previous assessment returned a placeholder-style job-description message even though the job-description text was visible in the n8n merged input. The FastAPI endpoint and Gemini prompt were inspected, but the final end-to-end resolution of that particular behaviour was not confirmed in the conversation. Re-run and verify role-specific requirements before claiming this path is fully validated.
- The full recruiter workflow was tested for updating an existing assessment record. Confirm the saved reviewer identity and timestamp fields are populated as intended.
- Confirm duplicate handling, missing/inactive job-description handling, request failures, and the full application-to-recruiter journey with synthetic data.
- Review the FastAPI routes for authentication and ensure every document-processing/assessment endpoint enforces the intended API-key protection.
- This is an MVP prototype, not a production hiring platform or an automated applicant-ranking/rejection system.

## Demo walkthrough

See [docs/DEMO_SCRIPT.md](docs/DEMO_SCRIPT.md) for a short presentation flow and [docs/SUBMISSION_CHECKLIST.md](docs/SUBMISSION_CHECKLIST.md) for final packaging tasks.

# TalentBridge AI

**An AI-assisted recruitment workflow for CV screening, evidence-based assessment and recruiter review.**

TalentBridge AI is a recruitment workflow prototype built with **n8n, Python, FastAPI and Google Gemini**. It helps organise candidate applications, extract information from CVs, assess evidence against vacancy-specific requirements, identify records that need attention and prepare assessments for recruiter review.

The goal is not to automate hiring decisions. It is to make the initial screening process more structured, traceable and easier for a recruiter to review.

**Project:** Recruitment CV Screening & Shortlisting Workflow  
**Team:** Group 113  
**Repository:** [TalentBridge AI on GitHub](https://github.com/Lateephah/TalentBridge-AI)

---

## 1. The problem

Recruitment teams can receive many applications for a single vacancy. Reviewing each CV, checking qualifications and experience, and comparing applicants against the same job requirements can become repetitive and difficult to organise.

Simple keyword matching does not always provide enough context. A skill mentioned in a CV, for example, is not necessarily evidence that the candidate has used that skill.

TalentBridge AI addresses this by combining workflow automation with document processing and AI-assisted assessment. It organises application information and presents supporting evidence for a recruiter to examine.

## 2. What the system does

The application workflow is designed to:

1. **Collect applications:** Candidates submit their details, select a vacancy and upload their CV through an n8n application form.
2. **Validate CV uploads:** The form is configured for PDF uploads only, with a restriction for protected PDFs.
3. **Create application records:** Each submission receives a unique application reference and an initial status.
4. **Detect duplicates:** The workflow checks existing applicant records and routes duplicate submissions for review.
5. **Retrieve job requirements:** The selected position is matched to an active job description stored in an n8n Data Table.
6. **Extract CV content:** A Python document-processing service extracts text from the submitted document.
7. **Assess candidate evidence:** The assessment service evaluates the extracted CV information against the selected job description and returns structured results.
8. **Check identity consistency:** The name submitted on the form is compared with the name identified in the CV. Discrepancies are flagged for human review.
9. **Store assessment results:** Candidate information, assessment output and review details are stored for recruiter access.
10. **Support recruiter decisions:** A separate workflow allows a recruiter to retrieve an assessment, record a decision and add notes.

The screening design also considers the candidate's written responses and stated availability, rather than relying on CV content alone.

## 3. Recruitment screening criteria

The demonstration vacancy is **Customer Support Associate**.

The screening criteria are based on the requirements defined for the role:

| Criterion | What the assessment considers |
|---|---|
| Education | Evidence of a completed secondary-school qualification or higher |
| Relevant experience | Customer-facing or administrative experience |
| Written communication | Clarity, relevance and organisation of the candidate's application responses |
| Availability | Whether the candidate's stated availability matches the work arrangement |

The assessment should distinguish between evidence that is supported, partially supported, missing or unclear. Missing information should not automatically be interpreted as proof that a candidate does not meet a requirement.

## 4. Workflow architecture

TalentBridge uses two connected n8n workflows supported by a Python API.

### Application and assessment workflow

```mermaid
flowchart TD
    A[Candidate submits application] --> B[Initialise application record]
    B --> C[Check for duplicate application]
    C --> D[Register or route duplicate]
    D --> E[Extract CV text]
    E --> F[Retrieve active job description]
    F --> G[Prepare candidate and job information]
    G --> H[Gemini assessment]
    H --> I[Identity consistency check]
    I --> J[Save assessment and review status]
    J --> K[Recruiter review workflow]
```

### Recruiter review workflow

The second workflow retrieves an existing assessment using its application reference. The recruiter can review the assessment, select a decision, provide notes and update the existing record.

This keeps the original assessment and the recruiter's decision connected to the same application.

## 5. Python assessment engine

The Python service separates document processing from candidate assessment.

### Document processing — `document_processor.py`

Responsible for handling uploaded documents and extracting text for subsequent processing.

### Initial rule-based NLP — `nlp_engine.py`

The first assessment approach used traditional NLP techniques, including:

- Text cleaning and normalisation.
- Tokenisation.
- Regular-expression matching and a predefined skill-alias dictionary.
- Extraction of supporting sentences and text evidence.
- Context classification, including demonstrated, contextual, negated and merely mentioned skills.
- Comparison of candidate skills against job requirements and calculation of a weighted matching score.

This approach provided a transparent starting point for identifying relevant terms and their surrounding evidence.

### Gemini assessment — `gemini_engine.py`

The project was extended with a Gemini-powered assessment approach to handle more contextual evaluation.

The service sends the CV text and job description for assessment and validates the structured response using Pydantic models.

The output can include:

- Candidate summary and extracted identity information.
- Relevant skills, experience and education.
- Requirements that are matched, partially supported or not evidenced.
- Supporting CV excerpts.
- Explanations for individual requirement assessments.
- Limitations and human-review flags.

Both assessment implementations remain in the codebase. The exported n8n application workflow uses the Gemini assessment endpoint as its primary assessment path.

The FastAPI application exposes the assessment routes through `app/main.py`.

## 6. n8n Data Tables

The workflow uses four Data Tables to organise application and review information.

| Data Table | Purpose |
|---|---|
| `TalentBridge_Candidates` | Stores registered applicant details and extracted CV text. |
| `TalentBridge_Review_Queue` | Stores duplicate applications and the reasons they require review. |
| `TalentBridge_Job_Descriptions` | Stores vacancy information used for role-specific assessment. |
| `TalentBridge_Assessment_Review` | Stores assessment results, identity checks and recruiter review decisions. |

The application reference (`application_id`) is used to connect records across the workflows. The recruiter review workflow updates the corresponding assessment record instead of creating an unrelated duplicate.

**Note:** Data Table records are separate from the exported workflow JSON. When moving the workflows between n8n environments, the tables and their records must also be recreated or migrated, and the relevant nodes must be connected to the new table IDs.

## 7. Technology stack

- **Workflow automation:** n8n
- **Local workflow environment:** Docker Desktop
- **Backend:** Python and FastAPI
- **Document processing:** Python document extraction utilities
- **Initial NLP approach:** Regular expressions, tokenisation and rule-based evidence matching
- **AI assessment:** Google Gemini API
- **Data validation:** Pydantic
- **API server:** Uvicorn
- **Data storage:** n8n Data Tables

## 8. Repository structure

```text
TalentBridge-AI/
│
├── app/
│   ├── main.py
│   ├── document_processor.py
│   ├── nlp_engine.py
│   └── gemini_engine.py
│
├── workflows/
│   ├── talentbridge_application.json.json
│   └── talentbridge_recruiter_review.json.json
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── BUSINESS_PROCESS_ANALYSIS.md
│   ├── DEMO_SCRIPT.md
│   └── SUBMISSION_CHECKLIST.md
│
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 9. Local setup

### Requirements

- Python installed.
- Docker Desktop installed and running.
- An n8n instance.
- A Gemini API key for the LLM assessment path.

### Set up the Python service

1. Clone the repository:

   ```bash
   git clone https://github.com/Lateephah/TalentBridge-AI.git
   cd TalentBridge-AI
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Create a local `.env` file using `.env.example` as a guide. Add the required API credentials and configuration values locally.

5. Start the FastAPI application:

   ```bash
   python -m uvicorn app.main:app --reload
   ```

6. Open the local API health endpoint at:

   `http://127.0.0.1:8000/`

   The exact endpoint and configuration used by the n8n HTTP Request nodes should match the running service.

### Set up n8n

Run the n8n instance using the project's Docker configuration, then:

1. Import the application workflow JSON.
2. Import the recruiter review workflow JSON.
3. Recreate the four Data Tables and their required columns.
4. Add the job-description records for the vacancies.
5. Reconnect the Data Table nodes to the newly created local tables.
6. Configure the required credentials and API endpoint.
7. Test the application and recruiter review workflows with synthetic candidate records.

The exported workflows do not contain the actual Data Table records or secret credentials.

## 10. Human oversight and responsible use

TalentBridge is an assessment-support tool, not an automated hiring decision system.

- AI-generated assessments are recommendations for recruiter review.
- The system should provide supporting evidence rather than unsupported claims.
- Identity discrepancies and missing information should be flagged for review, not treated as automatic rejection reasons.
- Recruiters remain responsible for deciding whether an applicant advances.
- Screening should focus on job-related criteria and must not use irrelevant personal or protected characteristics.
- Candidate information should be handled securely, with appropriate access controls and retention practices.
- Synthetic or appropriately redacted CVs should be used for demonstrations.

## Additional technical implementation: Cloudflare Tunnel and localhost integration

An important part of the TalentBridge AI implementation was connecting the locally hosted Python FastAPI service to the n8n workflow environment.

### Why Cloudflare Tunnel was needed

The Python FastAPI service runs locally on the development computer, typically at:

`http://localhost:8000`

A localhost address is not directly accessible to an external service. To allow n8n to send HTTP requests to the local Python API, the project used **Cloudflare Quick Tunnel (cloudflared)**.

Cloudflare Tunnel creates a temporary public HTTPS URL that forwards incoming requests to the locally running FastAPI service.

The integration follows this pattern:

```text
Local computer
    |
    | FastAPI / Uvicorn
    |
    v
http://localhost:8000
    |
    v
Cloudflare Quick Tunnel
    |
    | Temporary public HTTPS URL
    |
    v
n8n HTTP Request nodes
    |
    v
Python document-processing and assessment endpoints
```

### How the integration was configured

1. The Python FastAPI application was started locally using Uvicorn.
2. Cloudflare Tunnel was started using `cloudflared`, forwarding traffic to the local API.
3. Cloudflare generated a temporary HTTPS URL.
4. The generated URL was used as the base address in the relevant n8n HTTP Request nodes.
5. The n8n Header Auth credential was configured with the required API authentication details and the appropriate allowed hostname.
6. When a new Quick Tunnel URL was generated, the relevant HTTP Request URL and credential hostname configuration had to be updated.
7. The connection was then used by n8n to communicate with the locally hosted Python service.

### Important technical distinction

Cloudflare Tunnel provides external reachability to the local API; it does not replace the FastAPI application, perform CV processing or assess candidates.

The responsibilities are separate:

- **Docker Desktop:** Runs the local n8n environment.
- **Uvicorn/FastAPI:** Runs the Python API locally.
- **Cloudflare Tunnel:** Exposes the local API through a temporary HTTPS URL.
- **n8n HTTP Request nodes:** Send application and CV assessment data to the API.
- **API authentication:** Protects the communication using the configured credential.

The project later moved from n8n Cloud to a local Docker-based n8n environment. Explain the Cloudflare Tunnel configuration in the context of the actual environment used during development. Do not imply that Cloudflare Tunnel is inherently required for every local n8n deployment. It was used to make the local Python API reachable through the integration URL.

### Suggested presentation slide

**Slide title: Connecting Local Services to n8n**

Show a visual architecture diagram with:

`Local FastAPI (localhost:8000) → Cloudflare Quick Tunnel → HTTPS endpoint → n8n HTTP Request → Assessment response`

Add a small technical note:

"Because Quick Tunnel URLs are temporary, the HTTP Request endpoint and the relevant n8n credential hostname configuration must be updated when the URL changes."

Explain this as an integration challenge and its solution, not merely as a list of technologies.

## 10. Project documentation

Additional project materials:

- [Business Process Analysis](docs/BUSINESS_PROCESS_ANALYSIS.md)
- [System Architecture](docs/ARCHITECTURE.md)
- [Demo Script](docs/DEMO_SCRIPT.md)
- [Submission Checklist](docs/SUBMISSION_CHECKLIST.md)

## 12. Current project status

TalentBridge AI is being developed as a working recruitment automation prototype.

The project includes the application and recruiter review workflow exports, a Python document-processing and assessment service, rule-based NLP and Gemini assessment implementations, and structured data storage.

Before presenting the system as fully verified, the complete application-to-recruiter journey should be tested in the local Docker-based n8n environment. This includes duplicate handling, PDF validation, job-description lookup, assessment output, identity checks, exception routing and recruiter record updates.

---

**TalentBridge AI — making recruitment screening more organised, evidence-based and reviewable.**

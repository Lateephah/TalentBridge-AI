# TalentBridge — Architecture

```mermaid
flowchart TD
    A[Applicant form] --> B[n8n application workflow]
    B --> C[Duplicate check / candidate registration]
    B --> D[Active job-description lookup]
    B --> E[FastAPI document processing]
    E --> F[Extracted CV text]
    D --> G[Merge CV, applicant and role data]
    F --> G
    G --> H[Gemini structured assessment]
    H --> I[Merge assessment and application context]
    I --> J[Identity consistency check]
    J --> K{Needs identity review?}
    K -->|Yes| L[Human-review status]
    K -->|No| M[Pending recruiter review]
    L --> N[(Assessment Review Data Table)]
    M --> N
    N --> O[Recruiter review workflow]
    O --> P[Find record by application_id]
    P --> Q[Merge review submission and assessment]
    Q --> R[Update existing review row]
```

## Main application workflow nodes discussed

- Node 10 — Merge Application Data and CV Text
- Node 8 — Register New Applicant
- Node 16 — Find Active Job Description
- Node 17 — Merge Applicant Data and Job Description
- Node 11 — Gemini Candidate Assessment
- Node 12 — Merge Candidate Details and Assessment
- Node 13 — Verify Applicant Identity
- Node 14 — Check Identity Review Required
- Node 15 — Save Assessment to Review Queue

## Recruiter review workflow nodes discussed

- Node 01 — Recruiter Review Form
- Node 02 — Find Assessment Record (match on string `application_id`)
- Node 03 — Merge Review Submission and Assessment
- Node 04 — Update Assessment Review Record

## Data tables

- `TalentBridge_Candidates`
- `TalentBridge_Job_Descriptions`
- `TalentBridge_Assessment_Review`

The numeric Data Table `id` is an internal row identifier. Application lookups use the string `application_id` column.

# TalentBridge — Demo Script (4–6 minutes)

## 1. Opening (30 seconds)

“TalentBridge is an AI-assisted recruitment workflow. It helps organise CV processing and role-specific evidence review while keeping identity exceptions and hiring decisions under human control.”

## 2. Applicant submission (45 seconds)

Show the n8n application form. Explain that an applicant supplies their name, email, selected role and CV. Submit only a synthetic or appropriately redacted test CV during the demo.

## 3. Document processing and role lookup (60 seconds)

Show the extracted CV text and the `TalentBridge_Job_Descriptions` lookup. Point out that the selected position determines which active job description is retrieved. Show the merge output containing applicant data, extracted CV text and the selected role description.

## 4. Gemini assessment (60–90 seconds)

Show the structured assessment response. Explain the distinction between supported, partially supported and not-evidenced requirements. Highlight the evidence excerpts and limitations. State clearly that Gemini provides decision support and does not decide who is hired.

Only claim dynamic role-specific assessment works if the current test output visibly contains non-empty, role-relevant requirements and evidence.

## 5. Identity consistency and human review (45 seconds)

Show the identity comparison. Demonstrate or describe the three outcomes:

- Match — proceeds to pending recruiter review.
- Mismatch — sent to human review.
- Unable to verify — sent to human review.

Explain that a mismatch or missing name is not an automatic rejection.

## 6. Recruiter review (60 seconds)

Show the separate recruiter review form. Enter an existing synthetic Application ID, select a decision and add notes. Show that the workflow retrieves the existing assessment row and updates it, rather than inserting a duplicate.

## 7. Close (30 seconds)

“TalentBridge brings application intake, document processing, structured AI-assisted evidence review, identity exception handling and recruiter decision tracking into one workflow. The current deliverable is an MVP prototype; production deployment, privacy controls and operational hardening remain next steps.”

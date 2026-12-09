# TalentBridge — One-hour Submission Checklist

## A. Python project

- [ ] Save all source changes.
- [ ] Confirm `python -m py_compile app/main.py app/gemini_engine.py` completes without errors.
- [ ] Confirm the FastAPI app starts with `python -m uvicorn app.main:app --reload`.
- [ ] Confirm `GET /` returns the healthy response.
- [ ] Confirm `requirements.txt` exists and reflects the activated virtual environment (`python -m pip freeze > requirements.txt`, then review it).
- [ ] Add `.env.example` with variable names only.
- [ ] Confirm `.env`, `.venv/`, uploaded CVs and private test data are excluded by `.gitignore`.
- [ ] Check all routes in `app/main.py` and ensure authentication is applied to every endpoint that processes applicant documents or assessment requests.

## B. n8n workflows

- [ ] Save the main TalentBridge application workflow.
- [ ] Save the separate TalentBridge recruiter review workflow.
- [ ] Export both workflows as JSON from n8n.
- [ ] Inspect exports before sharing; remove sensitive test data, personal data and unnecessary internal details. Confirm no secrets are present.
- [ ] Confirm the recruiter form has appropriate authentication/permissions; do not publish an unrestricted public decision form.

## C. Data tables and test records

- [ ] Confirm `TalentBridge_Job_Descriptions` contains the demo role records and active flags.
- [ ] Confirm `TalentBridge_Assessment_Review` contains the assessment and role description used.
- [ ] Verify an identity match, mismatch and missing-name case.
- [ ] Verify recruiter review updates the existing row by `application_id` (not numeric internal `id`).
- [ ] Remove or clearly label synthetic test rows; do not expose real candidate information in screenshots.

## D. Evidence/screenshots to capture

- [ ] Application form.
- [ ] Main n8n workflow overview.
- [ ] Node 16/17 output showing the selected position and job description combined with CV text.
- [ ] Gemini structured assessment with evidence.
- [ ] Identity mismatch or unable-to-verify human-review route.
- [ ] Assessment review Data Table row (synthetic data only).
- [ ] Recruiter form and successful update of an existing row.
- [ ] FastAPI health endpoint.

## E. Package and submit

- [ ] Add README.md to the Python repository.
- [ ] Include architecture diagram and demo script.
- [ ] Include workflow exports only after reviewing them for sensitive content.
- [ ] Include a short known-limitations section.
- [ ] Use synthetic/appropriately redacted CVs for the demonstration.
- [ ] Do not present a temporary Cloudflare Quick Tunnel as production hosting.

## Important accuracy check

A previous Gemini response said the job-description input was a placeholder and returned empty requirement arrays, even though the n8n merged input displayed the actual role description. Do not claim this issue is resolved unless you have a later test showing the correct role requirements and evidence. Describe it as a known limitation if it has not been re-tested successfully.


import os
from google import genai
from httpcore2 import request
from pydantic import BaseModel, Field
from typing import Literal




MODEL_NAME = "gemini-3.5-flash"


class RequirementEvidence(BaseModel):
    requirement: str
    status: Literal[
        "supported",
        "partially_supported",
        "not_evidenced"
    ]
    cv_excerpts: list[str]
    explanation: str


class CandidateAssessment(BaseModel):
    candidate_summary: str
    candidate_name_from_cv: str | None = Field(...)
    relevant_skills: list[str]
    relevant_experience: list[str]
    education: list[str]
    matched_requirements: list[str]
    partially_supported_requirements: list[str]
    not_evidenced_requirements: list[str]
    evidence_notes: list[str]
    requirement_evidence: list[RequirementEvidence]
    limitations: str
    human_review_required: bool


def assess_candidate_with_gemini(cv_text: str,job_description: str) ->  CandidateAssessment:
    if not cv_text.strip() or not job_description.strip():
        raise ValueError("CV text and job description are required.")

    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    prompt = f"""
    You are a recruitment analysis assistant.
    Analyse the candidate's CV against the supplied job description.

    CV:
    {cv_text}

    JOB DESCRIPTION:
    {job_description}

    Instructions:
    1. Identify skills, education and relevant experience.
    2. Compare the CV evidence against the job requirements.
    3. Separate fully supported, partially supported and unsupported requirements.
    4. Do not invent qualifications or experience.
    5. Distinguish what the CV states from what it does not establish.
    6. Do not use age, gender, ethnicity, religion, disability, marital status, photographs or other protected characteristics.
    7. Do not make a hiring or rejection decision.
    8. Set human_review_required to true.
    9. Keep findings concise and evidence-based.
    10. For every job requirement, provide a requirement_evidence entry.
    11. Include exact, verbatim CV excerpts that support each requirement.
    12. Never invent or rewrite CV excerpts. If no supporting excerpt exists, return an empty cv_excerpts list.
    13. Assign each requirement one status: supported, partially_supported, or not_evidenced.
    14. Explain briefly why the evidence supports or does not support each requirement.
    15. Extract the candidate's full name exactly as written in the CV.
    16. Return it in candidate_name_from_cv.
    17. Do not infer the name from the uploaded filename, email address, or information outside the CV text.
    18. If the name is missing or unclear, return null.
    19. Preserve the spelling and order of the name as it appears.
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": CandidateAssessment
        }
    )

    return CandidateAssessment.model_validate_json(response.text)

import re
import string

def clean_text(text: str) -> str:
    
    #Clean and normalise extracted document text.
    if not isinstance(text, str):
        return ""

    # Convert text to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", " ", text)

    # Preserve punctuation that is meaningful in technical terminology
    punctuation_to_remove = string.punctuation

    for character in "+#./-":
        punctuation_to_remove = punctuation_to_remove.replace(
            character, ""
        )

    text = text.translate(
        str.maketrans(
            punctuation_to_remove,
            " " * len(punctuation_to_remove)
        )
    )

    # Remove extra whitespace and line breaks
    text = re.sub(r"\s+", " ", text).strip()

    return text


def tokenize_text(text: str) -> list[str]:
    
    #Split cleaned text into individual tokens.
    

    if not isinstance(text, str):
        return []
    return text.split()


def tokenize_text(text: str) -> list[str]:
    
    #Split cleaned text into individual tokens
    if not isinstance(text, str):
        return []
    return text.split()


SKILL_ALIASES = {
    "python": ["python"],
    "sql": ["sql", "structured query language"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning", "dl"],
    "natural language processing": [
        "natural language processing",
        "nlp"
    ],
    "power bi": ["power bi", "microsoft power bi"],
    "microsoft excel": ["microsoft excel", "ms excel", "excel"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"],
    "computer vision": ["computer vision"],
    "data analysis": ["data analysis"],
    "data analytics": ["data analytics"],
    "data visualization": ["data visualization"],
    "statistical analysis": ["statistical analysis"],
    "postgresql": ["postgresql", "postgres"],
    "git": ["git"],
    "docker": ["docker"],
    "fastapi": ["fastapi"],
    "node.js": ["node.js", "nodejs"],
    "c++": ["c++"],
    "c#": ["c#"]
}

def extract_skills(text: str) -> list[str]:
    """
    Identify recognised skills using canonical names and aliases.
    """

    if not isinstance(text, str) or not text.strip():
        return []

    cleaned_text = clean_text(text)

    found_skills = []

    for canonical_skill, aliases in SKILL_ALIASES.items():

        for alias in aliases:

            pattern = (
                r"(?<!\w)"
                + re.escape(alias.lower())
                + r"(?!\w)"
            )

            if re.search(pattern, cleaned_text):
                found_skills.append(canonical_skill)
                break

    return found_skills



def extract_skill_evidence(text: str) -> dict[str, list[str]]:
    """
    Find the original sentences or lines supporting each recognised skill.
    Supports both canonical skill names and their aliases.
    """
    if not isinstance(text, str) or not text.strip():
        return {}

    evidence = {}
    segments = re.split(r"[\n\r.!?;]+", text)

    for skill in extract_skills(text):
        aliases = SKILL_ALIASES[skill]
        matching_segments = []

        for segment in segments:
            if any(
                re.search(
                    r"(?<!\w)" + re.escape(alias) + r"(?!\w)",
                    segment,
                    re.IGNORECASE
                )
                for alias in aliases
            ):
                cleaned_segment = segment.strip()

                if cleaned_segment:
                    matching_segments.append(cleaned_segment)

        evidence[skill] = matching_segments

    return evidence





def classify_skill_evidence(evidence: dict) -> dict:
    """
    Classify CV skill evidence by context.
    Detects practical activity while accounting for common negation.
    """

    results = {}

    demonstration_patterns = [
        r"\bdeveloped\b",
        r"\bbuilt\b",
        r"\bimplemented\b",
        r"\bdeployed\b",
        r"\bdesigned\b",
        r"\banalysed\b",
        r"\banalyzed\b",
        r"\bcreated\b",
        r"\btrained\b",
        r"\bmanaged\b",
        r"\bautomated\b",
        r"\bengineered\b",
        r"\bworked on\b",
        r"\bworked with\b",
        r"\bused\b",
        r"\bapplied\b",
        r"\bconducted\b",
        r"\bperformed\b",
        r"\bdeveloping\b",
        r"\bbuilding\b",
        r"\bexperience using\b",
        r"\bexperience with\b"
    ]

    negation_patterns = [
        r"\bnot\b",
        r"\bnever\b",
        r"\bno experience\b",
        r"\bwithout\b",
        r"\black of\b",
        r"\bno knowledge\b"
    ]

    for skill, segments in evidence.items():
        demonstrated = []
        contextual = []
        negated = []
        mentions = []

        for segment in segments:
            segment_lower = segment.lower()

            is_negated = any(
                re.search(pattern, segment_lower)
                for pattern in negation_patterns
            )

            is_demonstrated = any(
                re.search(pattern, segment_lower)
                for pattern in demonstration_patterns
            )

            if is_negated:
                negated.append(segment)

            elif is_demonstrated:
                demonstrated.append(segment)

            elif len(segment.split()) > 2:
                contextual.append(segment)

            else:
                mentions.append(segment)

        results[skill] = {
            "demonstrated_evidence": demonstrated,
            "contextual_evidence": contextual,
            "negated_evidence": negated,
            "skill_mentions": mentions
        }

    return results



def analyse_job_description(job_description: str) -> dict:
    
    #Extract required skills from a job description
    if not isinstance(job_description, str) or not job_description.strip():
        return {
            "success": False,
            "error": "Job description cannot be empty.",
            "required_skills": [],
            "skill_evidence": {}
        }

    required_skills = extract_skills(job_description)
    skill_evidence = extract_skill_evidence(job_description)

    return {
        "success": True,
        "required_skills": required_skills,
        "skill_evidence": skill_evidence
    }


def classify_job_skills(job_description: str) -> dict:
    """
    Classify extracted skills as required, preferred or other.
    Accounts for common negation and preference phrases.
    """

    if not isinstance(job_description, str) or not job_description.strip():
        return {
            "required_skills": [],
            "preferred_skills": [],
            "other_skills": []
        }

    evidence = extract_skill_evidence(job_description)

    required_skills = []
    preferred_skills = []
    other_skills = []

    preferred_patterns = [
        r"\bpreferred\b",
        r"\bdesirable\b",
        r"\bnice to have\b",
        r"\bbonus\b",
        r"\badvantage\b",
        r"\bwould be beneficial\b"
    ]

    required_patterns = [
        r"\brequired\b",
        r"\bessential\b",
        r"\bmust have\b",
        r"\bmandatory\b",
        r"\bneed\b",
        r"\bskilled in\b",
        r"\bproficient in\b"
    ]

    negation_patterns = [
        r"\bnot required\b",
        r"\bnot essential\b",
        r"\bnot mandatory\b",
        r"\bnot necessary\b",
        r"\bno experience required\b"
    ]

    for skill, segments in evidence.items():

        skill_context = " ".join(segments).lower()

        is_negated = any(
            re.search(pattern, skill_context)
            for pattern in negation_patterns
        )

        is_preferred = any(
            re.search(pattern, skill_context)
            for pattern in preferred_patterns
        )

        is_required = any(
            re.search(pattern, skill_context)
            for pattern in required_patterns
        )

        if is_negated:
            other_skills.append(skill)

        elif is_preferred:
            preferred_skills.append(skill)

        elif is_required:
            required_skills.append(skill)

        else:
            other_skills.append(skill)

    return {
        "required_skills": required_skills,
        "preferred_skills": preferred_skills,
        "other_skills": other_skills
    }


def build_job_profile(job_description: str) -> dict:
    
    #Build a structured profile of a job's skill requirements
    if not isinstance(job_description, str) or not job_description.strip():
        return {
            "success": False,
            "error": "Job description cannot be empty."
        }

    classification = classify_job_skills(job_description)

    return {
        "success": True,
        "required_skills": classification["required_skills"],
        "preferred_skills": classification["preferred_skills"],
        "other_skills": classification["other_skills"],
        "total_skills_identified": sum(
            len(skills) for skills in classification.values()
        ),
        "total_preferred_skills": len(classification["preferred_skills"])
    }


def build_candidate_profile(cv_text: str) -> dict:
    
    #Build a structured candidate profile from CV text.
    if not isinstance(cv_text, str) or not cv_text.strip():
        return {
            "success": False,
            "error": "CV text cannot be empty."
        }

    skills = extract_skills(cv_text)
    evidence = extract_skill_evidence(cv_text)
    classified_evidence = classify_skill_evidence(evidence)

    return {
        "success": True,
        "skills": skills,
        "skill_evidence": evidence,
        "classified_evidence": classified_evidence,
        "total_skills_identified": len(skills)
    }

def compare_candidate_to_job(
    candidate_profile: dict,
    job_profile: dict
) -> dict:

    #Compare candidate skills against job requirements
    if not candidate_profile.get("success") or not job_profile.get("success"):
        return {
            "success": False,
            "error": "Invalid candidate or job profile."
        }

    candidate_skills = set(candidate_profile["skills"])
    required_skills = set(job_profile["required_skills"])
    preferred_skills = set(job_profile["preferred_skills"])

    matched_required = sorted(candidate_skills & required_skills)
    missing_required = sorted(required_skills - candidate_skills)
    matched_preferred = sorted(candidate_skills & preferred_skills)

    additional_skills = sorted(
        candidate_skills - required_skills - preferred_skills
    )

    return {
        "success": True,
        "matched_required_skills": matched_required,
        "missing_required_skills": missing_required,
        "matched_preferred_skills": matched_preferred,
        "additional_candidate_skills": additional_skills,
        "total_preferred_requirements": len(preferred_skills)
    }


def calculate_match_score(comparison: dict) -> dict:
    """
    Calculate required skill coverage and a weighted match score.
    """

    if not comparison.get("success"):
        return {
            "success": False,
            "error": "Invalid comparison data."
        }

    matched_required = len(comparison["matched_required_skills"])
    missing_required = len(comparison["missing_required_skills"])
    matched_preferred = len(comparison["matched_preferred_skills"])

    total_required = matched_required + missing_required

    total_preferred = comparison["total_preferred_requirements"]

    if total_required == 0:
        return {
            "success": False,
            "error": "No required skills identified. A score cannot be calculated reliably."
        }

    required_coverage = (
        matched_required / total_required
    ) * 100

    # Required skills carry 80% weight.
    # Preferred skills carry 20% weight.
    if total_preferred > 0:
        weighted_score = (
            (matched_required / total_required) * 80
            + (matched_preferred / total_preferred) * 20
        )
    else:
        weighted_score = required_coverage

    return {
        "success": True,
        "required_skill_coverage": round(required_coverage, 2),
        "weighted_match_score": round(weighted_score, 2)
    }


def generate_match_explanation(comparison: dict) -> dict:
   
    #Generate a human-readable explanation of candidate-job matches.
    if not comparison.get("success"):
        return {
            "success": False,
            "error": "Invalid comparison data."
        }

    matched = comparison["matched_required_skills"]
    missing = comparison["missing_required_skills"]
    preferred = comparison["matched_preferred_skills"]

    explanation = {
        "matched_requirements": (
            f"Evidence of {', '.join(matched)} was found in the CV."
            if matched
            else "No required skills were identified in the CV."
        ),
        "missing_requirements": (
            f"No recognised CV evidence was found for: {', '.join(missing)}."
            if missing
            else "Evidence was found for all identified required skills."
        ),
        "preferred_matches": (
            f"The CV also mentions preferred skills: {', '.join(preferred)}."
            if preferred
            else "No preferred skills were identified in the CV."
        )
    }

    return {
        "success": True,
        "explanation": explanation
    }


def attach_match_evidence(
    candidate_profile: dict,
    comparison: dict
) -> dict:
    
    #Attach CV evidence to matched and missing requirements.

    if not candidate_profile.get("success") or not comparison.get("success"):
        return {
            "success": False,
            "error": "Invalid candidate profile or comparison."
        }

    evidence = candidate_profile["skill_evidence"]

    matched_evidence = {
        skill: evidence.get(skill, [])
        for skill in comparison["matched_required_skills"]
    }

    preferred_evidence = {
        skill: evidence.get(skill, [])
        for skill in comparison["matched_preferred_skills"]
    }

    return {
        "success": True,
        "matched_required_evidence": matched_evidence,
        "matched_preferred_evidence": preferred_evidence,
        "classified_evidence": {
            skill: candidate_profile["classified_evidence"].get(skill, {})
            for skill in (
                comparison["matched_required_skills"]
                + comparison["matched_preferred_skills"]
            )
        },
        "missing_required_skills": comparison["missing_required_skills"]
    }


def assess_candidate(cv_text: str, job_description: str) -> dict:
   
    #Run the complete candidate assessment pipeline.
   

    candidate = build_candidate_profile(cv_text)
    job = build_job_profile(job_description)

    if not candidate["success"]:
        return candidate

    if not job["success"]:
        return job

    comparison = compare_candidate_to_job(candidate, job)

    if not comparison["success"]:
        return comparison

    score = calculate_match_score(comparison)
    explanation = generate_match_explanation(comparison)
    evidence = attach_match_evidence(candidate, comparison)

    return {
        "success": True,
        "candidate_profile": candidate,
        "job_profile": job,
        "comparison": comparison,
        "score": score,
        "explanation": explanation,
        "evidence": evidence
    }
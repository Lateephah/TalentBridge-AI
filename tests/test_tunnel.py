
from pathlib import Path
from dotenv import load_dotenv
import os
import json
import urllib.request
import urllib.error

# Locate the project's .env file explicitly
project_root = Path(__file__).resolve().parents[1]
load_dotenv(project_root / ".env")

api_key = os.getenv("TALENTBRIDGE_API_KEY")

if not api_key:
    raise RuntimeError("TalentBridge API key was not loaded.")

url = (
    "https://throw-writer-day-patients.trycloudflare.com"
    "/assess-candidate-llm"
)

payload = {
    "cv_text": (
        "Bright Morgan. BSc Computer Science. "
        "Skills: Python, SQL, Power BI. "
        "Built a customer churn prediction model using Python."
    ),
    "job_description": (
        "Junior Data Analyst. Requirements: Python, SQL, "
        "Power BI, data visualisation, and two years "
        "of professional experience."
    )
}

request = urllib.request.Request(
    url,
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "x-api-key": api_key
    },
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=120) as response:
        print("HTTP Status:", response.status)
        print(response.read().decode("utf-8"))

except urllib.error.HTTPError as error:
    print("HTTP Status:", error.code)
    print(error.read().decode("utf-8"))

except Exception as error:
    print(type(error).__name__, str(error))


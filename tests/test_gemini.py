
from dotenv import load_dotenv
from app.gemini_engine import assess_candidate_with_gemini

load_dotenv()

sample_cv = """
Bright Morgan
Education: BSc Computer Science

Skills: Python, SQL, Power BI, Machine Learning.

Experience:
- Built a customer churn prediction model using Python.
- Created Power BI dashboards for sales reporting.
- Used SQL to analyse customer transaction data.
"""

sample_job = """
Junior Data Analyst

Requirements:
- Python
- SQL
- Power BI
- Data visualisation
- 2 years of professional data analysis experience
"""

result = assess_candidate_with_gemini(
    cv_text=sample_cv,
    job_description=sample_job
)

print(result.model_dump_json(indent=2))

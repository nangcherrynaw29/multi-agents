#job_analysis.py
from typing import Any, Dict
from agents.base_agent import BaseAgent


class JobAnalysisAgent(BaseAgent):
    """Analyzes job postings"""

    def __init__(self):
        super().__init__(name="JobAnalysisAgent", role="Job Analyzer")

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        job_posting = inputs['job_posting']

        prompt = f"""Analyze this job posting and return ONLY a JSON object:

{job_posting}

Return this exact JSON structure:
{{
    "job_title": "title here",
    "company": "company name",
    "seniority_level": "entry/mid/senior",
    "required_technical_skills": ["skill1", "skill2"],
    "required_soft_skills": ["skill1", "skill2"],
    "key_responsibilities": ["resp1", "resp2"]
}}"""

        result = self.call_gemini(prompt)
        return {'job_analysis': result}
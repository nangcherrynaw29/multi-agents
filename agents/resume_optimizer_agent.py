from typing import Any, Dict
from agents.base_agent import BaseAgent


class ResumeOptimizerAgent(BaseAgent):
    """Optimizes resumes"""

    def __init__(self):
        super().__init__(name="ResumeOptimizerAgent", role="Resume Optimizer")

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        resume = inputs['resume']
        job_analysis = inputs['job_analysis']

        prompt = f"""Optimize this resume for the job. Return ONLY a JSON object:

Job Analysis:
{job_analysis}

Resume:
{resume}

Return this exact JSON structure:
{{
    "summary": "optimized summary here",
    "skills_to_emphasize": ["skill1", "skill2"],
    "suggested_additions": ["suggestion1", "suggestion2"]
}}"""

        result = self.call_gemini(prompt)
        return {'optimized_resume': result}
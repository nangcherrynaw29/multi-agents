#resume_optimizer
from typing import Any, Dict
from agents.base_agent import BaseAgent


class ResumeOptimizerAgent(BaseAgent):
    """Optimizes resumes"""

    def __init__(self):
        super().__init__(name="ResumeOptimizerAgent", role="Resume Optimizer")

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        resume = inputs['resume']
        job_analysis = inputs['job_analysis']

        prompt = f"""Optimize this resume for the job. Return ONLY a JSON object with NO markdown formatting.

                Job Analysis:
                {job_analysis}
                
                Resume:
                {resume}
                
                Generate a comprehensive optimization including:
                1. An optimized summary tailored to this role
                2. Skills to emphasize in the application
                3. Suggested additions/improvements
                4. A complete example of how the optimized resume could look
                
                Return this exact JSON structure (NO MARKDOWN, plain text only):
                {{
                    "summary": "2-3 sentence optimized professional summary tailored to this role",
                    "skills_to_emphasize": ["skill1", "skill2", "skill3"],
                    "suggested_additions": ["specific suggestion 1", "specific suggestion 2", "specific suggestion 3"],
                    "example_resume": "Complete example of optimized resume with all sections: Summary, Experience (with bullet points showing impact), Education, Skills. Make it specific to the candidate and role."
                }}
                
                IMPORTANT: The example_resume should be a complete, ready-to-use resume that incorporates all optimizations. Include specific details from the original resume but reframe them for this role."""

        result = self.call_gemini(prompt)
        return {'optimized_resume': result}
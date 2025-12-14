#cover_letter
from typing import Any, Dict
from agents.base_agent import BaseAgent


class CoverLetterAgent(BaseAgent):
    """Generates personalized cover letters"""

    def __init__(self):
        super().__init__(name="CoverLetterAgent", role="Cover Letter Writer")

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        resume = inputs['resume']
        job_analysis = inputs['job_analysis']
        job_posting = inputs['job_posting']

        prompt = f"""Write a compelling, personalized cover letter for this job application.

                    Job Details:
                    {job_analysis}

                    Original Job Posting:
                    {job_posting}

                    Candidate's Resume:
                    {resume}

                    Write a professional cover letter (250-400 words) that:
                        1. Opens with enthusiasm for the specific role and company
                        2. Highlights 2-3 most relevant experiences that match job requirements
                        3. Shows understanding of company's needs and how candidate can contribute
                        4. Demonstrates personality while maintaining professionalism
                        5. Closes with a clear call to action

                    Return ONLY a JSON object with this exact structure:
                    {{
                        "cover_letter": "full cover letter text here",
                        "key_points_highlighted": ["point1", "point2", "point3"],
                        "tone": "professional/enthusiastic/technical",
                        "word_count": 300
                    }}"""

        result = self.call_gemini(prompt)
        return {'cover_letter': result}
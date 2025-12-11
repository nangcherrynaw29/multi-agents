from typing import Any, Dict
from agents.base_agent import BaseAgent


class InterviewPrepAgent(BaseAgent):
    """Generates interview questions and talking points"""

    def __init__(self):
        super().__init__(name="InterviewPrepAgent", role="Interview Prep Specialist")

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        resume = inputs['resume']
        job_analysis = inputs['job_analysis']
        optimized_resume = inputs['optimized_resume']

        prompt = f"""Generate comprehensive interview preparation materials for this job application.

                    Job Analysis:
                    {job_analysis}

                    Candidate's Resume:
                    {resume}

                    Optimized Resume Suggestions:
                    {optimized_resume}

                    Create interview prep materials including:
                        1. 10 likely interview questions (mix of technical, behavioral, and role-specific)
                        2. Suggested talking points/answers for each question based on candidate's experience
                        3. Questions the candidate should ask the interviewer
                        4. Key strengths to emphasize during the interview

                    Return ONLY a JSON object with this exact structure:
                    {{
                        "technical_questions": [
                            {{
                                "question": "question text",
                                "suggested_answer": "detailed answer based on resume",
                                "key_points": ["point1", "point2"]
                            }}
                        ],
                        "behavioral_questions": [
                            {{
                                "question": "question text",
                                "suggested_answer": "detailed answer with STAR method",
                                "key_points": ["point1", "point2"]
                            }}
                        ],
                        "role_specific_questions": [
                            {{
                                "question": "question text",
                                "suggested_answer": "detailed answer",
                                "key_points": ["point1", "point2"]
                            }}
                        ],
                        "questions_to_ask": [
                            "question for interviewer 1",
                            "question for interviewer 2",
                            "question for interviewer 3"
                        ],
                        "strengths_to_emphasize": [
                            "strength 1 with evidence",
                            "strength 2 with evidence",
                            "strength 3 with evidence"
                        ]
                    }}

                    Generate at least 3-4 questions for each category."""

        result = self.call_gemini(prompt)
        return {'interview_prep': result}
#interview_prep_agent.py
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

                    CRITICAL: Return ONLY plain text in JSON. NO markdown formatting (no **, no _, no #, no bullets with *).
                    All text should be plain, readable text without any markdown syntax.
                    
                    Return ONLY a JSON object with this exact structure:
                    {{
                        "technical_questions": [
                            {{
                                "question": "plain text question",
                                "suggested_answer": "plain text detailed answer based on resume",
                                "key_points": ["plain text point1", "plain text point2"]
                            }}
                        ],
                        "behavioral_questions": [
                            {{
                                "question": "plain text question",
                                "suggested_answer": "plain text detailed answer with STAR method",
                                "key_points": ["plain text point1", "plain text point2"]
                            }}
                        ],
                        "role_specific_questions": [
                            {{
                                "question": "plain text question",
                                "suggested_answer": "plain text detailed answer",
                                "key_points": ["plain text point1", "plain text point2"]
                            }}
                        ],
                        "questions_to_ask": [
                            "plain text question for interviewer 1",
                            "plain text question for interviewer 2",
                            "plain text question for interviewer 3"
                        ],
                        "strengths_to_emphasize": [
                            "plain text strength 1 with evidence from resume",
                            "plain text strength 2 with evidence from resume",
                            "plain text strength 3 with evidence from resume"
                        ]
                    }}
                    
                    Generate at least 3-4 questions for each category. Remember: NO MARKDOWN FORMATTING anywhere."""

        result = self.call_gemini(prompt)
        return {'interview_prep': result}
from agents.job_analysis_agent import JobAnalysisAgent
from agents.resume_optimizer_agent import ResumeOptimizerAgent
from agents.cover_letter_agent import CoverLetterAgent
from agents.interview_prep_agent import InterviewPrepAgent


class JobApplicationOrchestrator:
    """Coordinates the agents"""

    def __init__(self):
        self.job_analyzer = JobAnalysisAgent()
        self.resume_optimizer = ResumeOptimizerAgent()
        self.cover_letter_writer = CoverLetterAgent()
        self.interview_prep = InterviewPrepAgent()

    def calculate_match_score(self, job_analysis: dict, resume: str) -> dict:
        """Calculate how well the resume matches job requirements"""
        required_skills = (
                job_analysis.get('required_technical_skills', []) +
                job_analysis.get('required_soft_skills', [])
        )

        # Convert resume to lowercase for case-insensitive matching
        resume_lower = resume.lower()

        # Count matching skills
        matched_skills = []
        missing_skills = []

        for skill in required_skills:
            # Simple keyword matching (can be enhanced)
            if skill.lower() in resume_lower:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

        # Calculate percentage
        total_skills = len(required_skills)
        match_percentage = (len(matched_skills) / total_skills * 100) if total_skills > 0 else 0

        return {
            'match_percentage': round(match_percentage, 1),
            'matched_skills': matched_skills,
            'missing_skills': missing_skills,
            'total_required_skills': total_skills,
            'matched_count': len(matched_skills)
        }

    def optimize_application(self, job_posting: str, resume: str):
        """Run the optimization pipeline"""

        print("\n" + "=" * 60)
        print(" Starting Job Application Optimization Pipeline")
        print("=" * 60)

        # Agent 1: Analyze job posting
        print("\n[1/4] Analyzing job posting...")
        job_result = self.job_analyzer.run({"job_posting": job_posting})
        print("      Job analysis complete")

        # Calculate match score
        print("\n[2/4] Calculating match score...")
        match_score = self.calculate_match_score(
            job_result['job_analysis'],
            resume
        )
        print(f"      Match score: {match_score['match_percentage']}%")

        # Agent 2: Optimize resume
        print("\n[3/4] Optimizing resume...")
        resume_result = self.resume_optimizer.run({
            "resume": resume,
            "job_analysis": job_result['job_analysis']
        })
        print("      Resume optimization complete")

        # Agent 3: Generate cover letter
        print("\n[4/4] Generating cover letter...")
        cover_letter_result = self.cover_letter_writer.run({
            "resume": resume,
            "job_analysis": job_result['job_analysis'],
            "job_posting": job_posting
        })
        print("      Cover letter generated")

        # Agent 4: Prepare interview materials
        print("\n[5/5] Preparing interview materials...")
        interview_result = self.interview_prep.run({
            "resume": resume,
            "job_analysis": job_result['job_analysis'],
            "optimized_resume": resume_result['optimized_resume']
        })
        print("      Interview prep complete")

        print("\n" + "=" * 60)
        print(" ✓ All agents completed successfully!")
        print("=" * 60 + "\n")

        # Return comprehensive results
        return {
            'original_job_posting': job_posting,
            'original_resume': resume,
            'job_analysis': job_result['job_analysis'],
            'match_score': match_score,
            'optimized_resume': resume_result['optimized_resume'],
            'cover_letter': cover_letter_result['cover_letter'],
            'interview_prep': interview_result['interview_prep']
        }
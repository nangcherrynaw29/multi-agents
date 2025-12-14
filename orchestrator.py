#orchsestrator
from agents.job_analysis_agent import JobAnalysisAgent
from agents.resume_optimizer_agent import ResumeOptimizerAgent
from agents.cover_letter_agent import CoverLetterAgent
from agents.interview_prep_agent import InterviewPrepAgent
from requirement_matcher import RequirementMatcher


class JobApplicationOrchestrator:
    """Coordinates all 4 agents with advanced matching"""

    def __init__(self):
        self.job_analyzer = JobAnalysisAgent()
        self.resume_optimizer = ResumeOptimizerAgent()
        self.cover_letter_writer = CoverLetterAgent()
        self.interview_prep = InterviewPrepAgent()
        self.matcher = RequirementMatcher()

    def optimize_application(self, job_posting: str, resume: str):
        """Run the complete optimization pipeline with advanced matching"""

        print("\n" + "=" * 60)
        print(" Starting Job Application Optimization Pipeline")
        print("=" * 60)

        # Agent 1: Analyze job posting
        print("\n[1/5] Analyzing job posting...")
        job_result = self.job_analyzer.run({"job_posting": job_posting})
        print("      Job analysis complete")

        # Calculate detailed match score with advanced algorithm
        print("\n[2/5] Calculating detailed match score...")
        match_score = self.matcher.calculate_detailed_match(
            job_result['job_analysis'],
            resume
        )
        print(f"       Match score: {match_score['weighted_match_percentage']}% (weighted)")
        print(f"       Full matches: {match_score['full_matches']}/{match_score['total_required_skills']}")
        print(f"       Partial matches: {match_score['partial_matches']}")

        # Agent 2: Optimize resume
        print("\n[3/5] Optimizing resume...")
        resume_result = self.resume_optimizer.run({
            "resume": resume,
            "job_analysis": job_result['job_analysis']
        })
        print("      Resume optimization complete")

        # Agent 3: Generate cover letter
        print("\n[4/5] Generating cover letter...")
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
        print("  All agents completed successfully!")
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
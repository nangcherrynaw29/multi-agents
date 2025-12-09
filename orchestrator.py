from agents.job_analysis_agent import JobAnalysisAgent
from agents.resume_optimizer_agent import ResumeOptimizerAgent


class JobApplicationOrchestrator:
    """Coordinates the agents"""

    def __init__(self):
        self.job_analyzer = JobAnalysisAgent()
        self.resume_optimizer = ResumeOptimizerAgent()

    def optimize_application(self, job_posting: str, resume: str):
        """Run the optimization pipeline"""

        print(" Analyzing job posting...")
        job_result = self.job_analyzer.run({"job_posting": job_posting})

        print(" Optimizing resume...")
        resume_result = self.resume_optimizer.run({
            "resume": resume,
            "job_analysis": job_result['job_analysis']
        })

        # Return results from both agents plus originals
        return {
            'original_job_posting': job_posting,
            'original_resume': resume,
            'job_analysis': job_result['job_analysis'],
            'optimized_resume': resume_result['optimized_resume']
        }
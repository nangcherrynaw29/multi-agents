import os
import json
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from orchestrator import JobApplicationOrchestrator
from comparison_generator import ComparisonGenerator

# Load environment variables from .env file
load_dotenv()

# Configure API
API_KEY = os.getenv('GOOGLE_API_KEY')
if not API_KEY:
    print("Error: GOOGLE_API_KEY not found in .env file!")
    print("Please create a .env file with: GOOGLE_API_KEY=your_key_here")
    exit(1)

genai.configure(api_key=API_KEY)

JOB_POSTING = """
Data Scientist - AI/ML Focus
CloudTech Analytics | San Francisco, CA (Hybrid)

About the Role:
We're looking for a talented Data Scientist to join our AI/ML team. You'll work on cutting-edge 
machine learning projects, from natural language processing to computer vision applications.

Requirements:
- Master's or PhD in Computer Science, Statistics, or related field
- 3+ years experience in data science and machine learning
- Strong proficiency in Python (NumPy, Pandas, Scikit-learn)
- Experience with deep learning frameworks (TensorFlow, PyTorch)
- Solid understanding of statistical analysis and A/B testing
- Experience with SQL and big data technologies (Spark, Hadoop)
- Knowledge of MLOps and model deployment
- Strong communication skills for presenting findings to stakeholders

Nice to Have:
- Experience with NLP and transformer models (BERT, GPT)
- Knowledge of cloud platforms (AWS SageMaker, GCP Vertex AI)
- Publications in top-tier conferences (NeurIPS, ICML, CVPR)
- Experience with recommendation systems
- Knowledge of Kubernetes and Docker

What We Offer:
- Competitive salary: $140k-$180k + equity
- Flexible work schedule
- Health, dental, vision insurance
- Professional development budget
- Work on impactful projects with Fortune 500 clients

Apply with your resume and a brief cover letter explaining your ML experience.
"""

RESUME = """
Sarah Chen
Data Scientist & ML Engineer
Email: sarah.chen@email.com | LinkedIn: linkedin.com/in/sarahchen
Location: San Francisco Bay Area

SUMMARY
Results-driven Data Scientist with 4 years of experience building and deploying machine learning 
models at scale. Specialized in NLP and computer vision with a track record of improving model 
performance and business metrics.

EDUCATION
M.S. in Computer Science (Machine Learning Track) - Stanford University, 2020
B.S. in Mathematics & Computer Science - UC Berkeley, 2018

EXPERIENCE

Senior Data Scientist | TechVision Inc. | 2022 - Present
- Built a sentiment analysis system processing 1M+ customer reviews daily using BERT, improving 
  accuracy by 23%
- Developed computer vision models for product defect detection with 94% precision
- Led A/B testing framework that increased conversion rates by 15%
- Mentored 2 junior data scientists and conducted ML workshops
- Tech Stack: Python, TensorFlow, PyTorch, AWS, Docker, Kubernetes

Data Scientist | DataFlow Solutions | 2020 - 2022
- Created recommendation engine serving 500k+ users with 35% click-through rate improvement
- Implemented MLOps pipeline reducing model deployment time from weeks to days
- Performed statistical analysis and built dashboards for executive reporting
- Collaborated with engineering teams to integrate ML models into production systems
- Tech Stack: Python, Scikit-learn, Spark, SQL, Airflow, GCP

SKILLS
Languages: Python, R, SQL, Java
ML/DL: TensorFlow, PyTorch, Scikit-learn, Keras, XGBoost
Data: Pandas, NumPy, Spark, Hadoop, Airflow
Cloud: AWS (SageMaker, EC2, S3), GCP (Vertex AI, BigQuery)
Tools: Docker, Kubernetes, Git, Jupyter, MLflow

PROJECTS
- Published research paper on transfer learning at ICML 2022
- Open-source contributor to Hugging Face Transformers library
- Kaggle competition: Top 5% in NLP challenge (2021)
"""


def save_results(results: dict, output_dir: str = "results"):
    """Save comprehensive results including comparison view"""
    Path(output_dir).mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Save JSON
    json_file = f"{output_dir}/result_{timestamp}.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Save detailed text report
    txt_file = f"{output_dir}/result_{timestamp}_detailed.txt"
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write(generate_detailed_report(results))

    # Save comparison view
    comparison_file = f"{output_dir}/result_{timestamp}_comparison.txt"
    with open(comparison_file, 'w', encoding='utf-8') as f:
        comparison = ComparisonGenerator.generate_comparison(results)
        f.write(comparison)

    # Save HTML comparison
    html_file = f"{output_dir}/result_{timestamp}_comparison.html"
    with open(html_file, 'w', encoding='utf-8') as f:
        html = ComparisonGenerator.generate_html_comparison(results)
        f.write(html)

    return json_file, txt_file, comparison_file, html_file


def generate_detailed_report(results: dict) -> str:
    """Generate detailed text report"""
    lines = []
    lines.append("=" * 100)
    lines.append("JOB APPLICATION OPTIMIZATION RESULTS - DETAILED REPORT")
    lines.append("=" * 100)
    lines.append("")

    # Match Score Summary
    match = results['match_score']
    lines.append("MATCH SCORE SUMMARY")
    lines.append("-" * 100)
    lines.append(f"Overall Match: {match['match_percentage']}% (full matches only)")
    lines.append(f"Weighted Match: {match['weighted_match_percentage']}% (includes partial matches)")
    lines.append(f"Full Matches: {match['full_matches']}/{match['total_required_skills']}")
    lines.append(f"Partial Matches: {match['partial_matches']}")
    lines.append(f"Missing Skills: {match['missing_count']}")
    lines.append("")

    lines.append("Skills Breakdown by Category:")
    tech = match['technical_match']
    lines.append(f"  Technical Skills: {tech['matched']}/{tech['total']} ({tech['percentage']}%)")
    soft = match['soft_skills_match']
    lines.append(f"  Soft Skills: {soft['matched']}/{soft['total']} ({soft['percentage']}%)")
    lines.append("")

    lines.append("MATCHED SKILLS (with evidence):")
    lines.append("-" * 100)
    for skill_match in match['matched_skills']:
        lines.append(f"* {skill_match['skill']}")
        lines.append(f"  Evidence: {skill_match['evidence']}")
        lines.append("")

    if match['partial_match_details']:
        lines.append("PARTIAL MATCHES:")
        lines.append("-" * 100)
        for partial in match['partial_match_details']:
            lines.append(f"* {partial['skill']} - {partial['reason']}")
        lines.append("")

    lines.append("MISSING SKILLS:")
    lines.append("-" * 100)
    for skill in match['missing_skills']:
        lines.append(f"* {skill}")
    lines.append("")
    lines.append("=" * 100)
    lines.append("")

    # Job Analysis
    job = results['job_analysis']
    lines.append("JOB ANALYSIS")
    lines.append("-" * 100)
    lines.append(f"Title: {job['job_title']}")
    lines.append(f"Company: {job['company']}")
    lines.append(f"Seniority: {job['seniority_level']}")
    lines.append("")

    lines.append("Required Technical Skills:")
    for skill in job['required_technical_skills']:
        lines.append(f"  * {skill}")
    lines.append("")

    lines.append("Required Soft Skills:")
    for skill in job['required_soft_skills']:
        lines.append(f"  * {skill}")
    lines.append("")

    lines.append("Key Responsibilities:")
    for resp in job['key_responsibilities']:
        lines.append(f"  * {resp}")
    lines.append("")
    lines.append("=" * 100)
    lines.append("")

    # Resume Optimization
    opt = results['optimized_resume']
    lines.append("RESUME OPTIMIZATION")
    lines.append("-" * 100)
    lines.append("Optimized Summary:")
    lines.append(opt['summary'])
    lines.append("")

    lines.append("Skills to Emphasize:")
    for skill in opt['skills_to_emphasize']:
        lines.append(f"  * {skill}")
    lines.append("")

    lines.append("Suggested Additions:")
    for suggestion in opt['suggested_additions']:
        lines.append(f"  * {suggestion}")
    lines.append("")
    lines.append("=" * 100)
    lines.append("")

    # Cover Letter
    cover = results['cover_letter']
    lines.append("COVER LETTER")
    lines.append("-" * 100)
    lines.append(cover['cover_letter'])
    lines.append("")
    lines.append(f"Word Count: {cover['word_count']}")
    lines.append(f"Tone: {cover['tone']}")
    lines.append("")
    lines.append("Key Points Highlighted:")
    for point in cover['key_points_highlighted']:
        lines.append(f"  * {point}")
    lines.append("")
    lines.append("=" * 100)
    lines.append("")

    # Interview Prep
    interview = results['interview_prep']
    lines.append("INTERVIEW PREPARATION")
    lines.append("-" * 100)
    lines.append("")

    lines.append("TECHNICAL QUESTIONS:")
    lines.append("-" * 80)
    for i, q in enumerate(interview['technical_questions'], 1):
        lines.append(f"\nQ{i}: {q['question']}")
        lines.append(f"Suggested Answer: {q['suggested_answer']}")
        lines.append("Key Points:")
        for point in q['key_points']:
            lines.append(f"  * {point}")
    lines.append("")

    lines.append("BEHAVIORAL QUESTIONS:")
    lines.append("-" * 80)
    for i, q in enumerate(interview['behavioral_questions'], 1):
        lines.append(f"\nQ{i}: {q['question']}")
        lines.append(f"Suggested Answer: {q['suggested_answer']}")
        lines.append("Key Points:")
        for point in q['key_points']:
            lines.append(f"  * {point}")
    lines.append("")

    lines.append("ROLE-SPECIFIC QUESTIONS:")
    lines.append("-" * 80)
    for i, q in enumerate(interview['role_specific_questions'], 1):
        lines.append(f"\nQ{i}: {q['question']}")
        lines.append(f"Suggested Answer: {q['suggested_answer']}")
        lines.append("Key Points:")
        for point in q['key_points']:
            lines.append(f"  * {point}")
    lines.append("")

    lines.append("QUESTIONS TO ASK INTERVIEWER:")
    lines.append("-" * 80)
    for i, q in enumerate(interview['questions_to_ask'], 1):
        lines.append(f"{i}. {q}")
    lines.append("")

    lines.append("STRENGTHS TO EMPHASIZE:")
    lines.append("-" * 80)
    for i, strength in enumerate(interview['strengths_to_emphasize'], 1):
        lines.append(f"{i}. {strength}")
    lines.append("")

    lines.append("=" * 100)
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 100)

    return "\n".join(lines)


def main():
    print("\n" + "=" * 60)
    print("  Job Application Optimizer")
    print("  Multi-Agent System with 4 Specialized Agents")
    print("=" * 60)

    orchestrator = JobApplicationOrchestrator()

    try:
        results = orchestrator.optimize_application(
            job_posting=JOB_POSTING,
            resume=RESUME
        )

        print("\n" + "=" * 60)
        print("  RESULTS SUMMARY")
        print("=" * 60)

        # Match Score
        match = results['match_score']
        print(f"\nMatch Score: {match['match_percentage']}% (full)")
        print(f"Weighted Match: {match['weighted_match_percentage']}%")
        print(f"Matched Skills: {match['full_matches']}/{match['total_required_skills']}")
        print(f"Partial Matches: {match['partial_matches']}")

        # Job Info
        job = results['job_analysis']
        print(f"\nJob: {job['job_title']}")
        print(f"Company: {job['company']}")
        print(f"Level: {job['seniority_level']}")

        # Optimizations
        opt = results['optimized_resume']
        print(f"\nResume: {len(opt['skills_to_emphasize'])} skills to emphasize")
        print(f"Suggestions: {len(opt['suggested_additions'])} additions")

        # Cover Letter
        cover = results['cover_letter']
        print(f"\nCover Letter: {cover['word_count']} words")
        print(f"Tone: {cover['tone']}")

        # Interview Prep
        interview = results['interview_prep']
        total_questions = (
            len(interview['technical_questions']) +
            len(interview['behavioral_questions']) +
            len(interview['role_specific_questions'])
        )
        print(f"\nInterview Prep: {total_questions} questions prepared")
        print(f"Questions to ask: {len(interview['questions_to_ask'])}")
        print(f"Strengths identified: {len(interview['strengths_to_emphasize'])}")

        # Save results
        print("\nSaving results...")
        json_file, txt_file, comparison_file, html_file = save_results(results)

        print(f"\nResults saved:")
        print(f"  JSON: {json_file}")
        print(f"  Detailed: {txt_file}")
        print(f"  Comparison: {comparison_file}")
        print(f"  HTML: {html_file}")
        print("\nDone! Application optimized and ready to submit.\n")

    except Exception as e:
        print(f"\nError: {e}\n")
        raise


if __name__ == "__main__":
    main()
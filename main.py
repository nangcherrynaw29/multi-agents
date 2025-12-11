import os
import json
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from orchestrator import JobApplicationOrchestrator

# Load environment variables from .env file
load_dotenv()

# Configure API
API_KEY = os.getenv('GOOGLE_API_KEY')
if not API_KEY:
    print(" Error: GOOGLE_API_KEY not found in .env file!")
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
    """Save results to files"""
    # Create results directory
    Path(output_dir).mkdir(exist_ok=True)

    # Generate timestamp for unique filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Save as JSON
    json_file = f"{output_dir}/result_{timestamp}.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Save as readable text
    txt_file = f"{output_dir}/result_{timestamp}.txt"
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("  JOB APPLICATION OPTIMIZATION RESULTS\n")
        f.write("=" * 80 + "\n\n")

        # Match Score Summary
        match = results['match_score']
        f.write("MATCH SCORE SUMMARY\n")
        f.write("-" * 80 + "\n")
        f.write(f"Overall Match: {match['match_percentage']}%\n")
        f.write(f"Matched Skills: {match['matched_count']}/{match['total_required_skills']}\n\n")

        f.write("Skills You Have:\n")
        for skill in match['matched_skills']:
            f.write(f"  - {skill}\n")

        f.write("\nSkills to Develop:\n")
        for skill in match['missing_skills']:
            f.write(f"  - {skill}\n")

        f.write("\n" + "=" * 80 + "\n\n")

        # Original Job Posting
        f.write("ORIGINAL JOB POSTING\n")
        f.write("-" * 80 + "\n")
        f.write(results['original_job_posting'])
        f.write("\n\n" + "=" * 80 + "\n\n")

        # Job Analysis Agent Results
        job = results['job_analysis']
        f.write("JOB ANALYSIS AGENT RESULTS\n")
        f.write("-" * 80 + "\n")
        f.write(f"Title: {job['job_title']}\n")
        f.write(f"Company: {job['company']}\n")
        f.write(f"Seniority: {job['seniority_level']}\n\n")

        f.write("Required Technical Skills:\n")
        for skill in job['required_technical_skills']:
            f.write(f"  • {skill}\n")

        f.write("\nRequired Soft Skills:\n")
        for skill in job['required_soft_skills']:
            f.write(f"  • {skill}\n")

        f.write("\nKey Responsibilities:\n")
        for resp in job['key_responsibilities']:
            f.write(f"  • {resp}\n")

        f.write("\n" + "=" * 80 + "\n\n")

        # Original Resume
        f.write(" ORIGINAL RESUME\n")
        f.write("-" * 80 + "\n")
        f.write(results['original_resume'])
        f.write("\n\n" + "=" * 80 + "\n\n")

        # Resume Optimizer Agent Results
        opt = results['optimized_resume']
        f.write(" RESUME OPTIMIZER AGENT RESULTS\n")
        f.write("-" * 80 + "\n\n")

        f.write("Optimized Summary:\n")
        f.write(opt['summary'] + "\n\n")

        f.write("Skills to Emphasize:\n")
        for skill in opt['skills_to_emphasize']:
            f.write(f"  • {skill}\n")

        f.write("\nSuggested Additions:\n")
        for suggestion in opt['suggested_additions']:
            f.write(f"  • {suggestion}\n")

        f.write("\n" + "=" * 80 + "\n\n")

        # Cover Letter Agent Results
        cover = results['cover_letter']
        f.write("COVER LETTER AGENT RESULTS\n")
        f.write("-" * 80 + "\n\n")
        f.write(cover['cover_letter'])
        f.write(f"\n\nWord Count: {cover['word_count']}")
        f.write(f"\nTone: {cover['tone']}")
        f.write("\n\nKey Points Highlighted:\n")
        for point in cover['key_points_highlighted']:
            f.write(f"  - {point}\n")

        f.write("\n" + "=" * 80 + "\n\n")

        # Interview Prep Agent Results
        interview = results['interview_prep']
        f.write("INTERVIEW PREP AGENT RESULTS\n")
        f.write("-" * 80 + "\n\n")

        f.write("TECHNICAL QUESTIONS:\n")
        f.write("-" * 80 + "\n")
        for i, q in enumerate(interview['technical_questions'], 1):
            f.write(f"\nQ{i}: {q['question']}\n")
            f.write(f"Suggested Answer: {q['suggested_answer']}\n")
            f.write("Key Points:\n")
            for point in q['key_points']:
                f.write(f"  - {point}\n")

        f.write("\n" + "-" * 80 + "\n")
        f.write("BEHAVIORAL QUESTIONS:\n")
        f.write("-" * 80 + "\n")
        for i, q in enumerate(interview['behavioral_questions'], 1):
            f.write(f"\nQ{i}: {q['question']}\n")
            f.write(f"Suggested Answer: {q['suggested_answer']}\n")
            f.write("Key Points:\n")
            for point in q['key_points']:
                f.write(f"  - {point}\n")

        f.write("\n" + "-" * 80 + "\n")
        f.write("ROLE-SPECIFIC QUESTIONS:\n")
        f.write("-" * 80 + "\n")
        for i, q in enumerate(interview['role_specific_questions'], 1):
            f.write(f"\nQ{i}: {q['question']}\n")
            f.write(f"Suggested Answer: {q['suggested_answer']}\n")
            f.write("Key Points:\n")
            for point in q['key_points']:
                f.write(f"  - {point}\n")

        f.write("\n" + "-" * 80 + "\n")
        f.write("QUESTIONS TO ASK THE INTERVIEWER:\n")
        f.write("-" * 80 + "\n")
        for i, q in enumerate(interview['questions_to_ask'], 1):
            f.write(f"{i}. {q}\n")

        f.write("\n" + "-" * 80 + "\n")
        f.write("STRENGTHS TO EMPHASIZE:\n")
        f.write("-" * 80 + "\n")
        for i, strength in enumerate(interview['strengths_to_emphasize'], 1):
            f.write(f"{i}. {strength}\n")

        f.write("\n" + "=" * 80 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 80 + "\n")

    return json_file, txt_file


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
        print(f"\nMatch Score: {match['match_percentage']}%")
        print(f"   Matched: {match['matched_count']}/{match['total_required_skills']} skills")

        # Job Info
        job = results['job_analysis']
        print(f"\n Job: {job['job_title']}")
        print(f"   Company: {job['company']}")
        print(f"   Level: {job['seniority_level']}")

        # Optimizations
        opt = results['optimized_resume']
        print(f"\nResume: {len(opt['skills_to_emphasize'])} skills to emphasize")
        print(f"   {len(opt['suggested_additions'])} suggestions")

        # Cover Letter
        cover = results['cover_letter']
        print(f"\nCover Letter: {cover['word_count']} words")
        print(f"   Tone: {cover['tone']}")

        # Interview Prep
        interview = results['interview_prep']
        total_questions = (
                len(interview['technical_questions']) +
                len(interview['behavioral_questions']) +
                len(interview['role_specific_questions'])
        )
        print(f"\nInterview Prep: {total_questions} questions prepared")
        print(f"   {len(interview['questions_to_ask'])} questions to ask")
        print(f"   {len(interview['strengths_to_emphasize'])} strengths identified")

        # Save results
        print("\n Saving results...")
        json_file, txt_file = save_results(results)

        print(f"\n Results saved:")
        print(f"    JSON: {json_file}")
        print(f"    Text: {txt_file}")
        print("\n Done!\n")

    except Exception as e:
        print(f"\n Error: {e}\n")
        raise


if __name__ == "__main__":
    main()
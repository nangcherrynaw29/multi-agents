import os
import json
import time
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from orchestrator import JobApplicationOrchestrator
from test_examples import EXAMPLES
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


def save_results(results: dict, example_name: str, output_dir: str = "results"):
    """Save comprehensive results including comparison view"""
    Path(output_dir).mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Save JSON
    json_file = f"{output_dir}/{example_name}_{timestamp}.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Save detailed text report with comparison
    txt_file = f"{output_dir}/{example_name}_{timestamp}_detailed.txt"
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write(generate_detailed_report(results))

    # Save comparison view
    comparison_file = f"{output_dir}/{example_name}_{timestamp}_comparison.txt"
    with open(comparison_file, 'w', encoding='utf-8') as f:
        comparison = ComparisonGenerator.generate_comparison(results)
        f.write(comparison)

    # Save HTML comparison (bonus)
    html_file = f"{output_dir}/{example_name}_{timestamp}_comparison.html"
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


def process_all_examples():
    """Process all 5 test examples with rate limiting"""
    print("\n" + "=" * 80)
    print("  BATCH JOB APPLICATION OPTIMIZER")
    print("  Processing 5 Different Job Applications")
    print("=" * 80)

    orchestrator = JobApplicationOrchestrator()
    summary_results = []

    for i, example in enumerate(EXAMPLES, 1):
        print(f"\n{'=' * 80}")
        print(f"  PROCESSING EXAMPLE {i}/5: {example['name'].upper()}")
        print(f"{'=' * 80}")

        try:
            # Run optimization
            results = orchestrator.optimize_application(
                job_posting=example['job_posting'],
                resume=example['resume']
            )

            # Save results
            print("\nSaving results...")
            json_file, txt_file, comparison_file, html_file = save_results(
                results,
                example['name']
            )

            # Collect summary
            match = results['match_score']
            job = results['job_analysis']
            summary_results.append({
                'example': example['name'],
                'job_title': job['job_title'],
                'company': job['company'],
                'match_percentage': match['weighted_match_percentage'],
                'files': {
                    'json': json_file,
                    'detailed': txt_file,
                    'comparison': comparison_file,
                    'html': html_file
                }
            })

            print(f"\nExample {i} complete!")
            print(f"Match Score: {match['weighted_match_percentage']}%")
            print(f"Files saved: {json_file.split('/')[-1]}")

            # Add delay between applications to avoid rate limits
            if i < len(EXAMPLES):
                print("\nWaiting 5 seconds before next application...")
                time.sleep(5)

        except Exception as e:
            print(f"\nError processing {example['name']}: {e}")
            import traceback
            traceback.print_exc()
            continue

    # Print final summary
    print("\n" + "=" * 80)
    print("  BATCH PROCESSING COMPLETE - SUMMARY")
    print("=" * 80)
    print("")

    for i, summary in enumerate(summary_results, 1):
        print(f"{i}. {summary['job_title']} at {summary['company']}")
        print(f"   Match Score: {summary['match_percentage']}%")
        print(f"   Example: {summary['example']}")
        print("")

    print(f"Total applications processed: {len(summary_results)}/5")
    print(f"All results saved in: ./results/")
    print("\nDone! All 5 applications optimized and ready to submit.\n")

    return summary_results


if __name__ == "__main__":
    process_all_examples()
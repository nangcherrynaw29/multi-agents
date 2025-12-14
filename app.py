#app
import os
import json
from datetime import datetime
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file
from dotenv import load_dotenv
import google.generativeai as genai
from orchestrator import JobApplicationOrchestrator
from comparison_generator import ComparisonGenerator

# Load environment variables
load_dotenv()

# Configure API
API_KEY = os.getenv('GOOGLE_API_KEY')
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file!")

genai.configure(api_key=API_KEY)

# Initialize Flask app
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Create results directory
Path("results").mkdir(exist_ok=True)


@app.route('/')
def index():
    """Main upload page"""
    return render_template('upload.html')


@app.route('/process', methods=['POST'])
def process_applications():
    """Process resume with multiple job descriptions"""
    try:
        data = request.get_json()

        resume = data.get('resume', '').strip()
        job_descriptions = data.get('job_descriptions', [])

        # Validation
        if not resume:
            return jsonify({'error': 'Resume is required'}), 400

        # Filter out empty job descriptions
        valid_jobs = [job.strip() for job in job_descriptions if job.strip()]

        if not valid_jobs:
            return jsonify({'error': 'At least one job description is required'}), 400

        # Process each job description
        orchestrator = JobApplicationOrchestrator()
        results = []

        for idx, job_posting in enumerate(valid_jobs):
            try:
                print(f"\nProcessing job {idx + 1}/{len(valid_jobs)}...")

                result = orchestrator.optimize_application(
                    job_posting=job_posting,
                    resume=resume
                )

                # Generate HTML report
                html_content = ComparisonGenerator.generate_html_comparison(result)

                # Save results
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"result_{timestamp}_job{idx + 1}.html"
                filepath = f"results/{filename}"

                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(html_content)

                # Prepare result summary
                job_analysis = result['job_analysis']
                match_score = result['match_score']

                results.append({
                    'id': idx,
                    'job_title': job_analysis['job_title'],
                    'company': job_analysis['company'],
                    'match_score': match_score['weighted_match_percentage'],
                    'full_matches': match_score['full_matches'],
                    'total_skills': match_score['total_required_skills'],
                    'filename': filename,
                    'filepath': filepath
                })

                print(
                    f"Job {idx + 1} complete: {job_analysis['job_title']} - {match_score['weighted_match_percentage']}%")

            except Exception as e:
                print(f"Error processing job {idx + 1}: {str(e)}")
                results.append({
                    'id': idx,
                    'error': str(e),
                    'job_title': f'Job {idx + 1}',
                    'company': 'Error',
                    'match_score': 0
                })

        return jsonify({
            'success': True,
            'results': results,
            'total_processed': len(results)
        })

    except Exception as e:
        print(f"Error in process_applications: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/results/<filename>')
def view_result(filename):
    """View a specific result HTML file"""
    filepath = f"results/{filename}"
    if os.path.exists(filepath):
        return send_file(filepath)
    else:
        return "File not found", 404


@app.route('/download/<filename>')
def download_result(filename):
    """Download a specific result HTML file"""
    filepath = f"results/{filename}"
    if os.path.exists(filepath):
        return send_file(filepath, as_attachment=True)
    else:
        return "File not found", 404


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'api_configured': bool(API_KEY)})


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("  Job Application Optimizer - Web Application")
    print("=" * 60)
    print("\n  Starting server...")
    print("  Open http://localhost:5000 in your browser")
    print("\n" + "=" * 60 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
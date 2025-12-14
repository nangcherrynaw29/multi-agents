#comparison_generator
from typing import Dict, Any


class ComparisonGenerator:
    """Generate before/after comparison reports with safe handling of missing data"""

    @staticmethod
    def _safe_get(data: Dict[str, Any], key: str, default: Any = None) -> Any:
        """Safely get a value from dict, handling null and missing keys"""
        value = data.get(key, default)
        if value is None or value == 'null':
            return default
        return value

    @staticmethod
    def _safe_list(data: Dict[str, Any], key: str) -> list:
        """Safely get a list, returning empty list if missing or not a list"""
        value = data.get(key, [])
        if not isinstance(value, list) or value is None or value == 'null':
            return []
        return value

    @staticmethod
    def generate_comparison(results: Dict[str, Any]) -> str:
        """Generate a formatted before/after comparison"""

        comparison = []
        comparison.append("=" * 100)
        comparison.append("BEFORE vs AFTER COMPARISON")
        comparison.append("=" * 100)
        comparison.append("")

        # Match Score Comparison
        match = results.get('match_score', {})
        comparison.append("MATCH SCORE IMPROVEMENT")
        comparison.append("-" * 100)
        comparison.append(f"Before Optimization: N/A (baseline resume)")
        comparison.append(f"After Optimization:  {match.get('match_percentage', 0)}% full match | "
                          f"{match.get('weighted_match_percentage', 0)}% weighted match")
        comparison.append(
            f"Skills Matched:      {match.get('full_matches', 0)}/{match.get('total_required_skills', 0)} full matches")
        comparison.append(f"Partial Matches:     {match.get('partial_matches', 0)} skills partially matched")
        comparison.append(f"Skills Gap:          {match.get('missing_count', 0)} skills to develop")
        comparison.append("")

        # Technical Skills Comparison
        tech_match = match.get('technical_match', {'matched': 0, 'total': 0, 'percentage': 0})
        comparison.append(f"Technical Skills:    {tech_match['matched']}/{tech_match['total']} "
                          f"({tech_match['percentage']}%)")

        soft_match = match.get('soft_skills_match', {'matched': 0, 'total': 0, 'percentage': 0})
        comparison.append(f"Soft Skills:         {soft_match['matched']}/{soft_match['total']} "
                          f"({soft_match['percentage']}%)")
        comparison.append("")

        # Detailed Skill Analysis
        comparison.append("=" * 100)
        comparison.append("DETAILED SKILL ANALYSIS")
        comparison.append("=" * 100)
        comparison.append("")

        matched_skills = ComparisonGenerator._safe_list(match, 'matched_skills')
        if matched_skills:
            comparison.append("SKILLS YOU HAVE (with evidence from your resume):")
            comparison.append("-" * 100)
            for i, skill_match in enumerate(matched_skills, 1):
                comparison.append(f"{i}. {skill_match.get('skill', 'Unknown')}")
                comparison.append(f"   Evidence: {skill_match.get('evidence', 'No evidence found')}")
                comparison.append("")
        else:
            comparison.append("SKILLS YOU HAVE:")
            comparison.append("-" * 100)
            comparison.append("No direct skill matches found. Consider highlighting transferable skills.")
            comparison.append("")

        partial_matches = ComparisonGenerator._safe_list(match, 'partial_match_details')
        if partial_matches:
            comparison.append("PARTIAL MATCHES (skills you partially demonstrate):")
            comparison.append("-" * 100)
            for i, partial in enumerate(partial_matches, 1):
                comparison.append(f"{i}. {partial.get('skill', 'Unknown')}")
                comparison.append(f"   Status: {partial.get('reason', 'Partial match')}")
                comparison.append("")

        missing_skills = ComparisonGenerator._safe_list(match, 'missing_skills')
        if missing_skills:
            comparison.append("SKILLS TO DEVELOP:")
            comparison.append("-" * 100)
            for i, skill in enumerate(missing_skills, 1):
                comparison.append(f"{i}. {skill}")
            comparison.append("")

        # Resume Summary Comparison
        comparison.append("=" * 100)
        comparison.append("RESUME: BEFORE vs AFTER")
        comparison.append("=" * 100)
        comparison.append("")

        original_resume = results.get('original_resume', 'Original resume not available')
        optimized = results.get('optimized_resume', {})

        comparison.append("ORIGINAL RESUME:")
        comparison.append("-" * 100)
        comparison.append(original_resume[:1000] + "..." if len(original_resume) > 1000 else original_resume)
        comparison.append("")

        comparison.append("OPTIMIZED SUMMARY:")
        comparison.append("-" * 100)
        comparison.append(ComparisonGenerator._safe_get(optimized, 'summary', 'Summary not generated'))
        comparison.append("")

        comparison.append("KEY IMPROVEMENTS:")
        comparison.append("-" * 100)
        comparison.append("* Tailored to emphasize relevant skills")
        comparison.append("* Highlights experiences matching job requirements")
        comparison.append("* Uses keywords from job posting")
        comparison.append("")

        # Skills to Emphasize
        comparison.append("=" * 100)
        comparison.append("OPTIMIZATION STRATEGY")
        comparison.append("=" * 100)
        comparison.append("")

        skills_to_emphasize = ComparisonGenerator._safe_list(optimized, 'skills_to_emphasize')
        comparison.append("SKILLS TO EMPHASIZE IN YOUR APPLICATION:")
        comparison.append("-" * 100)
        if skills_to_emphasize:
            for i, skill in enumerate(skills_to_emphasize, 1):
                comparison.append(f"{i}. {skill}")
        else:
            comparison.append("No specific skills identified. Review your resume for relevant skills.")
        comparison.append("")

        suggested_additions = ComparisonGenerator._safe_list(optimized, 'suggested_additions')
        comparison.append("SUGGESTED ADDITIONS TO YOUR RESUME:")
        comparison.append("-" * 100)
        if suggested_additions:
            for i, suggestion in enumerate(suggested_additions, 1):
                comparison.append(f"{i}. {suggestion}")
        else:
            comparison.append("No specific suggestions at this time. Consider highlighting quantifiable achievements.")
        comparison.append("")

        # Example of New Resume Section
        example_resume = ComparisonGenerator._safe_get(optimized, 'example_resume', '')
        if example_resume:
            comparison.append("EXAMPLE OF OPTIMIZED RESUME:")
            comparison.append("-" * 100)
            comparison.append(example_resume)
            comparison.append("")

        # Cover Letter Preview
        comparison.append("=" * 100)
        comparison.append("NEW DELIVERABLE: COVER LETTER")
        comparison.append("=" * 100)
        comparison.append("")
        comparison.append("BEFORE: No cover letter")
        comparison.append("")
        comparison.append("AFTER: Personalized cover letter generated")
        comparison.append("-" * 100)

        cover = results.get('cover_letter', {})
        cover_text = ComparisonGenerator._safe_get(cover, 'cover_letter', 'Cover letter not generated')
        comparison.append(cover_text[:500] + "..." if len(cover_text) > 500 else cover_text)
        comparison.append("")
        comparison.append(f"Word Count: {cover.get('word_count', 0)} | Tone: {cover.get('tone', 'N/A')}")
        comparison.append("")

        # Interview Prep
        comparison.append("=" * 100)
        comparison.append("NEW DELIVERABLE: INTERVIEW PREPARATION")
        comparison.append("=" * 100)
        comparison.append("")
        comparison.append("BEFORE: No interview preparation")
        comparison.append("")
        comparison.append("AFTER: Comprehensive interview prep materials")
        comparison.append("-" * 100)

        interview = results.get('interview_prep', {})
        tech_qs = ComparisonGenerator._safe_list(interview, 'technical_questions')
        behav_qs = ComparisonGenerator._safe_list(interview, 'behavioral_questions')
        role_qs = ComparisonGenerator._safe_list(interview, 'role_specific_questions')
        total_qs = len(tech_qs) + len(behav_qs) + len(role_qs)

        questions_to_ask = ComparisonGenerator._safe_list(interview, 'questions_to_ask')
        strengths = ComparisonGenerator._safe_list(interview, 'strengths_to_emphasize')

        comparison.append(f"* {total_qs} interview questions with suggested answers")
        comparison.append(f"* {len(questions_to_ask)} questions to ask the interviewer")
        comparison.append(f"* {len(strengths)} key strengths identified")
        comparison.append("")

        if tech_qs:
            comparison.append("Sample Interview Question:")
            q = tech_qs[0]
            comparison.append(f"Q: {q.get('question', 'No question')}")
            answer = q.get('suggested_answer', '')
            comparison.append(f"A: {answer[:200]}..." if len(answer) > 200 else f"A: {answer}")
        comparison.append("")

        # Summary
        comparison.append("=" * 100)
        comparison.append("SUMMARY: VALUE DELIVERED")
        comparison.append("=" * 100)
        comparison.append("")
        comparison.append(f"Match Score:        {match.get('weighted_match_percentage', 0)}% (weighted)")
        comparison.append(f"Resume:             Optimized with {len(suggested_additions)} improvements")
        comparison.append(f"Cover Letter:       {cover.get('word_count', 0)}-word personalized letter created")
        comparison.append(f"Interview Prep:     {total_qs} questions prepared with answers")
        comparison.append(f"Application Status: READY TO SUBMIT")
        comparison.append("")
        comparison.append("=" * 100)

        return "\n".join(comparison)

    @staticmethod
    def _clean_markdown(text: str) -> str:
        """Remove markdown formatting and return plain text"""
        if not text or not isinstance(text, str):
            return ""

        import re
        # Remove markdown bold
        text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
        text = re.sub(r'__(.+?)__', r'\1', text)
        # Remove markdown italic
        text = re.sub(r'\*(.+?)\*', r'\1', text)
        text = re.sub(r'_(.+?)_', r'\1', text)
        # Remove markdown headers
        text = re.sub(r'^#+\s+', '', text, flags=re.MULTILINE)
        # Remove markdown lists
        text = re.sub(r'^\s*[-*+]\s+', '', text, flags=re.MULTILINE)
        text = re.sub(r'^\s*\d+\.\s+', '', text, flags=re.MULTILINE)
        # Remove markdown code blocks
        text = re.sub(r'```[\s\S]*?```', '', text)
        text = re.sub(r'`(.+?)`', r'\1', text)
        return text.strip()

    @staticmethod
    def generate_html_comparison(results: Dict[str, Any]) -> str:
        """Generate a professional HTML version of the comparison with safe handling"""
        # Safely extract all data
        match = results.get('match_score', {})
        job = results.get('job_analysis', {})
        optimized = results.get('optimized_resume', {})
        cover = results.get('cover_letter', {})
        interview = results.get('interview_prep', {})
        original_resume = results.get('original_resume', 'Original resume not available')

        # Safe extraction with defaults
        job_title = ComparisonGenerator._safe_get(job, 'job_title', 'Position')
        company = ComparisonGenerator._safe_get(job, 'company', 'Company')
        seniority = ComparisonGenerator._safe_get(job, 'seniority_level', 'N/A')

        tech_skills = ComparisonGenerator._safe_list(job, 'required_technical_skills')
        soft_skills = ComparisonGenerator._safe_list(job, 'required_soft_skills')
        responsibilities = ComparisonGenerator._safe_list(job, 'key_responsibilities')

        matched_skills = ComparisonGenerator._safe_list(match, 'matched_skills')
        partial_matches = ComparisonGenerator._safe_list(match, 'partial_match_details')
        missing_skills = ComparisonGenerator._safe_list(match, 'missing_skills')

        skills_to_emphasize = ComparisonGenerator._safe_list(optimized, 'skills_to_emphasize')
        suggested_additions = ComparisonGenerator._safe_list(optimized, 'suggested_additions')
        optimized_summary = ComparisonGenerator._safe_get(optimized, 'summary', 'Summary not generated')
        example_resume = ComparisonGenerator._safe_get(optimized, 'example_resume', '')

        cover_letter_text = ComparisonGenerator._safe_get(cover, 'cover_letter', 'Cover letter not generated')
        cover_word_count = cover.get('word_count', 0)
        cover_tone = ComparisonGenerator._safe_get(cover, 'tone', 'N/A')

        tech_questions = ComparisonGenerator._safe_list(interview, 'technical_questions')
        behavioral_questions = ComparisonGenerator._safe_list(interview, 'behavioral_questions')
        role_questions = ComparisonGenerator._safe_list(interview, 'role_specific_questions')
        questions_to_ask = ComparisonGenerator._safe_list(interview, 'questions_to_ask')
        strengths = ComparisonGenerator._safe_list(interview, 'strengths_to_emphasize')

        total_qs = len(tech_questions) + len(behavioral_questions) + len(role_questions)

        # Clean markdown from strengths
        strengths_plain = [ComparisonGenerator._clean_markdown(s) for s in strengths]

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Application Optimization Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }}

        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}

        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            font-weight: 700;
        }}

        .header p {{
            font-size: 1.2em;
            opacity: 0.95;
        }}

        .content {{
            padding: 40px;
        }}

        .score-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 8px;
            margin-bottom: 30px;
            text-align: center;
        }}

        .score-number {{
            font-size: 4em;
            font-weight: 700;
            margin: 20px 0;
        }}

        .score-label {{
            font-size: 1.2em;
            opacity: 0.95;
        }}

        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 30px 0;
        }}

        .stat-box {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #667eea;
        }}

        .stat-box h3 {{
            font-size: 2em;
            color: #667eea;
            margin-bottom: 5px;
        }}

        .stat-box p {{
            color: #666;
            font-size: 0.9em;
        }}

        .section {{
            margin: 40px 0;
        }}

        .section-title {{
            font-size: 1.8em;
            color: #2c3e50;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
        }}

        .job-analysis {{
            background: #f8f9fa;
            padding: 25px;
            border-radius: 8px;
            margin-bottom: 30px;
        }}

        .job-analysis h3 {{
            color: #667eea;
            margin-bottom: 15px;
            font-size: 1.3em;
        }}

        .job-analysis-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}

        .job-detail-box {{
            background: white;
            padding: 15px;
            border-radius: 6px;
            border-left: 3px solid #667eea;
        }}

        .job-detail-box h4 {{
            color: #667eea;
            margin-bottom: 10px;
            font-size: 1.1em;
        }}

        .job-detail-box ul {{
            list-style: none;
            padding: 0;
        }}

        .job-detail-box li {{
            padding: 5px 0;
            color: #555;
        }}

        .job-detail-box li:before {{
            content: "• ";
            color: #667eea;
            font-weight: bold;
            margin-right: 5px;
        }}

        .empty-message {{
            color: #999;
            font-style: italic;
            padding: 10px 0;
        }}

        .comparison {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin: 20px 0;
        }}

        .before, .after {{
            padding: 20px;
            border-radius: 8px;
        }}

        .before {{
            background: #fff3cd;
            border: 2px solid #ffc107;
        }}

        .after {{
            background: #d4edda;
            border: 2px solid #28a745;
        }}

        .before h3, .after h3 {{
            margin-bottom: 15px;
            font-size: 1.3em;
        }}

        .before h3 {{
            color: #856404;
        }}

        .after h3 {{
            color: #155724;
        }}

        .skill-list {{
            list-style: none;
            padding: 0;
        }}

        .skill-list li {{
            padding: 10px;
            margin: 8px 0;
            background: white;
            border-radius: 5px;
            border-left: 4px solid #28a745;
        }}

        .skill-list.missing li {{
            border-left-color: #dc3545;
            background: #f8d7da;
        }}

        .skill-list.partial li {{
            border-left-color: #ffc107;
            background: #fff3cd;
        }}

        .cover-letter {{
            background: #f8f9fa;
            padding: 30px;
            border-radius: 8px;
            border: 2px solid #dee2e6;
            margin: 20px 0;
            white-space: pre-wrap;
            line-height: 1.8;
        }}

        .interview-questions {{
            margin: 20px 0;
        }}

        .question-item {{
            background: #f8f9fa;
            padding: 20px;
            margin: 15px 0;
            border-radius: 8px;
            border-left: 4px solid #667eea;
        }}

        .question-item h4 {{
            color: #667eea;
            margin-bottom: 10px;
        }}

        .badge {{
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.85em;
            font-weight: 600;
            margin: 5px;
        }}

        .badge-success {{
            background: #28a745;
            color: white;
        }}

        .badge-warning {{
            background: #ffc107;
            color: #333;
        }}

        .badge-danger {{
            background: #dc3545;
            color: white;
        }}

        .badge-info {{
            background: #17a2b8;
            color: white;
        }}

        .summary-box {{
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
            color: white;
            padding: 30px;
            border-radius: 8px;
            margin: 30px 0;
        }}

        .summary-box h2 {{
            margin-bottom: 20px;
        }}

        .summary-item {{
            padding: 10px 0;
            border-bottom: 1px solid rgba(255,255,255,0.3);
        }}

        .summary-item:last-child {{
            border-bottom: none;
        }}

        .resume-preview {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            max-height: 400px;
            overflow-y: auto;
            white-space: pre-wrap;
            font-family: monospace;
            font-size: 0.9em;
            line-height: 1.5;
        }}

        @media (max-width: 768px) {{
            .comparison {{
                grid-template-columns: 1fr;
            }}

            .stats-grid {{
                grid-template-columns: 1fr;
            }}

            .job-analysis-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Job Application Optimization Report</h1>
            <p>{job_title} at {company}</p>
        </div>

        <div class="content">
            <!-- Job Analysis Section -->
            <div class="section">
                <h2 class="section-title">Job Analysis</h2>
                <div class="job-analysis">
                    <div style="margin-bottom: 20px;">
                        <h3>Position Details</h3>
                        <p><strong>Job Title:</strong> {job_title}</p>
                        <p><strong>Company:</strong> {company}</p>
                        <p><strong>Seniority Level:</strong> {seniority}</p>
                    </div>

                    <div class="job-analysis-grid">
                        <div class="job-detail-box">
                            <h4>Required Technical Skills</h4>
                            {'<ul>' + ''.join(f'<li>{skill}</li>' for skill in tech_skills) + '</ul>' if tech_skills else '<p class="empty-message">No technical skills specified</p>'}
                        </div>

                        <div class="job-detail-box">
                            <h4>Required Soft Skills</h4>
                            {'<ul>' + ''.join(f'<li>{skill}</li>' for skill in soft_skills) + '</ul>' if soft_skills else '<p class="empty-message">No soft skills specified</p>'}
                        </div>
                    </div>

                    <div style="margin-top: 20px;">
                        <h4 style="color: #667eea; margin-bottom: 10px;">Key Responsibilities</h4>
                        {'<ul style="list-style: none; padding: 0;">' + ''.join(f'<li style="padding: 5px 0; color: #555;"><span style="color: #667eea; margin-right: 5px;">•</span>{resp}</li>' for resp in responsibilities) + '</ul>' if responsibilities else '<p class="empty-message">No responsibilities specified</p>'}
                    </div>
                </div>
            </div>

            <!-- Match Score -->
            <div class="score-card">
                <div class="score-label">Overall Match Score</div>
                <div class="score-number">{match.get('weighted_match_percentage', 0)}%</div>
                <div class="score-label">Weighted Score (Full + Partial Matches)</div>
            </div>

            <div class="stats-grid">
                <div class="stat-box">
                    <h3>{match.get('full_matches', 0)}/{match.get('total_required_skills', 0)}</h3>
                    <p>Full Skill Matches</p>
                </div>
                <div class="stat-box">
                    <h3>{match.get('partial_matches', 0)}</h3>
                    <p>Partial Matches</p>
                </div>
                <div class="stat-box">
                    <h3>{match.get('missing_count', 0)}</h3>
                    <p>Skills to Develop</p>
                </div>
                <div class="stat-box">
                    <h3>{total_qs}</h3>
                    <p>Interview Questions Ready</p>
                </div>
            </div>

            <!-- Skills Analysis -->
            <div class="section">
                <h2 class="section-title">Skills Analysis</h2>

                <h3 style="margin: 20px 0;">Skills You Have <span class="badge badge-success">{len(matched_skills)} Matched</span></h3>
                {'<ul class="skill-list">' + ''.join(f'<li><strong>{s.get("skill", "Unknown")}</strong><br><small style="color: #666;">Evidence: {s.get("evidence", "No evidence")}</small></li>' for s in matched_skills) + '</ul>' if matched_skills else '<p class="empty-message">Sorry, we couldn\'t find direct skill matches. Consider highlighting transferable skills and relevant experience.</p>'}

                {f'''<h3 style="margin: 20px 0;">Partial Matches <span class="badge badge-warning">{len(partial_matches)}</span></h3>
                <ul class="skill-list partial">
                    {''.join(f'<li><strong>{p.get("skill", "Unknown")}</strong><br><small style="color: #666;">{p.get("reason", "Partial match")}</small></li>' for p in partial_matches)}
                </ul>''' if partial_matches else ''}

                <h3 style="margin: 20px 0;">Skills to Develop <span class="badge badge-danger">{len(missing_skills)}</span></h3>
                {'<ul class="skill-list missing">' + ''.join(f'<li>{skill}</li>' for skill in missing_skills) + '</ul>' if missing_skills else '<p class="empty-message">No missing skills identified</p>'}
            </div>

            <!-- Resume Optimization -->
            <div class="section">
                <h2 class="section-title">Resume: Before vs After</h2>
                <div class="comparison">
                    <div class="before">
                        <h3>Original Resume</h3>
                        <div class="resume-preview">{original_resume[:1000] + '...' if len(original_resume) > 1000 else original_resume}</div>
                    </div>
                    <div class="after">
                        <h3>Optimized Summary</h3>
                        <p>{optimized_summary}</p>

                        {f'''<h4 style="margin-top: 20px;">Example Optimized Resume:</h4>
                        <div class="resume-preview" style="max-height: 300px;">{example_resume}</div>''' if example_resume else ''}
                    </div>
                </div>

                <h3 style="margin: 30px 0 15px 0;">Skills to Emphasize</h3>
                {'<div style="display: flex; flex-wrap: wrap; gap: 10px;">' + ''.join(f'<span class="badge badge-info">{skill}</span>' for skill in skills_to_emphasize) + '</div>' if skills_to_emphasize else '<p class="empty-message">Sorry, we couldn\'t identify specific skills to emphasize. Review your resume for relevant skills that match the job description.</p>'}

                <h3 style="margin: 30px 0 15px 0;">Suggested Additions</h3>
                {'<ul class="skill-list">' + ''.join(f'<li>{suggestion}</li>' for suggestion in suggested_additions) + '</ul>' if suggested_additions else '<p class="empty-message">No specific suggestions at this time. Consider highlighting quantifiable achievements and relevant experiences.</p>'}
            </div>

            <!-- Cover Letter -->
            <div class="section">
                <h2 class="section-title">Cover Letter</h2>
                <div style="text-align: center; margin: 20px 0;">
                    <span class="badge badge-info">{cover_word_count} words</span>
                    <span class="badge badge-info">Tone: {cover_tone}</span>
                </div>
                <div class="cover-letter">{cover_letter_text}</div>
            </div>

            <!-- Interview Preparation -->
            <div class="section">
                <h2 class="section-title">Interview Preparation</h2>
                <p style="margin-bottom: 20px;">We've prepared {total_qs} interview questions with suggested answers based on your experience.</p>

                {f'''<h3 style="margin: 30px 0 15px 0;">Technical Questions <span class="badge badge-info">{len(tech_questions)}</span></h3>
                {''.join(f"""<div class="question-item">
                    <h4>Q{i}: {q.get('question', 'No question')}</h4>
                    <p><strong>Suggested Answer:</strong> {q.get('suggested_answer', 'No answer provided')}</p>
                    <p style="margin-top: 10px;"><strong>Key Points:</strong></p>
                    <ul>{''.join(f'<li>{point}</li>' for point in q.get('key_points', []))}</ul>
                </div>""" for i, q in enumerate(tech_questions, 1))}''' if tech_questions else '<p class="empty-message">No technical questions generated</p>'}

                {f'''<h3 style="margin: 30px 0 15px 0;">Behavioral Questions <span class="badge badge-info">{len(behavioral_questions)}</span></h3>
                {''.join(f"""<div class="question-item">
                    <h4>Q{i}: {q.get('question', 'No question')}</h4>
                    <p><strong>Suggested Answer:</strong> {q.get('suggested_answer', 'No answer provided')}</p>
                    <p style="margin-top: 10px;"><strong>Key Points:</strong></p>
                    <ul>{''.join(f'<li>{point}</li>' for point in q.get('key_points', []))}</ul>
                </div>""" for i, q in enumerate(behavioral_questions, 1))}''' if behavioral_questions else '<p class="empty-message">No behavioral questions generated</p>'}

                {f'''<h3 style="margin: 30px 0 15px 0;">Role-Specific Questions <span class="badge badge-info">{len(role_questions)}</span></h3>
                {''.join(f"""<div class="question-item">
                    <h4>Q{i}: {q.get('question', 'No question')}</h4>
                    <p><strong>Suggested Answer:</strong> {q.get('suggested_answer', 'No answer provided')}</p>
                    <p style="margin-top: 10px;"><strong>Key Points:</strong></p>
                    <ul>{''.join(f'<li>{point}</li>' for point in q.get('key_points', []))}</ul>
                </div>""" for i, q in enumerate(role_questions, 1))}''' if role_questions else '<p class="empty-message">No role-specific questions generated</p>'}

                <h3 style="margin: 30px 0 15px 0;">Questions to Ask the Interviewer <span class="badge badge-success">{len(questions_to_ask)}</span></h3>
                {'<ul class="skill-list">' + ''.join(f'<li>{q}</li>' for q in questions_to_ask) + '</ul>' if questions_to_ask else '<p class="empty-message">No questions to ask generated</p>'}

                <h3 style="margin: 30px 0 15px 0;">Key Strengths to Emphasize <span class="badge badge-success">{len(strengths_plain)}</span></h3>
                {'<ul class="skill-list">' + ''.join(f'<li>{strength}</li>' for strength in strengths_plain) + '</ul>' if strengths_plain else '<p class="empty-message">No key strengths identified</p>'}
            </div>

            <!-- Summary -->
            <div class="summary-box">
                <h2>Summary: Value Delivered</h2>
                <div class="summary-item">
                    <strong>Match Score:</strong> {match.get('weighted_match_percentage', 0)}% (weighted)
                </div>
                <div class="summary-item">
                    <strong>Resume:</strong> Optimized with {len(suggested_additions)} improvements
                </div>
                <div class="summary-item">
                    <strong>Cover Letter:</strong> {cover_word_count}-word personalized letter created
                </div>
                <div class="summary-item">
                    <strong>Interview Prep:</strong> {total_qs} questions prepared with answers
                </div>
                <div class="summary-item">
                    <strong>Status:</strong> READY TO SUBMIT
                </div>
            </div>
        </div>
    </div>
</body>
</html>"""
        return html
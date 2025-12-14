# Multi-Agent Job Application Optimizer

**An AI-powered system that optimizes your job applications using multiple specialized agents**

---

## Project Overview

This project is a **multi-agent system** designed to revolutionize the job application process by analyzing job postings and creating comprehensive, tailored application materials. Using Google's Gemini AI and multiple specialized agents, it automates the process of understanding job requirements, optimizing resumes, writing cover letters, and preparing for interviews.

---

## Features

### **Job Analysis Agent**
- Extracts structured information from job postings
- Identifies:
  - Job title and company
  - Seniority level (entry/mid/senior)
  - Required technical skills
  - Required soft skills
  - Key responsibilities

### **Resume Optimizer Agent**
- Analyzes  existing resume against job requirements
- Provides:
  - Optimized professional summary tailored to the role
  - Skills to emphasize in your application
  - Specific suggestions for improvements

### **Cover Letter Agent**
- Generates personalized cover letters (250-400 words)
- Features:
  - Enthusiastic opening specific to role and company
  - Highlights 2-3 most relevant experiences
  - Demonstrates understanding of company needs
  - Professional yet personable tone
  - Clear call to action

### **Interview Preparation Agent**
- Creates comprehensive interview prep materials:
  - 10+ likely interview questions (technical, behavioral, role-specific)
  - Suggested answers based on your experience
  - Questions you should ask the interviewer
  - Key strengths to emphasize during interviews

### **Advanced Requirement Matcher**
- Fuzzy matching with skill synonyms
- Calculates detailed match scores:
  - Full matches vs partial matches
  - Weighted match percentage
  - Evidence extraction from given resume
  - Category-specific matching (technical vs soft skills)

### **Web Application**
- User-friendly Flask-based interface
- Upload resume and multiple job descriptions up to 5
- Process multiple jobs in one session
- Generate HTML reports
- Download and share results

---

## Tech Stack

- **Backend**: Python 3.x, Flask
- **AI Model**: Google Gemini 2.5 Flash
- **API**: Google Generative AI
- **Frontend**: HTML, CSS (responsive design)
- **Data Processing**: JSON, Regex
- **Environment**: python-dotenv

---

## Installation

### Prerequisites
- Python 3.8 or higher
- Google API Key (for Gemini AI)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://gitlab.com/data_ai6/multi_agents.git
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API Key**
   - Create a `.env` file in the root directory
   - Add your Google API key
   - Get your API key from: [Google AI Studio](https://makersuite.google.com/app/apikey)

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   - Navigate to `http://localhost:5000`

---

## Usage

### Web Interface

1. **Start the server**
   ```bash
   python app.py
   ```

2. **Upload your materials**
   - Paste your resume in the Resume text area
   - Add one or more job descriptions 

3. **Process applications**
   - Click "Optimize Applications"
   - Wait for processing (may take 30-60 seconds per job)

4. **View results**
   - See match scores for each job
   - Click "View Report" to see detailed analysis
   - Download HTML reports for offline viewing

### Understanding Your Results

Each report includes:

- **Match Score**: Overall compatibility percentage
- **Skills Analysis**: 
  - Skills you have (with evidence)
  - Partial matches
  - Skills to develop
- **Optimized Resume**: Tailored summary and improvements
- **Cover Letter**: Ready-to-send personalized letter
- **Interview Prep**: Questions, answers, and talking points

---

## Project Structure

```
job-application-optimizer/
├── agents/
│   ├── base_agent.py              # Base class for all agents
│   ├── job_analysis_agent.py      # Job posting analyzer
│   ├── resume_optimizer_agent.py  # Resume optimizer
│   ├── cover_letter_agent.py      # Cover letter generator
│   └── interview_prep_agent.py    # Interview prep generator
├── templates/
│   └── upload.html                # Web interface
├── results/                       # Generated HTML reports
├── app.py                         # Flask web application
├── orchestrator.py                # Agent coordinator
├── requirement_matcher.py         # Advanced skill matching
├── comparison_generator.py        # Report generator
├── requirements.txt               # Python dependencies
├── .env                          # API keys (create this)
└── README.md                     # This file
```

---

## Best Practices

1. **Resume Format**: Use clear, structured text format
2. **Job Descriptions**: Include complete posting text
3. **Multiple Jobs**: Process 3-5 jobs at once for best experience
4. **Review Results**: Always review and customize generated content
5. **API Usage**: Monitor your Google API usage and quotas

---
**Happy Job Hunting! 🚀**
# AI Resume Reviewer
An AI-powered web application that analyzes resumes against job descriptions using Google's Gemini API. It helps job seekers understand how well their resumes align with a target role by identifying matching skills, missing skills, and areas for improvement.

Overview
Applying for jobs with a generic resume can make it difficult to stand out. The **AI Resume Reviewer** simplifies resume evaluation by comparing an uploaded resume with a given job description and generating AI-powered feedback.
The application extracts text from PDF resumes, processes the content using Python, and leverages Google's Gemini API to generate a structured analysis.

Features
- PDF Resume Upload: Upload your resume in PDF format.
- Job Description Analysis: Paste the target job description for comparison.
- AI-Powered Evaluation: Uses Google's Gemini API to analyze resume relevance.
- Resume Match Score: Provides an estimated match score based on the job description.
- Skill Gap Identification: Highlights matching skills and missing skills.
- Improvement Suggestions: Generates recommendations to improve resume alignment with the target role.
- Interactive Results: Displays the analysis through a simple web interface.
- Analyze Another Resume: Navigate back to the home page to perform another analysis.

Tech Stack
 Python - Backend application logic 
 Flask - Web framework and routing 
 Google Gemini API - AI-powered resume analysis 
 PyMuPDF - Extracting text from PDF resumes 
 HTML5 - Web page structure 
 CSS3 - Styling and layout 
 JavaScript - Frontend interactions 
 Jinja2 - Dynamic HTML rendering 

Application Workflow
1. The user uploads a PDF resume and enters a job description.
2. Flask receives the submitted form data.
3. PyMuPDF extracts the text from the uploaded PDF.
4. The extracted resume text and job description are passed to the Gemini API.
5. Gemini analyzes the resume against the job requirements.
6. The generated analysis is returned to the Flask application.
7. The results page displays the match score, matching skills, missing skills, and improvement suggestions.

Project Structure

```text
AI-Resume-Reviewer/
│
├── app.py
├── gemini_client.py
├── gemini_test.py
├── requirements.txt
├── .env
│
├── utils/
│   └── resume_parser.py
│
└── templates/
    ├── index.html
    └── result.html
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/alekhya912/AI-Resume-Reviewer.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Resume-Reviewer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key through [Google AI Studio](https://aistudio.google.com/).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Navigate to:

```text
http://127.0.0.1:5000
```

Upload a PDF resume, enter a job description, and click the analysis button to view the results.

Learning Outcomes
Through this project, I gained practical experience in:
- Developing web applications using Flask.
- Implementing file uploads and handling PDF documents.
- Extracting and processing text using PyMuPDF.
- Integrating Google's Gemini API into a Python application.
- Managing API keys using environment variables.
- Working with HTTP requests, Flask routes, and dynamic HTML templates.
- Building an end-to-end AI-powered application.

Future Enhancements
- Support for additional resume formats such as DOCX.
- More detailed resume section analysis.
- Resume improvement and keyword optimization recommendations.
- Downloadable resume analysis reports.
- Enhanced UI with visual representations of analysis results.

Author
Alekhya Palagummi

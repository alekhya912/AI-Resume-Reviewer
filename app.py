
import os
import secrets
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from utils.resume_parser import extract_resume_text
from gemini_client import analyze_resume

load_dotenv()

app = Flask(__name__)

# Maximum uploaded PDF size: 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


# HOME ROUTE
@app.route("/")
def home():
    return render_template("index.html")


# EXISTING WEBSITE ROUTE
@app.route("/analyze", methods=["POST"])
def analyze():

    resume_file = request.files.get("resume")
    job_description = request.form.get("job_description", "").strip()

    if not resume_file or not resume_file.filename:
        return "Please upload a resume.", 400

    if not resume_file.filename.lower().endswith(".pdf"):
        return "Only PDF files are supported.", 400

    if not job_description:
        return "Please enter a job description.", 400

    pdf_bytes = resume_file.read()
    resume_text = extract_resume_text(pdf_bytes)

    if not resume_text:
        return "Could not extract text from the PDF.", 400

    result = analyze_resume(resume_text, job_description)

    return render_template(
        "result.html",
        result=result,
        filename=resume_file.filename
    )


# NEW API ROUTE FOR AI AGENTS
@app.route("/api/analyze", methods=["POST"])
def api_analyze():

    # Authenticate the AI agent
    expected_key = os.getenv("API_ACCESS_KEY")
    provided_key = request.headers.get("X-API-Key", "")

    if not expected_key:
        return jsonify({"error": "API authentication is not configured."}), 503

    if not secrets.compare_digest(provided_key, expected_key):
        return jsonify({"error": "Unauthorized access."}), 401

    resume_file = request.files.get("resume")
    job_description = request.form.get("job_description", "").strip()

    if not resume_file or not resume_file.filename:
        return jsonify({"error": "Please upload a resume PDF."}), 400

    if not resume_file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are supported."}), 400

    if not job_description:
        return jsonify({"error": "Job description is required."}), 400

    try:
        pdf_bytes = resume_file.read()
        resume_text = extract_resume_text(pdf_bytes)

        if not resume_text:
            return jsonify({"error": "Could not extract text from PDF."}), 400

        result = analyze_resume(resume_text, job_description)

        return jsonify({
            "status": "success",
            "filename": resume_file.filename,
            "analysis": result
        }), 200

    except Exception:
        app.logger.exception("Resume analysis failed")
        return jsonify({"error": "Resume analysis failed. Please try again."}), 500


if __name__ == "__main__":
    app.run(debug=True)

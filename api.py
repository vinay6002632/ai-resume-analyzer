import io
import json
import os
from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, UploadFile
from google import genai
from pydantic import BaseModel
from pypdf import PdfReader

# 1. Load your secret API key and start FastAPI
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
app = FastAPI(title="AI Resume & JD Analyzer")

# 2. Define the exact JSON blueprint
class ResumeAnalysis(BaseModel):
    match_score: int
    missing_skills: list[str]
    suggestions: list[str]

# 3. Create the /analyze endpoint that accepts a PDF + text
@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
):
    # Read the uploaded PDF in memory and extract text
    pdf_bytes = await resume.read()
    reader = PdfReader(io.BytesIO(pdf_bytes))
    resume_text = ""
    for page in reader.pages:
        resume_text += page.extract_text() or ""

    # Ask Gemini to compare the resume and JD
    prompt = f"""
    Compare this resume against the job description. Be strict and realistic.
    Resume: {resume_text}
    Job Description: {job_description}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": ResumeAnalysis,
        },
    )

    # Convert the JSON string into a real JSON response
    return json.loads(response.text)
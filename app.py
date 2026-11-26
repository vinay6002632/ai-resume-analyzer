import json
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from pypdf import PdfReader

# 1. Load API key (works both locally from .env and live on Streamlit Cloud)
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# 2. Define the exact JSON output schema
class ResumeAnalysis(BaseModel):
    match_score: int
    missing_skills: list[str]
    suggestions: list[str]

# 3. Build the web page layout
st.set_page_config(page_title="AI Resume & JD Analyzer", page_icon="📄")
st.title("📄 AI Resume & Job Description Analyzer")
st.write("Upload your PDF resume and paste a job description to get an instant match score and feedback.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description", height=200)

# 4. Run the AI analysis when the user clicks the button
if st.button("Analyze Resume"):
    if not uploaded_file or not job_description.strip():
        st.warning("Please upload a PDF resume and paste a job description first.")
    else:
        with st.spinner("Analyzing your resume..."):
            # Extract text from the uploaded PDF
            reader = PdfReader(uploaded_file)
            resume_text = "".join(page.extract_text() or "" for page in reader.pages)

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

            result = json.loads(response.text)

            # Display the results cleanly
            st.metric("Match Score", f"{result['match_score']}%")
            
            st.subheader("Missing Skills")
            for skill in result["missing_skills"]:
                st.write(f"- {skill}")

            st.subheader("Improvement Suggestions")
            for tip in result["suggestions"]:
                st.write(f"- {tip}")
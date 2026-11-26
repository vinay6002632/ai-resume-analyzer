# 📄 AI Resume & Job Description Analyzer

An end-to-end Generative AI application that evaluates PDF resumes against job descriptions and returns a structured match score, missing skills, and actionable improvement tips.

🔗 **Live Demo:** [Try the App Here](YOUR_LIVE_STREAMLIT_LINK)

## ✨ Features
- **PDF Resume Parsing:** Extracts text from uploaded PDF resumes using `PyPDF`.
- **Structured AI Output:** Uses the Google Gemini API (`google-genai` SDK) with **Pydantic** schemas to guarantee strict, predictable JSON responses.
- **Dual Interface:** Includes both an interactive **Streamlit** web UI (`app.py`) and a REST API backend built with **FastAPI** (`api.py`).

## 🛠️ Tech Stack
- **Language:** Python
- **LLM & SDK:** Google Gemini API (`google-genai`)
- **Validation:** Pydantic
- **Frontend:** Streamlit
- **Backend API:** FastAPI & Uvicorn
- **PDF Processing:** PyPDF

## 🚀 Run Locally
1. Clone the repository:
   ```bash
   git clone [https://github.com/vinay6002632/ai-resume-analyzer.git](https://github.com/vinay6002632/ai-resume-analyzer.git)
   cd ai-resume-analyzer
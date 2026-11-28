# AI Resume Analyzer

## Project Overview

AI Resume Analyzer is a Generative AI application
that analyzes resumes and provides feedback using
Large Language Models (LLMs).

Users can upload their resumes in PDF or DOCX format
and receive insights about their skills, experience,
strengths, weaknesses, and improvement suggestions.

Users can also provide a job description to compare
their resume against specific job requirements.

## Features

- PDF and DOCX Resume Upload
- Resume Text Extraction
- Technical Skills Identification
- Soft Skills Identification
- Experience Analysis
- Strengths and Weaknesses Analysis
- Job Description Matching
- AI-powered Improvement Suggestions

## Technologies Used

- Python
- Streamlit
- Ollama
- Llama 3.2
- PyPDF2
- Python-docx

## Installation

1. Clone the repository.

2. Install the required libraries:

   pip install -r requirements.txt

3. Download the Ollama model:

   ollama pull llama3.2

4. Run the application:

   streamlit run app.py

## Project Structure

AI_Resume_Analyzer/
│
├── app.py
├── requirements.txt
└── README.md

## Working

1. Upload a resume.
2. Enter a job description (optional).
3. Click Analyze Resume.
4. Resume text is extracted.
5. Ollama analyzes the resume.
6. Analysis results are displayed in Streamlit.

## Note

This project uses Ollama to run the language model
locally. Resume content is processed through the
local Ollama model.

Scoring and recommendations are AI-generated and
should be reviewed by the user.
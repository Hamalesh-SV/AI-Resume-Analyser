import streamlit as st
import ollama
import PyPDF2
from docx import Document

# Page Configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="centered"
)

# Title
st.title("AI Resume Analyzer")

st.write("Upload your resume and get AI-powered feedback.")

# Resume Upload
uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf", "docx"]
)

# Job Description
job_description = st.text_area(
    "Enter Job Description (Optional)",
    placeholder="Paste the job description here..."
)


# Extract text from PDF
def extract_pdf(file):

    pdf = PyPDF2.PdfReader(file)

    text = ""

    for page in pdf.pages:
        text += page.extract_text() or ""

    return text


# Extract text from DOCX
def extract_docx(file):

    document = Document(file)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


# Generate Button
if st.button("Analyze Resume"):

    if uploaded_file is None:

        st.warning("Please upload your resume.")

    else:

        with st.spinner("Analyzing your resume..."):

            try:

                # Extract Resume Text
                if uploaded_file.name.endswith(".pdf"):

                    resume_text = extract_pdf(uploaded_file)

                else:

                    resume_text = extract_docx(uploaded_file)

                if not resume_text.strip():

                    st.error("Could not extract text from the resume.")

                else:

                    # AI Prompt
                    prompt = f"""
                    You are an expert Resume Analyzer and Career Advisor.

                    Analyze the following resume carefully.

                    RESUME:
                    {resume_text}

                    JOB DESCRIPTION:
                    {job_description if job_description.strip() else "Not provided"}

                    Provide the analysis using these sections:

                    1. Resume Summary
                    - Summarize the candidate's profile.

                    2. Technical Skills
                    - Identify technical skills.

                    3. Soft Skills
                    - Identify soft skills.

                    4. Experience Analysis
                    - Analyze the candidate's experience.

                    5. Strengths
                    - List the candidate's strengths.

                    6. Weaknesses
                    - Identify areas that need improvement.

                    7. Job Suitability
                    - If a job description is provided,
                      compare the resume with the job requirements.
                    - Otherwise, explain the candidate's general
                      career suitability.
                    - Do not invent qualifications or experience.

                    8. Improvement Suggestions
                    - Provide practical recommendations
                      to improve the resume.

                    Give clear and professional answers.
                    Do not assume information that is not
                    available in the resume.
                    """

                    # Ollama Streaming Response
                    response = ollama.chat(
                        model="llama3.2",
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        stream=True
                    )

                    # Display Result
                    st.subheader("Resume Analysis")

                    answer = st.empty()

                    full_response = ""

                    # Generate response progressively
                    for chunk in response:

                        content = chunk["message"]["content"]

                        full_response += content

                        answer.markdown(full_response + "▌")

                    # Final Answer
                    answer.markdown(full_response)

            except Exception as e:

                st.error(f"Error: {e}")
import streamlit as st
from groq import Groq
st.set_page_config(page_title="🤖ai_interview_assist")
st.title("🤖AI INTERVIEW ASSISTANT")
st.caption("Created by ASHNA ")

role= st.selectbox("Job role",
                   ["python developer","java developer","data analyst","full stack developer "])

key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key= key)

prompt="Generate 5 interview questions for the role of "+role
if st.button("Generate response"):
  response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role" : "system",
            "content": " you are a 10 years experienced technical interviewer."
        },
        { 
            "role":"user",
            "content": prompt
        }],
   
    temperature=0.7,
    max_tokens=1000
)
  output = response.choices[0].message.content
  st.write(output)
  
import streamlit as st
from groq import Groq
from pypdf import PdfReader

# Page Configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="centered"
)

# Application Title
st.title("📄 AI Resume Analyzer")
st.caption("Developed by Ashna S")

st.write("Analyze your resume and improve your career opportunities! 🚀")

# Job Role Selection
job_role = st.selectbox(
    "Select Your Target Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Machine Learning Engineer",
        "Full Stack Developer",
        "AI Engineer"
    ]
)

# Resume Upload
uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

# Sidebar
with st.sidebar:

    with st.expander("👤 My Profile"):

        st.write("Name: Ashna S")
        st.write("College: Sethu Institute of Technology")
        st.write("Department: AI & DS")
        st.write("Year: 3rd Year")

    with st.expander("📌 About Project"):

        st.write("""
        AI Resume Analyzer helps students
        analyze their resumes.

        It identifies skills, strengths,
        weaknesses and improvement areas
        using Groq AI.
        """)

# AI Model Selection
st.sidebar.subheader("🤖 Choose AI Model")

selected_model = st.sidebar.radio(
    "Select Model",
    ["GPT-OSS", "QWEN"]
)

model_options = {
    "GPT-OSS": "openai/gpt-oss-120b",
    "QWEN": "qwen/qwen3-32b"
}

# Analyze Button
if st.button("Analyze My Resume 🚀"):

    if uploaded_file is None:

        st.warning("Please upload your resume!")

    else:

        with st.spinner("Analyzing Your Resume..."):

            try:

                # Read PDF
                pdf_reader = PdfReader(uploaded_file)

                resume_text = ""

                for page in pdf_reader.pages:
                    resume_text += page.extract_text() or ""

                if not resume_text.strip():
                    st.error("No readable text found in the PDF.")
                    st.stop()

                # API Configuration
                api_key = st.secrets["GROQ_API_KEY"]

                client = Groq(api_key=api_key)

                # Prompt Creation
                prompt = f"""
                Analyze the following resume for the
                selected job role.

                Target Job Role: {job_role}

                Resume:
                {resume_text[:12000]}

                Provide:

                1. Resume Summary
                2. Identified Technical Skills
                3. Strengths
                4. Missing Skills
                5. Improvement Suggestions
                6. Interview Preparation Tips

                Give a clear and structured response.
                """

                # AI Response
                response = client.chat.completions.create(

                    model=model_options[selected_model],

                    messages=[
                        {
                            "role": "system",
                            "content": """
                            You are an expert HR recruiter
                            and professional resume analyst.
                            Analyze resumes and provide
                            constructive career guidance.
                            """
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],

                    temperature=0.5
                )

                # Display Result
                result = response.choices[0].message.content

                st.success("Resume Analysis Completed!")

                st.subheader("📊 Resume Analysis Report")

                st.markdown(result)

            except Exception as error:

                st.error(f"Something went wrong: {error}")


  

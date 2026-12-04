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

# Page Configuration
st.set_page_config(
    page_title="AI Interview Preparation",
    page_icon="🤖",
    layout="centered"
)

# Application Title
st.title("🤖 AI Interview Preparation Assistant")
st.caption("Developed by Ashna S")

st.write("Prepare yourself for your dream job! 🚀")

# Job Role Selection
job_role = st.selectbox(
    "Select Your Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Machine Learning Engineer",
        "Full Stack Developer"
    ]
)

# Difficulty Level Selection
difficulty = st.selectbox(
    "Select Your Difficulty Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# Sidebar - Profile and Project Details
with st.sidebar:

    with st.expander("👤 My Profile", expanded=False):

        st.write("Name: Ashna S")
        st.write("Year: 3rd Year")
        st.write("College: Sethu Institute of Technology")

        st.write("### About Me")

        st.write("""
        Hello! I am Ashna S.

        I am pursuing B.Tech Artificial Intelligence
        and Data Science at Sethu Institute of Technology.

        I am interested in Artificial Intelligence,
        Machine Learning and Data Science.
        """)

    # Project Information
    with st.expander("📌 About Project", expanded=False):

        st.write("### AI Interview Preparation Assistant")

        st.write("""
        This application helps students prepare
        for technical interviews.

        It generates interview questions based on
        the selected job role and difficulty level.

        It uses Groq AI models to generate
        intelligent interview questions.
        """)

# AI Model Selection
st.sidebar.subheader("🤖 Choose AI Model")

selected_model = st.sidebar.radio(
    "Select Model",
    [
        "GPT-OSS",
        "GPT-OSS-20B",
        "QWEN"
    ]
)

# Model Configuration
model_options = {
    "GPT-OSS": "openai/gpt-oss-120b",
    "GPT-OSS-20B": "openai/gpt-oss-20b",
    "QWEN": "qwen/qwen3-32b"
}

# Generate Button
if st.button("Generate Interview Questions 🚀"):

    # Loading Spinner
    with st.spinner("Generating Interview Questions..."):

        try:

            # API Configuration
            api_key = st.secrets["GROQ_API_KEY"]

            client = Groq(api_key=api_key)

            # Prompt Creation
            prompt = f"""
            Generate 5 technical interview questions
            for the following details.

            Job Role: {job_role}

            Difficulty Level: {difficulty}

            Questions should be relevant to the
            selected job role and difficulty level.

            If Beginner, generate basic questions.

            If Intermediate, generate moderate
            technical questions.

            If Advanced, generate challenging
            technical questions.

            Number the questions from 1 to 5.
            """

            # AI Response
            response = client.chat.completions.create(

                model=model_options[selected_model],

                messages=[
                    {
                        "role": "system",
                        "content": """
                        You are an experienced technical
                        interviewer who helps students
                        prepare for job interviews.
                        Generate clear and relevant
                        technical interview questions.
                        """
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.7
            )

            # Display Result
            result = response.choices[0].message.content

            st.success("Questions Generated Successfully!")

            st.subheader("📝 Your Interview Questions")

            st.write(result)

        except Exception as error:

            st.error(f"Something went wrong: {error}")


             
                    

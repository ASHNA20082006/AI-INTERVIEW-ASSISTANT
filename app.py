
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

# Job Role Selection - Drop-down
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

# Experience Level Selection
experience = st.selectbox(
    "Select Your Experience Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# Sidebar - Profile Details
with st.sidebar:

    with st.expander("👤 My Profile", expanded=False):

        st.write("Name: Ashna S")
        st.write("Age: 19")
        st.write("College: Sethu Institute of Technology")
        st.write("Department: Artificial Intelligence and Data Science")
        st.write("Year: 3rd Year")

        st.write("### About Me")

        st.write("""
        Hello! I am Ashna S.
        I am pursuing B.Tech Artificial Intelligence
        and Data Science at Sethu Institute of Technology.

        I am interested in Python, Machine Learning
        and Artificial Intelligence.
        """)

    # Project Information
    with st.expander("📌 About Project", expanded=False):

        st.write("### AI Interview Preparation Assistant")

        st.write("""
        This application helps students prepare for
        technical interviews.

        It generates interview questions based on
        the selected job role and experience level.

        It uses Groq AI models to generate
        intelligent interview questions.
        """)

# AI Model Selection - Radio Button
st.sidebar.subheader("🤖 Choose AI Model")

selected_model = st.sidebar.radio(
    "Select Model",
    [
        "GPT-OSS",
        "QWEN"
    ]
)

# Model Configuration
model_options = {
    "GPT-OSS": "openai/gpt-oss-120b",
    "QWEN": "qwen/qwen3-32b"
}

# Generate Button
if st.button("Generate Interview Questions 🚀"):

    # Loading Animation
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
            Experience Level: {experience}

            Questions should be relevant to the selected
            job role and experience level.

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






            ##colour

# Custom CSS Styling
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(
        135deg,
        #E0F2FE,
        #F3E8FF,
        #FCE7F3
    );
}

/* Main Title */
h1 {
    color: #4F46E5 !important;
    text-align: center;
    font-weight: 800 !important;
}

/* Subheadings */
h2, h3 {
    color: #312E81 !important;
}

/* Caption */
.stCaption {
    color: #7C3AED !important;
    text-align: center;
}

/* Normal Text */
p, label {
    color: #1E293B;
}

/* Select Boxes */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border: 2px solid #A78BFA;
    border-radius: 10px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #6366F1,
        #A855F7
    );
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s;
}

/* Button Hover */
.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #7C3AED,
        #EC4899
    );
    color: white;
    transform: scale(1.02);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #312E81,
        #6D28D9
    );
}

/* Sidebar Text */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: white !important;
}

/* Expanders */
.streamlit-expanderHeader {
    background-color: #DDD6FE;
    border-radius: 10px;
    color: #312E81 !important;
    font-weight: bold;
}

/* Success Message */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Result Container */
.stMarkdown {
    line-height: 1.8;
}

</style>
""", unsafe_allow_html=True)

                    

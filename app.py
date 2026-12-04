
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


import streamlit as st
from groq import Groq

# Page Configuration
st.set_page_config(
    page_title="AI Interview Preparation",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS Styling
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(
        135deg,
        #E0C3FC,
        #D9E4F5,
        #FBC2EB
    );
}

/* Main Title */
h1 {
    color: #5B21B6 !important;
    text-align: center;
    font-size: 38px !important;
    font-weight: 900 !important;
}

/* Caption */
.stApp [data-testid="stCaptionContainer"] {
    color: #7E22CE;
    text-align: center;
    font-weight: bold;
}

/* Headings */
h2, h3 {
    color: #581C87 !important;
    font-weight: 800 !important;
}

/* Normal Text */
p, label {
    color: #312E81;
    font-weight: 500;
}

/* Select Boxes */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border: 2px solid #A855F7;
    border-radius: 12px;
}

/* Main Button */
.stButton > button {
    background: linear-gradient(
        90deg,
        #7C3AED,
        #DB2777,
        #2563EB
    );
    color: white;
    border: none;
    border-radius: 15px;
    height: 50px;
    font-size: 17px;
    font-weight: bold;
    width: 100%;
    box-shadow: 0 5px 15px #A78BFA;
    transition: 0.3s;
}

/* Button Hover */
.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 20px #9333EA;
    color: white;
}

/* Sidebar Background */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #312E81,
        #7E22CE,
        #BE185D
    );
}

/* Sidebar Text */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] span {
    color: white !important;
}

/* Sidebar Expander */
section[data-testid="stSidebar"] details {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.3);
    border-radius: 12px;
    margin-bottom: 12px;
}

/* Radio Buttons */
div[role="radiogroup"] label {
    background: rgba(255,255,255,0.65);
    border-radius: 10px;
    padding: 8px;
    margin: 5px;
}

/* Success Message */
div[data-testid="stAlert"] {
    border-radius: 12px;
    border-left: 5px solid #16A34A;
}

/* Output Container */
div[data-testid="stMarkdownContainer"] {
    line-height: 1.8;
}

/* Horizontal Divider */
hr {
    border-color: #A855F7;
}

</style>
""", unsafe_allow_html=True)


# Application Title
st.title("🤖 AI Interview Preparation Assistant")

st.caption("✨ Developed by Ashna S ✨")

st.write(
    "🚀 Prepare yourself for your dream job with Artificial Intelligence!"
)

st.divider()

# Job Role Selection
st.subheader("💼 Select Your Job Role")

job_role = st.selectbox(
    "Choose Your Career",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Machine Learning Engineer",
        "Full Stack Developer"
    ]
)

# Experience Level
st.subheader("📊 Select Your Experience Level")

experience = st.selectbox(
    "Choose Your Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

st.divider()

# Sidebar
with st.sidebar:

    st.title("👩‍💻 My Dashboard")

    with st.expander("👤 My Profile", expanded=False):

        st.write("**Name:** Ashna S")
        st.write("**Age:** 19")
        st.write("**College:** Sethu Institute of Technology")
        st.write("**Department:** Artificial Intelligence and Data Science")
        st.write("**Year:** 3rd Year")

        st.write("### 🌟 About Me")

        st.write("""
        Hello! I am Ashna S.

        I am pursuing B.Tech Artificial Intelligence
        and Data Science at Sethu Institute of Technology.

        I am passionate about Python, Machine Learning
        and Artificial Intelligence.
        """)

    with st.expander("📌 About Project", expanded=False):

        st.write("### 🤖 AI Interview Preparation Assistant")

        st.write("""
        This application helps students prepare
        for technical interviews.

        It generates interview questions based on
        the selected job role and experience level.

        It uses Groq AI models to generate
        intelligent interview questions.
        """)

    st.divider()

    st.subheader("🤖 Choose AI Model")

    selected_model = st.radio(
        "Select Your Model",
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

st.divider()

# Generate Button
if st.button("🚀 Generate Interview Questions"):

    with st.spinner("✨ AI is preparing your questions..."):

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

            st.success("🎉 Questions Generated Successfully!")

            st.divider()

            st.subheader("📝 Your Interview Questions")

            st.markdown(result)

            st.balloons()

        except Exception as error:

            st.error(f"Something went wrong: {error}")



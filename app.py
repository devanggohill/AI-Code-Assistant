import streamlit as st
from google import genai

# -----------------------------------------------------
# Streamlit Page Settings
# -----------------------------------------------------
st.set_page_config(page_title="AI Code Assistant", page_icon="💻", layout="centered")

st.title("💻 AI Code Assistant By Devang ")
st.write("Generate, Debug, or Explain Code")

# -----------------------------------------------------
# Gemini API Setup (Direct Key)
# -----------------------------------------------------
API_KEY = "AIzaSyCyN90TmwcE2bu-FSlJG2DwHsYCJNXkWvE"
client = genai.Client(api_key=API_KEY)

# -----------------------------------------------------
# Coding Language Dropdown
# -----------------------------------------------------
language = st.selectbox(
    "Choose coding language:",
    [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "HTML/CSS",
        "SQL",
        "PHP",
        "Kotlin",
        "Swift",
        "Go",
        "Rust"
    ]
)

# -----------------------------------------------------
# Feature Selection Dropdown
# -----------------------------------------------------
task = st.selectbox(
    "Choose a function:",
    ["Code Generator", "Code Debugger", "Code Explainer"]
)

user_input = st.text_area("Enter your query or code:", height=200)

# -----------------------------------------------------
# Helper: Detect Intent using LLM
# -----------------------------------------------------
def detect_intent(text):
    prompt = f"""
    You are an intent classifier.

    Classify the user's message into ONE category ONLY:
    - generation
    - debugging
    - explanation

    Message: {text}

    Return ONLY the category name.
    """
    try:
        result = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return result.text.strip().lower()
    except:
        return "generation"


# -----------------------------------------------------
# Run Button
# -----------------------------------------------------
if st.button("Generate Output"):
    if not user_input.strip():
        st.warning("⚠️ Please enter input before generating output.")
    else:

        with st.spinner("Processing..."):

            # Detect actual user intent
            intent = detect_intent(user_input)

            # ---- Intent Validation ----
            if task == "Code Generator" and intent != "generation":
                st.error("❌ Your input looks like debugging or explanation.\n\nUse **Code Debugger** or **Code Explainer**.")
                st.stop()

            if task == "Code Debugger" and intent != "debugging":
                st.error("❌ This input is NOT debugging.\n\nFor new code use **Code Generator**.")
                st.stop()

            if task == "Code Explainer" and intent != "explanation":
                st.error("❌ Your input looks like code generation.\n\nUse **Code Generator** or **Code Debugger**.")
                st.stop()

            # -----------------------------------------------------
            # Prompt Templates
            # -----------------------------------------------------
            if task == "Code Generator":
                prompt = f"""
                You are an expert {language} developer.
                Generate clean, optimized, production-ready code.

                Language: {language}
                Requirement: {user_input}

                Include:
                - Proper comments
                - Best practices
                """

            elif task == "Code Debugger":
                prompt = f"""
                You are an expert debugger for {language}.

                Debug this code:
                {user_input}

                Provide:
                - All errors with explanation
                - Corrected {language} code
                - Suggestions to avoid errors
                """

            elif task == "Code Explainer":
                prompt = f"""
                You are a senior {language} instructor.
                Explain this code in simple language:

                {user_input}

                Include:
                - Summary of what the code does
                - Line-by-line explanation
                - Improvements for clean code
                """

            # -----------------------------------------------------
            # Gemini API Output
            # -----------------------------------------------------
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )

            st.subheader("✅ Output")
            st.write(response.text)

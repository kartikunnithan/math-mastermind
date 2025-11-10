import streamlit as st
from google import genai
from google.genai import types
import config
import io
client=genai.Client(api_key=config.GEMINI_API_KEY)
def generate_response(prompt: str) -> str:
    try:
        response= client.generate_text(
            model=config.GEMINI_MODEL,
            prompt=types.TextPrompt(text=prompt),
            max_output_tokens=150
        )
        return response.text
    except Exception as e:
        return f"Error generating response: {e}"
st.set_page_config(page_title="Math Solver",page_icon="🤖")
st.title("🤖 Gemini Math Solver")
st.write("Enter a math problem and get the solution.")
difficulty=st.selectbox(
    "Select difficulty level:",
    ["Beginner", "Intermediate", "Advanced"]
)
user_problem=st.text_area("✏️Enter your math problem here:",height=150)
if st.button("Solve Problem📝"):
    if user_problem.strip():
        with st.spinner("Analkyzing your problem......"):
            prompt=(
                f"You are a math tutor. Solve the following {difficulty.lower()}-level math problem step-by-step\n\n"
                f"{user_problem}\n\n"
                f"Explain each step clearly and show the final answer."
            )
            result=generate_response(prompt)
            st.subheader("🧠Step-by-step solution:")
            st.write(result)
    else:
        st.warning("Please enter a math problem to solve")
st.markdown("- - -")
st.caption("Developed by mr Kartik😊 using gemini")

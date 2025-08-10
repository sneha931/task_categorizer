import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Streamlit UI
st.set_page_config(page_title="Task Priority Agent", page_icon="✅", layout="centered")
st.title("📋 AI Task Priority Agent")
st.write("Enter your tasks below, and I'll categorize them into High, Medium, and Low priorities.")

# Text input area
tasks_input = st.text_area("✏️ Paste your tasks here (one per line)", height=200)

if st.button("🚀 Categorize Tasks"):
    if not tasks_input.strip():
        st.warning("Please enter at least one task.")
    else:
        prompt = f"""
        You are a smart task planning agent.
        Given a list of tasks, categorize them into 3 priority buckets:
        - High Priority
        - Medium Priority
        - Low Priority

        {tasks_input}

        Return response in this format:
        High Priority:
        - task 1
        - task 2
        Medium Priority:
        - task 1
        - task 2
        Low Priority:
        - task 1
        - task 2
        """
        
        with st.spinner("🤖 Analyzing and categorizing tasks..."):
            model = genai.GenerativeModel("models/gemini-1.5-flash-latest")
            response = model.generate_content(prompt)
            st.subheader("📌 Categorized Tasks")
            st.markdown(response.text)

st.markdown("---")
st.caption("Powered by Google Gemini API + Streamlit")




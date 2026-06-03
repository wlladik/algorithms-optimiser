import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

st.set_page_config(page_title="AI Code Optimizer", layout="wide")
st.title("AI Code Optimizer & Analyzer")
st.markdown("The optimizer will check your Python files to improve algorithmic complexity (Big O).")

FOLDER_PATH = "target_files"

if not os.path.exists(FOLDER_PATH):
    os.makedirs(FOLDER_PATH)

python_files = [f for f in os.listdir(FOLDER_PATH) if f.endswith(".py")]

if not python_files:
    st.warning(f"Folder '{FOLDER_PATH}' is empty. Add some .py files to analyze.")
else:
    selected_files = st.selectbox("Choose a file for optimization: ", python_files)

    file_path = os.path.join(FOLDER_PATH, selected_files)

    with open(file_path, "r", encoding="utf-8") as file:
        code_content = file.read()

    st.subheader(f"Original code: {selected_files}")
    st.code(code_content, language="python")

    if st.button("Analyze and optimize"):
        with st.spinner("AI is analyzing your code..."):

            prompt = f"""Act as a Senior Software Engineer. 
            Analyze the following Python function for time and space complexity. 
            Identify bottlenecks and refactor the code to achieve optimal performance (e.g., O(n) or O(n log n)). 
            Explain the Big-O notation of your new solution and the quality improvements made.

            Code to analyze:
            {code_content}"""

            try:
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",  # or gpt-4o
                    messages=[
                        {"role": "system", "content": "You are a code optimization expert."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.2
                )

                st.success("Done!")
                st.subheader("Result of refactoring and analysis: ")
                st.markdown(response.choices[0].message.content)

            except Exception as e:
                st.error(f"API error...")


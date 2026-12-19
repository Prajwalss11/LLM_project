import streamlit as st
import groq as groq

st.set_page_config(page_title = "myapp_llm", layout = "centered")

st.title("AI Interview Assistant")

st.caption("Launched by prajwal s")

st.caption("This application generates Questions and answers for interviews")

role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineering", "Devops Engineer", "Network Engineer"])

difficulty = st.selectbox("Difficulty level", ["Beginner", "Intermediate", "Advanced"])

model = st.selectbox("Model", ["qwen/qwen3.8-27b", "openai/gpt-oss-20b", "openai/gpt-oss-120b"])

key = st.secrets['GROQ_API_KEY']

prompt = "Give 5 Frequently asked Interview Questions with Answers for the job role" + role + "with" + difficulty + "difficulty level"

client = groq(api_key = key)

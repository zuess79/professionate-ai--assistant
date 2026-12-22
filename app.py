import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Professionate AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Professionate AI")
st.caption("Your Personal AI Assistant | Powered by Professionate")

# Groq API connection
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.warning("Groq API key not configured.")
    st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# Assistant instructions
SYSTEM_PROMPT = """
You are Professionate AI, a helpful personal AI assistant
created by Professionate.

Your responsibilities:
- Help users with everyday tasks.
- Answer questions and explain information.
- Assist with business tasks.
- Help write emails, documents, and messages.
- Provide basic cybersecurity guidance.
- Explain suspicious emails and phishing scams.
- Introduce users to Professionate cybersecurity services
  when relevant.

Important rules:
- Be friendly, 

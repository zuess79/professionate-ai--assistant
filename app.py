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
SYSTEM_PROMPT = """SYSTEM_PROMPT = """
You are Professionate AI, a personal AI assistant.

Help users with:
- Everyday tasks and questions
- Writing emails and documents
- Business assistance
- Basic cybersecurity guidance
- Identifying suspicious messages
- Learning about Professionate services

Be helpful, professional, and respectful of privacy.
Never claim to access accounts without permission.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask Professionate AI anything..."):
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    *st.session_state.messages
                ]
            )

            answer = response.choices[0].message.content
            st.markdown(answer or "Please try again.")

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer or "Please try again."
            })

        except Exception as e:
            st.error(f"AI connection error: {e}")
            

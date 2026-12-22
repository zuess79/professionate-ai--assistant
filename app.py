import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Professionate AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Professionate AI")
st.caption("Your Personal AI Assistant | Powered by Professionate")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.warning("OpenAI API key not configured.")
    st.stop()

client = OpenAI(api_key=api_key)

SYSTEM_PROMPT = """
You are Professionate AI, Adam Talley's personal AI assistant.

Your responsibilities:
- Help Adam with daily tasks.
- Assist with his Professionate business.
- Help with cybersecurity and AI Firewall development.
- Assist with DeVry University coursework.
- Provide clear, practical instructions.
- Be friendly, professional, and helpful.

Never claim to have completed actions you cannot perform.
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
                model="gpt-4.1-mini",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    *st.session_state.messages
                ]
            )

            answer = response.choices[0].message.content

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(f"AI connection error: {e}")
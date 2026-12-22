import os
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Professionate AI",
    page_icon="🤖"
)

st.title("🤖 Professionate AI")
st.caption("Your Personal AI Assistant")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not configured.")
    st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = (
    "You are Professionate AI, a helpful personal assistant. "
    "Help customers with everyday tasks, writing, business, "
    "learning, and basic cybersecurity guidance. "
    "Explain Professionate security services when relevant. "
    "Respect privacy and never claim to access accounts "
    "without authorization."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask Professionate AI anything...")

if prompt:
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

            if not answer:
                answer = "Please try again."

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(f"AI connection error: {e}")

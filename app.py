import os
import io
import hashlib
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Professionate AI",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Mobile-friendly design
st.markdown(
    """
    <style>
    .block-container {
        max-width: 760px;
        padding: 1rem 1rem 5rem;
    }

    h1 {
        font-size: 1.9rem !important;
        color: #2563eb;
    }

    .stButton button {
        width: 100%;
        min-height: 48px;
        border-radius: 12px;
    }

    [data-testid="stChatMessage"] {
        border-radius: 14px;
        padding: 0.75rem;
    }

    @media (max-width: 600px) {
        .block-container {
            padding-left: 0.75rem;
            padding-right: 0.75rem;
        }

        h1 {
            font-size: 1.6rem !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🤖 Professionate AI")
st.caption("Your Personal Assistant. Your Digital Protection.")
st.info("Free AI assistance powered by Professionate.")

# Read Groq key securely
api_key = st.secrets.get(
    "GROQ_API_KEY",
    os.getenv("GROQ_API_KEY")
)

if not api_key:
    st.error("Groq API key not configured.")
    st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = (
    "You are Professionate AI, a helpful personal assistant. "
    "Help users with daily tasks, writing, learning, business, "
    "and basic cybersecurity guidance. "
    "Explain Professionate services when relevant. "
    "Never claim to access accounts without authorization. "
    "Be friendly, clear, and respectful of privacy."
)

# Session history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_audio_hash" not in st.session_state:
    st.session_state.last_audio_hash = None

st.subheader("How can I help you?")

# Quick action buttons
col1, col2 = st.columns(2)

with col1:
    writing = st.button("📝 Writing Help")
    security = st.button("🛡️ Cybersecurity")

with col2:
    business = st.button("💼 Business Help")
    general = st.button("❓ Ask Anything")

# Show previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

st.divider()

# Voice input
st.markdown("### 🎤 Talk to Professionate AI")
st.caption("Tap the microphone, speak, then stop recording.")

audio = st.audio_input(
    "Record your message",
    sample_rate=16000
)

voice_prompt = None

if audio is not None:
    audio_bytes = audio.getvalue()
    audio_hash = hashlib.sha256(audio_bytes).hexdigest()

    if audio_hash != st.session_state.last_audio_hash:
        st.session_state.last_audio_hash = audio_hash

        if len(audio_bytes) > 25 * 1024 * 1024:
            st.error("Recording is too large. Try a shorter message.")
        else:
            try:
                with st.spinner("Understanding your voice..."):
                    audio_file = io.BytesIO(audio_bytes)
                    audio_file.name = "voice.wav"

                    transcript = client.audio.transcriptions.create(
                        model="whisper-large-v3-turbo",
                        file=audio_file
                    )

                    voice_prompt = transcript.text.strip()

            except Exception:
                st.error(
                    "I couldn't understand the recording. "
                    "Please try again."
                )

# Text input
text_prompt = st.chat_input(
    "Or type your message here..."
)

# Choose input
prompt = text_prompt or voice_prompt

if not prompt:
    if writing:
        prompt = "Help me write a professional message."
    elif security:
        prompt = "How can I protect myself from online scams?"
    elif business:
        prompt = "Help me with a small business task."
    elif general:
        prompt = "What can Professionate AI help me with?"

# Process message
if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT
                        },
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

        except Exception:
            st.error(
                "I couldn't connect to the AI service. "
                "Please try again."
            )

st.divider()

with st.expander("🛡️ About Professionate AI Firewall"):
    st.write(
        "Professionate is developing cybersecurity services "
        "for individuals and small businesses."
    )

    st.write(
        "Advanced AI Firewall protection and emergency "
        "cybersecurity assistance are planned separately."
    )

st.caption("© Professionate | AI assistance for everyone")

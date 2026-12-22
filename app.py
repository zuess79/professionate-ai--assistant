import os
import io
import hashlib
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Professionate AI", page_icon="🤖", layout="centered", initial_sidebar_state="collapsed")
st.markdown("""<style>
.block-container {max-width:760px;padding:1rem 1rem 5rem}
h1 {font-size:1.9rem!important;color:#2563eb}
.stButton button {width:100%;min-height:48px;border-radius:12px}
[data-testid="stChatMessage"] {border-radius:14px;padding:.75rem}
@media(max-width:600px){.block-container{padding-left:.75rem;padding-right:.75rem}}
</style>""", unsafe_allow_html=True)

st.title("🤖 Professionate AI")
st.caption("Your Personal Assistant. Your Digital Protection.")
st.info("Free AI assistance powered by Professionate.")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "last_audio_hash" not in st.session_state:
    st.session_state.last_audio_hash = None
if "hacked_help" not in st.session_state:
    st.session_state.hacked_help = False
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

st.divider()
st.subheader("🛡️ Cybersecurity Assistance")
if st.button("🚨 I'VE BEEN HACKED", type="primary", use_container_width=True):
    st.session_state.hacked_help = True

if st.session_state.hacked_help:
    st.error("Emergency cybersecurity guidance")
    st.write("Choose the type of incident for immediate steps. This is guidance, not live monitoring or emergency response.")
    guidance = {
        "Email account": ["From a trusted device, change the password.", "Sign out unfamiliar sessions.", "Enable multifactor authentication.", "Check recovery details and forwarding rules."],
        "Social media": ["Use the platform's official account recovery process.", "Change the password and remove unfamiliar sessions.", "Warn contacts about suspicious messages."],
        "Computer or laptop": ["If an attack is ongoing, disconnect the affected device from the network.", "Secure important accounts from another trusted device.", "Run reputable security software or consult a professional."],
        "Mobile phone": ["Check for unfamiliar apps and install security updates.", "Secure important accounts from a trusted device.", "Contact your carrier if SIM swapping is suspected."],
        "Bank or financial account": ["Call the bank immediately using the number on your card or its official website.", "Report unauthorized transactions and ask to secure the account.", "Change credentials from a trusted device."],
        "Business network": ["Contact your IT/security provider immediately.", "Isolate affected systems when safe and preserve evidence.", "Follow your incident response plan."],
        "Not sure": ["Avoid suspicious links and downloads.", "Check important accounts for unfamiliar activity.", "Use a trusted device to secure accounts and seek qualified assistance."]
    }
    incident = st.selectbox("What might be compromised?", ["Select an option"] + list(guidance))
    if incident != "Select an option":
        st.warning("Never share passwords or verification codes with anyone offering to fix the problem.")
        for i, step in enumerate(guidance[incident], 1):
            st.write(f"{i}. {step}")
        if st.button("🤖 Ask AI for more help"):
            st.session_state.pending_prompt = f"I think my {incident.lower()} is compromised. Give safe, step-by-step recovery guidance without requesting credentials."
            st.session_state.hacked_help = False
            st.rerun()
    if st.button("Close emergency help"):
        st.session_state.hacked_help = False
        st.rerun()

try:
    api_key = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))
except Exception:
    api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("Groq API key not configured. Set GROQ_API_KEY in Streamlit secrets.")
    st.stop()
client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
SYSTEM_PROMPT = """You are Professionate AI, the official AI assistant for Professionate, a business founded by Adam Talley. Help users with writing, learning, business planning, everyday tasks, technology, and basic cybersecurity guidance. Professionate is developing AI Firewall for individuals and small businesses. Distinguish available guidance from planned services. Never claim to access accounts, monitor devices, block threats, or provide live emergency response. Never request passwords or verification codes. Be clear, friendly, professional, and privacy-conscious."""

st.subheader("How can I help you?")
col1, col2 = st.columns(2)
with col1:
    writing = st.button("📝 Writing Help")
    security = st.button("🛡️ Cybersecurity")
with col2:
    business = st.button("💼 Business Help")
    general = st.button("❓ Ask Anything")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

st.divider()
st.markdown("### 🎤 Talk to Professionate AI")
st.caption("Tap the microphone, speak, then stop recording.")
audio = st.audio_input("Record your message", sample_rate=16000)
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
                    transcript = client.audio.transcriptions.create(model="whisper-large-v3-turbo", file=audio_file)
                    voice_prompt = transcript.text.strip()
            except Exception:
                st.error("Voice transcription failed. Please try again.")

text_prompt = st.chat_input("Or type your message here...")
prompt = text_prompt or voice_prompt or st.session_state.pending_prompt
st.session_state.pending_prompt = None
if not prompt:
    if writing:
        prompt = "Help me write a professional message."
    elif security:
        prompt = "How can I protect myself from online scams?"
    elif business:
        prompt = "Help me with a small business task."
    elif general:
        prompt = "What can Professionate AI help me with?"

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[{"role": "system", "content": SYSTEM_PROMPT}, *st.session_state.messages]
                )
            answer = response.choices[0].message.content or "Please try again."
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception:
            st.error("I couldn't connect to the AI service. Please try again.")

st.divider()
with st.expander("🛡️ About Professionate AI Firewall"):
    st.write("Professionate is developing cybersecurity services for individuals and small businesses. Advanced threat protection and live emergency response are planned, not currently available in this app.")
st.caption("© Professionate | AI assistance for everyone")

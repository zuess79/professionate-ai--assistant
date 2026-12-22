import os
import io
import hashlib
import streamlit as st
from openai import OpenAI

# ==========================================
# PROFESSIONATE AI
# ==========================================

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

# ==========================================
# HEADER
# ==========================================

st.title("🤖 Professionate AI")
st.caption("Your Personal Assistant. Your Digital Protection.")
st.info("Free AI assistance powered by

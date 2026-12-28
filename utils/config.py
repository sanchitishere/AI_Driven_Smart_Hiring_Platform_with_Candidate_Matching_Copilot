"""Server-side settings for Streamlit Community Cloud and local development."""
import os

import streamlit as st


def setting(name, default=""):
    value = os.environ.get(name)
    if value is None:
        try:
            value = st.secrets.get(name, default)
        except FileNotFoundError:
            value = default
    return value.strip() if isinstance(value, str) else ""


def provider():
    default = "groq" if setting("GROQ_API_KEY") else "ollama"
    return setting("AI_PROVIDER", default).lower()

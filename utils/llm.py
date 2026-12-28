import groq
import requests
import streamlit as st

from utils.config import provider, setting

OLLAMA_HOST = "http://127.0.0.1:11434"
DEFAULT_LLAMA_MODEL = "llama3.2"


def call_llama(messages, model=None, temperature=0.3, top_p=0.9, timeout=120):
    """Return (text, error) without silently sending local prompts to a cloud service."""
    backend = provider()
    if backend == "groq":
        key = setting("GROQ_API_KEY")
        if not key:
            return None, "Add GROQ_API_KEY to the app secrets to enable Groq."
        try:
            with groq.Groq(api_key=key, timeout=timeout, max_retries=1) as client:
                result = client.chat.completions.create(
                    model=model or setting("GROQ_MODEL", "llama-3.1-8b-instant"),
                    messages=messages, temperature=temperature, top_p=top_p,
                )
                content = (result.choices[0].message.content or "").strip() if result.choices else ""
        except groq.AuthenticationError:
            return None, "Groq rejected the API key. Check the app secrets."
        except groq.RateLimitError:
            return None, "Groq usage limit reached. Please try again later."
        except groq.APIError:
            return None, "Groq request failed. Check the model and prompt length or retry later."
    elif backend == "ollama":
        model = model or st.session_state.get("llama_model", DEFAULT_LLAMA_MODEL)
        try:
            resp = requests.post(
                f"{OLLAMA_HOST}/api/chat",
                json={"model": model, "messages": messages, "stream": False,
                      "options": {"temperature": temperature, "top_p": top_p}},
                timeout=timeout,
            )
            resp.raise_for_status()
            content = (resp.json().get("message", {}).get("content") or "").strip()
        except (requests.RequestException, ValueError, AttributeError):
            return None, "Ollama failed. Check the local server and model, or configure Groq."
    else:
        return None, "Set AI_PROVIDER to groq or ollama."
    return (content, None) if content else (None, "The AI provider returned an empty response.")

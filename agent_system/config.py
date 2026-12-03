import os
from dotenv import load_dotenv

load_dotenv()

def get_google_api_key():
    key = os.getenv("GOOGLE_API_KEY")
    if key:
        return key
    try:
        import streamlit as st
        return st.secrets.get("GOOGLE_API_KEY", None)
    except Exception:
        return None

GOOGLE_API_KEY = get_google_api_key()
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-2.5-flash")

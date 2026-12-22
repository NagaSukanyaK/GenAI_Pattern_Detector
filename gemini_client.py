
import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env (local development)
load_dotenv()

# Get API key from Streamlit Secrets or local .env file
API_KEY = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Add it to your .env file "
        "or configure it in Streamlit Cloud Secrets."
    )

# Configure Gemini API
genai.configure(api_key=API_KEY)


def get_model():
    return genai.GenerativeModel("gemini-3.6-flash")

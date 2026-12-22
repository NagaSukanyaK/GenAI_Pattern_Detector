# recommender.py
import google.generativeai as genai

import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(
    "gemini-3.5-flash-lite"
)

def recommend_pattern(code):

    prompt = f"""
    Analyze this Java code.

    First identify the current design pattern.

    Then recommend a better design pattern if applicable.

    Return ONLY in this format:

    Current Pattern:
    Recommended Pattern:
    Reason:

    If the current pattern is already suitable,
    return "No Change Needed".

    Code:
    {code}
    """

    response = model.generate_content(prompt)

    return response.text
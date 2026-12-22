import google.generativeai as genai

import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(
    "gemini-3.5-flash-lite"
)

def analyze_code(code):

    prompt = f"""
    Analyze this code.

    Give:

    1. Design Pattern
    2. Code Quality Score
    3. Improvements
    4. Recommended Pattern

    Code:

    {code}
    """

    response = model.generate_content(
        prompt
    )

    return response.text
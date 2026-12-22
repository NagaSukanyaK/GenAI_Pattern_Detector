# evaluator.py
# import google.generativeai as genai

# genai.configure(
#     api_key="AIzaSyA24g1BSLWtgZ_6jYCzkgd7_pANfUZLfXs"
# )

# model = genai.GenerativeModel(
#     "gemini-2.5-flash"
# )

# def evaluate_code(code):

#     prompt = f"""
#     Evaluate this Java code.

#     Return ONLY in this format:

#     Quality Score:
#     Strengths:
#     Weaknesses:

#     Code:
#     {code}
#     """

#     response = model.generate_content(prompt)

#     return response.text
import google.generativeai as genai

import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(
    "gemini-3.5-flash-lite"
)

def evaluate_code(code):

    prompt = f"""
    Analyze the following Java code.

    Evaluate:

    1. Code Quality (0-100)
    2. Design Quality (0-100)
    3. OOP Usage (0-100)
    4. Maintainability (0-100)

    Also provide:

    Strengths:
    Weaknesses:

    Return ONLY in this format:

    Code Quality:
    Design Quality:
    OOP Usage:
    Maintainability:

    Strengths:
    - point1
    - point2

    Weaknesses:
    - point1
    - point2

    Code:
    {code}
    """

    response = model.generate_content(prompt)

    return response.text
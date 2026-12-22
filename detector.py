# def detect_pattern(code):

#     code = code.lower()

#     # Singleton
#     if (
#         "private static" in code
#         and "getinstance" in code
#     ):
#         return (
#             "Singleton Pattern",
#             95,
#             "Private static instance and getInstance() method detected."
#         )

#     # Factory
#     elif (
#         "create" in code
#         or "factory" in code
#     ):
#         return (
#             "Factory Pattern",
#             90,
#             "Object creation logic detected."
#         )

#     # Observer
#     elif (
#         "notify" in code
#         or "observer" in code
#         or "update(" in code
#     ):
#         return (
#             "Observer Pattern",
#             88,
#             "Notification/update mechanism detected."
#         )

#     # Strategy
#     elif (
#         "strategy" in code
#         or "execute(" in code
#     ):
#         return (
#             "Strategy Pattern",
#             86,
#             "Behavior abstraction detected."
#         )

#     # Visitor
#     elif (
#         "accept(" in code
#         and "visitor" in code
#     ):
#         return (
#             "Visitor Pattern",
#             92,
#             "Accept-Visitor structure detected."
#         )

#     return (
#         "Unknown Pattern",
#         60,
#         "Pattern not confidently identified."
#     )


# detector.py

# import google.generativeai as genai

# genai.configure(api_key="AIzaSyA24g1BSLWtgZ_6jYCzkgd7_pANfUZLfXs")

# model = genai.GenerativeModel("gemini-2.5-flash")

# def detect_pattern(code):

#     prompt = f"""
#     Detect design pattern in this Java code.

#     Return ONLY:
#     - Pattern Name
#     - Confidence %
#     - Reason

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

def detect_pattern(code):

    prompt = f"""
    Analyze this Java code.

    Return ONLY in this format:

    Pattern:
    Confidence:
    Reason:

    Code:
    {code}
    """

    response = model.generate_content(prompt)

    return response.text

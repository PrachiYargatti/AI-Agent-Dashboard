"""Print the Gemini models available to your API key.

Run from the backend folder:  python -m scripts.list_gemini_models
Useful when a "model not found" error appears after changing GEMINI_MODEL.
"""

import google.generativeai as genai

from app import config

genai.configure(api_key=config.GEMINI_API_KEY)

for model in genai.list_models():
    print(model.name)

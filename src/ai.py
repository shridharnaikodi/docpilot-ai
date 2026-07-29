import google.generativeai as genai

from src.config import GEMINI_API_KEY
from src.prompts import SUMMARY_PROMPT

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-3.5-flash")
def summarize_document(text):
    prompt = SUMMARY_PROMPT.format(text=text)

    response = model.generate_content(prompt)

    return response.text

import google.generativeai as genai
from app.core.config import get_settings
import logging

settings = get_settings()

genai.configure(api_key=settings.GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

async def generate_answer(system_instruction: str, context: str, user_question: str) -> str:
    try:
        prompt = f"""
{system_instruction}

Context:
{context}

User Question: {user_question}

Answer:
"""
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        logging.error(f"Gemini Generation Error: {e}")
        return "I apologize, but I encountered an error generating the response."

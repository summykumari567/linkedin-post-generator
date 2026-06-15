import google.generativeai as genai
from src.prompts import get_prompt

genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

def generate_post(topic, tone):

    prompt = get_prompt(
        topic,
        tone
    )

    response = model.generate_content(
        prompt
    )

    return response.text
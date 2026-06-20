import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # Loads variables from .env file

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def ask_ai(prompt):
    """
    Sends the user's question to Gemini AI and returns the response.
    """
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )
        return response.text.strip()

    except Exception as e:
        return f"AI error: {str(e)}"
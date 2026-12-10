import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

if not api_key:
    sys.exit("API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model=model,
        contents="सरकारी योजना म्हणजे काय? सोप्या मराठी भाषेत सांगा."
    )

    print("\nJanSetu AI Response:\n")
    print(response.text)

except errors.APIError as e:
    print(f"API error {e.code}: {e.message}")
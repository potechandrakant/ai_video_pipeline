import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extract_entities(script):
    prompt = f"""
Extract the most important real-world people,
organizations, or technologies mentioned
in this text.

Return ONLY a comma separated list.
No explanation.

Text:
{script}
"""

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )

    result = response.text.strip()
    entities = [e.strip() for e in result.split(",") if e.strip()]

    return entities


import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_script(topic):
    prompt = f"""
Write a 60-90 second YouTube documentary narration about "{topic}".

Important:
- Output ONLY the narration text.
- Do NOT include any explanations.
- Do NOT include introductions like "Here is your script".
- Do NOT include headings or formatting.
- Do NOT include bullet points.
- Do NOT include emojis.
- Do NOT mention that this is a script.
- Do NOT add any notes or comments.

Tone:
- Natural and conversational
- Cinematic and engaging
- Emotional hook at the beginning
- Strong closing line at the end

Write it exactly as a professional narrator would speak in a YouTube video.
"""

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )

    return response.text.strip()

import requests
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_image_query(topic):
    prompt = f"""
Generate a short 3-5 word stock photo search query
for this topic:

{topic}

Only return the search phrase.
"""

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )

    return response.text.strip()


def fetch_images(topic, num_images=5):
    if not os.path.exists("assets"):
        os.makedirs("assets")

    headers = {"Authorization": PEXELS_API_KEY}

    query = generate_image_query(topic)
    print("Image Search Query:", query)

    url = f"https://api.pexels.com/v1/search?query={query}&per_page={num_images}"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return []

    data = response.json()
    photos = data.get("photos", [])

    image_paths = []

    for i, photo in enumerate(photos):
        img_url = photo["src"]["large"]
        img_data = requests.get(img_url).content

        file_path = f"assets/image_{i}.jpg"

        with open(file_path, "wb") as f:
            f.write(img_data)

        image_paths.append(file_path)

    return image_paths

import requests
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_visual_query(scene):
    prompt = f"""
Generate a short 3-5 word stock video search query
based on this scene:

{scene}

Only return the search phrase.
No explanation.
"""

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )

    return response.text.strip()


def fetch_videos_for_scenes(scenes):
    if not os.path.exists("assets"):
        os.makedirs("assets")

    headers = {"Authorization": PEXELS_API_KEY}
    video_paths = []

    for i, scene in enumerate(scenes):
        try:
            query = generate_visual_query(scene)
            print("Video Search Query:", query)

            url = f"https://api.pexels.com/videos/search?query={query}&per_page=1"

            response = requests.get(url, headers=headers)
            data = response.json()

            videos = data.get("videos", [])

            if not videos:
                continue

            video_files = videos[0].get("video_files", [])

            safe_video_url = None

            for vf in video_files:
                if vf.get("file_type") == "video/mp4":
                    safe_video_url = vf["link"]
                    break

            if not safe_video_url:
                continue

            video_data = requests.get(safe_video_url).content
            file_path = f"assets/scene_{i}.mp4"

            with open(file_path, "wb") as f:
                f.write(video_data)

            video_paths.append(file_path)

        except Exception:
            continue

    return video_paths

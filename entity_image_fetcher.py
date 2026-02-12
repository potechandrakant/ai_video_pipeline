import requests
import os


def fetch_entity_images(entities):
    if not os.path.exists("assets"):
        os.makedirs("assets")

    image_paths = []

    for entity in entities:
        try:
            # Wikipedia API for page summary
            url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{entity.replace(' ', '_')}"
            response = requests.get(url, timeout=10)

            if response.status_code != 200:
                continue

            data = response.json()

            # Check if thumbnail exists
            thumbnail = data.get("thumbnail")

            if not thumbnail:
                continue

            image_url = thumbnail.get("source")

            if not image_url:
                continue

            # Only accept jpg/png
            if not image_url.lower().endswith((".jpg", ".jpeg", ".png")):
                continue

            filename = entity.replace(" ", "_") + ".jpg"
            path = f"assets/{filename}"

            img_data = requests.get(image_url, timeout=10).content

            with open(path, "wb") as f:
                f.write(img_data)

            image_paths.append(path)

        except Exception:
            continue

    return image_paths

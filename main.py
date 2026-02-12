import os
import shutil
from script_generator import generate_script
from voice_generator import create_voice
from image_fetcher import fetch_images
from video_creator import create_video
from video_fetcher import fetch_videos_for_scenes
from entity_extractor import extract_entities
from entity_image_fetcher import fetch_entity_images


def clean_folder(folder):
    if os.path.exists(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)


def split_into_scenes(script, parts=4):
    """
    Automatically split narration into equal scene chunks
    if no [SCENE] markers exist.
    """
    sentences = script.split(". ")
    chunk_size = max(1, len(sentences) // parts)

    scenes = []
    for i in range(0, len(sentences), chunk_size):
        scene = ". ".join(sentences[i:i + chunk_size])
        scenes.append(scene)

    return scenes


def run_pipeline(topic):
    print("\n--- AI VIDEO GENERATION STARTED ---\n")

    clean_folder("assets")
    clean_folder("output")

    # Generate Script
    print("Generating Script...")
    script = generate_script(topic)

    with open("output/script.txt", "w", encoding="utf-8") as f:
        f.write(script)

    # Extract Important Entities
    print("Extracting Important Entities...")
    entities = extract_entities(script)

    print("Fetching Entity Images...")
    entity_images = fetch_entity_images(entities)

    # Generate Voice
    print("Generating Voice...")
    audio_path = create_voice(script)

    #  Auto Split Script Into Scenes
    print("Splitting Script Automatically...")
    scenes = split_into_scenes(script)

    # Fetch Scene-Based Videos
    print("Fetching Scene-Based Videos...")
    visuals = fetch_videos_for_scenes(scenes)

    # Proper fallback
    if visuals:
        print("No scene videos found → Using topic images")
        visuals = fetch_images(scenes)

    if not visuals:
        print("No topic images found → Using generic visuals")
        visuals = fetch_images("technology background")

    #  Merge entity images
    if entity_images:
        print(" Adding Entity Images into Timeline...")
        visuals.extend(entity_images)

    if not visuals:
        raise Exception("No visuals generated.")

    # Create Final Video
    print(" Creating Final Video...")
    video_path = create_video(visuals, audio_path)

    print("\nVIDEO CREATED SUCCESSFULLY!")
    print(f"Output: {video_path}")
    print("\n--- PIPELINE COMPLETED ---\n")


if __name__ == "__main__":
    topic = input("Enter video topic: ")
    run_pipeline(topic)

import edge_tts
import asyncio
import os

async def generate_voice_async(script, output_file):
    communicate = edge_tts.Communicate(script, "en-US-AriaNeural")
    await communicate.save(output_file)

def create_voice(script):
    output_path = "output/voice.mp3"

    if not os.path.exists("output"):
        os.makedirs("output")

    asyncio.run(generate_voice_async(script, output_path))

    return output_path

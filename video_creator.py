from moviepy import (
    VideoFileClip,
    ImageClip,
    AudioFileClip,
    concatenate_videoclips
)

def make_even(x):
    return x if x % 2 == 0 else x - 1


def create_video(visuals, audio_path):
    if not visuals:
        raise Exception("No visuals found!")

    audio = AudioFileClip(audio_path)
    audio_duration = audio.duration

    clips = []
    duration_per_clip = audio_duration / len(visuals)

    for file in visuals:

        if file.endswith(".mp4"):
            clip = VideoFileClip(file)
            clip = clip.without_audio()

            if clip.duration > duration_per_clip:
                clip = clip.subclipped(0, duration_per_clip)

        else:
            clip = ImageClip(file).with_duration(duration_per_clip)

        # Resize to max width 1280
        clip = clip.resized(width=1280)

        # FORCE EVEN DIMENSIONS
        w, h = clip.size
        clip = clip.resized((make_even(w), make_even(h)))

        clip = clip.with_fps(24)

        clips.append(clip)

    final_video = concatenate_videoclips(clips, method="compose")
    final_video = final_video.with_audio(audio)

    output_file = "output/final_video.mp4"

    final_video.write_videofile(
        output_file,
        fps=24,
        codec="libx264",
        audio_codec="aac",
        preset="medium",
        ffmpeg_params=["-pix_fmt", "yuv420p"]
    )

    return output_file

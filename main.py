from script_generator import generate_script
from scene_generator import generate_scenes
from prompt_generator import generate_image_prompts
from image_generator import generate_images
from voice_generator import generate_voice
from video_creator import create_video, verify_ffmpeg
import os


def run_pipeline():
    print("===== AI Video Pipeline Started =====\n")

    # Verify FFmpeg is installed
    if not verify_ffmpeg():
        print("❌ FFmpeg not found. Please install FFmpeg to create videos.")
        print("   Download from: https://ffmpeg.org/download.html")
        return

    # Step 1: Script
    print("[1/7] Generating script...\n")
    script = generate_script()

    if not script:
        print("❌ Script generation failed. Stopping pipeline.")
        return

    print("\n📄 SCRIPT:\n")
    print(script)

    # Step 2: Scenes
    print("\n[2/7] Generating scenes...\n")
    scenes = generate_scenes(script)

    if not scenes:
        print("❌ Scene generation failed. Stopping pipeline.")
        return

    print("\n🎬 SCENES:\n")
    print(scenes)

    # Step 3: Image Prompts
    print("\n[3/7] Generating image prompts...\n")
    prompts = generate_image_prompts(scenes)

    if not prompts:
        print("❌ Image prompt generation failed. Skipping image step.")
        return

    print("\n🖼️ IMAGE PROMPTS:\n")
    print(prompts)

    # Step 4: Images
    print("\n[4/7] Generating images...\n")
    generate_images(prompts)

    if not os.path.exists("images") or len(os.listdir("images")) == 0:
        print("❌ No images generated. Stopping pipeline.")
        return

    print(f"✓ {len(os.listdir('images'))} images saved")

    # Step 5: Voice Generation
    print("\n[5/7] Generating voice...\n")
    audio_file = generate_voice(script)

    if not audio_file:
        print("❌ Voice generation failed. Stopping pipeline.")
        return

    # Step 6: Video Creation
    print("\n[6/7] Creating video...\n")
    video_file = create_video(
        images_dir="images",
        audio_file=audio_file,
        output_file="final_video.mp4"
    )

    if not video_file:
        print("❌ Video creation failed.")
        return

    # Step 7: Summary
    print("\n[7/7] Pipeline Summary\n")
    print("=" * 50)
    print("✓ Script generated")
    print("✓ Scenes created")
    print("✓ Image prompts ready")
    print("✓ Images generated")
    print("✓ Voice generated")
    print(f"✓ Video created: {video_file}")
    print("=" * 50)
    print("\n🎉 ===== Pipeline Completed Successfully! =====")
    print(f"\n📁 Final video: {os.path.abspath(video_file)}")


if __name__ == "__main__":
    run_pipeline()
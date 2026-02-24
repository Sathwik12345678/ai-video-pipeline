import subprocess
import os
from pathlib import Path


def create_video(images_dir="images", audio_file="audio/voice.mp3", output_file="final_video.mp4"):
    """
    Create video from images + audio using FFmpeg.
    
    Process:
    1. Sort images numerically (img1.png, img2.png, etc.)
    2. Display each image for calculated duration
    3. Overlay audio track
    4. Output as MP4
    """
    
    try:
        # Get all images and sort them
        image_files = sorted(
            [f for f in os.listdir(images_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))],
            key=lambda x: int(''.join(filter(str.isdigit, x)) or 0)
        )
        
        if not image_files:
            print("❌ No images found in", images_dir)
            return None
        
        if not os.path.exists(audio_file):
            print(f"❌ Audio file not found: {audio_file}")
            return None
        
        print(f"\n🎬 Creating video...")
        print(f"   Images: {len(image_files)}")
        print(f"   Audio: {audio_file}")
        
        # Get audio duration to calculate image display time
        duration_cmd = [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1:noprint_wrappers=1",
            audio_file
        ]
        
        try:
            duration_output = subprocess.run(duration_cmd, capture_output=True, text=True, timeout=10)
            audio_duration = float(duration_output.stdout.strip())
        except:
            print("   ⚠ Could not get audio duration, using default 25s")
            audio_duration = 25
        
        # Calculate duration per image
        image_duration = audio_duration / len(image_files)
        
        print(f"   Audio duration: {audio_duration:.1f}s")
        print(f"   Duration per image: {image_duration:.2f}s")
        
        # Build FFmpeg concat file
        concat_file = "concat_list.txt"
        with open(concat_file, "w") as f:
            for img in image_files:
                img_path = os.path.join(images_dir, img)
                f.write(f"file '{img_path}'\n")
                f.write(f"duration {image_duration}\n")
        
        # FFmpeg command to create video
        ffmpeg_cmd = [
            "ffmpeg",
            "-y",  # Overwrite output file
            "-f", "concat",
            "-safe", "0",
            "-i", concat_file,
            "-i", audio_file,
            "-c:v", "libx264",  # H.264 codec
            "-c:a", "aac",      # AAC audio codec
            "-pix_fmt", "yuv420p",  # Compatibility
            "-preset", "medium",  # Encoding speed/quality balance
            "-crf", "23",  # Quality (lower = better, 23 is good default)
            "-shortest",  # Stop at shortest stream
            output_file
        ]
        
        print(f"   Running FFmpeg...")
        result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True, timeout=120)
        
        if result.returncode == 0:
            if os.path.exists(output_file):
                file_size = os.path.getsize(output_file) / (1024 * 1024)  # MB
                print(f"\n✓ Video created: {output_file} ({file_size:.1f} MB)")
                return output_file
            else:
                print(f"❌ Video file not created")
                return None
        else:
            print(f"❌ FFmpeg error: {result.stderr}")
            return None
            
    except Exception as e:
        print(f"❌ Error creating video: {e}")
        import traceback
        traceback.print_exc()
        return None
    finally:
        # Cleanup concat file
        if os.path.exists("concat_list.txt"):
            os.remove("concat_list.txt")


def verify_ffmpeg():
    """Check if FFmpeg is installed"""
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, timeout=5)
        return True
    except:
        return False

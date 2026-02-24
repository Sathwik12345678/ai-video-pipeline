from gtts import gTTS
import os


def generate_voice(script, output_file="audio/voice.mp3"):
    """
    Convert script text to speech audio.
    Uses Google Text-to-Speech (gTTS) - free and reliable
    """
    
    if not os.path.exists("audio"):
        os.makedirs("audio")
    
    try:
        print("Generating voice from script...")
        
        # Clean up script - remove unnecessary characters
        clean_script = script.strip()
        
        # Create gTTS object
        tts = gTTS(text=clean_script, lang='en', slow=False)
        
        # Save audio file
        tts.save(output_file)
        
        print(f"✓ Voice generated: {output_file}")
        return output_file
        
    except Exception as e:
        print(f"❌ Error generating voice: {e}")
        return None

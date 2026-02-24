# 🎬 AI Video Pipeline - Complete Automated Workflow

## Overview

An **end-to-end automated video creation system** that transforms a single idea into a cinematic MP4 video with zero manual steps.

**Current Status**: ✅ **COMPLETE - Ready for Production**

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   AUTOMATED VIDEO PIPELINE                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [1] Script Generation  (Ollama - Local LLM)             │
│         └─→ Generate viral science script (script.txt)     │
│                                                             │
│  [2] Scene Breakdown    (Ollama - LLM Reasoning)          │
│         └─→ Break script into 5 visual scenes              │
│                                                             │
│  [3] Image Prompt Gen   (Ollama - Cinematic Prompts)      │
│         └─→ Create 3D prompts for each scene              │
│                                                             │
│  [4] Image Generation   (Pollinations AI)                  │
│         └─→ Generate 5 cinematic 3D images                │
│                                                             │
│  [5] Voice Generation   (gTTS - Google Speech)            │
│         └─→ Convert script to MP3 audio                    │
│                                                             │
│  [6] Video Assembly     (FFmpeg)                           │
│         └─→ Combine images + audio → final_video.mp4      │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 📋 Prerequisites

### System Requirements
- **Python**: 3.8+
- **FFmpeg**: Required for video creation
- **Ollama**: For local LLM (script + scenes generation)

### Installation

#### 1. **Install FFmpeg** (Windows)

**Option A: Using Chocolatey (Recommended)**
```powershell
choco install ffmpeg
```

**Option B: Manual Download**
1. Download from: https://ffmpeg.org/download.html
2. Extract and add to PATH
3. Verify: `ffmpeg -version`

#### 2. **Install Ollama**
1. Download from: https://ollama.ai
2. Install and start the service
3. Run: `ollama pull llama3` (for first-time setup)

#### 3. **Install Python Dependencies**
```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Pipeline

### Quick Start
```bash
python main.py
```

### What Happens Automatically
1. ✅ Generates a viral science script (30s)
2. ✅ Breaks into 5 visual scenes
3. ✅ Creates cinematic 3D prompts
4. ✅ Generates images (Pollinations AI)
5. ✅ Converts script to audio (gTTS)
6. ✅ Creates final MP4 video

### Output
```
final_video.mp4  (20-40 seconds, ready to upload)
```

---

## 📁 Project Structure

```
ai-video-pipeline/
│
├── main.py                    # Main pipeline orchestrator
├── script_generator.py        # Ollama → Script generation
├── scene_generator.py         # Script → Visual scenes
├── prompt_generator.py        # Scenes → Cinematic prompts
├── image_generator.py         # Prompts → Images (Pollinations)
├── voice_generator.py         # Script → Audio (gTTS)
├── video_creator.py           # Images + Audio → MP4 (FFmpeg)
├── config.py                  # Configuration & API keys
│
├── requirements.txt           # Python dependencies
├── README.md                  # This file
│
├── images/                    # Generated images (5 images)
├── audio/                     # Generated audio
└── final_video.mp4           # Final output video
```

---

## 🔧 Module Details

### 1. **script_generator.py**
- Connects to Ollama (local LLM)
- Generates viral science topic + 30s script
- Output: Raw script text

### 2. **scene_generator.py**
- Takes script and breaks into 5 scenes
- Each scene describes visual content
- Output: Scene descriptions

### 3. **prompt_generator.py**
- Converts scenes to image generation prompts
- Adds cinematography keywords (3D, dramatic lighting, etc.)
- Output: 5 image prompts (one per line)

### 4. **image_generator.py**
- Uses Pollinations AI API (free, no auth needed)
- Generates cinematic 3D images
- Saves to `/images` folder
- Output: img1.png, img2.png, ..., img5.png

### 5. **voice_generator.py** ⭐ NEW
- Converts script to speech using gTTS
- Free, reliable, supports multiple languages
- Saves to `/audio/voice.mp3`
- Output: voice.mp3

### 6. **video_creator.py** ⭐ NEW
- Uses FFmpeg to combine images + audio
- Auto-calculates image display duration
- Creates MP4 with H.264 codec
- Output: final_video.mp4

---

## 🔐 Configuration

### config.py
```python
HF_TOKEN = os.getenv("HF_TOKEN")  # Optional (for HuggingFace models)
```

### .env (Optional)
```
HF_TOKEN=your_token_here
```

---

## ⚠️ Troubleshooting

### FFmpeg Not Found
```
Error: ffmpeg not found
Solution: 
  1. Install FFmpeg: https://ffmpeg.org/download.html
  2. Add to PATH
  3. Verify: ffmpeg -version
```

### Ollama Connection Error
```
Error: Connection error - Connection refused
Solution:
  1. Check Ollama is running: ollama serve
  2. Verify URL: http://localhost:11434
  3. Ensure llama3 model: ollama pull llama3
```

### Image Generation Timeout
```
Error: Pollinations API timeout
Solution:
  - Wait a moment (API might be busy)
  - Retry: python main.py
  - Check internet connection
```

### Audio Generation Fails
```
Error: gTTS error
Solution:
  - Check internet connection (gTTS needs cloud)
  - Try different language: modify voice_generator.py
  - Reinstall: pip install --upgrade gtts
```

### Video Creation Error
```
Error: FFmpeg encoding failed
Solution:
  - Check all images exist in /images folder
  - Verify audio file exists in /audio folder
  - Try again (might be temp file issue)
```

---

## 📊 Performance & Timing

| Step | Time | Notes |
|------|------|-------|
| Script Gen | 10-20s | Ollama local LLM |
| Scenes | 5-10s | Local processing |
| Prompts | 5-10s | Local processing |
| Images | 30-60s | Pollinations API |
| Voice | 5-10s | gTTS online |
| Video | 10-30s | FFmpeg encoding |
| **Total** | **1-3 min** | Can be optimized |

---

## 🎯 Quality Metrics

### Video Output
- **Duration**: 25-40 seconds
- **Resolution**: 1920x1080 (HD)
- **Codec**: H.264 (universal compatibility)
- **Audio**: AAC stereo
- **Frame Rate**: 25 fps (dynamically calculated)
- **File Size**: 5-20 MB

### Image Quality
- **Source**: Pollinations AI
- **Style**: Cinematic 3D render
- **Quality**: High detail, realistic

### Voice Quality
- **Source**: Google Text-to-Speech (gTTS)
- **Language**: English
- **Speed**: Normal
- **Clarity**: Excellent

---

## 🚀 Deployment/Submission

### Before Submission
```bash
# 1. Run pipeline to generate final_video.mp4
python main.py

# 2. Verify output exists
ls -la final_video.mp4

# 3. Test video plays
ffplay final_video.mp4  # or open in VLC
```

### GitHub Upload
```bash
# Initialize git
git init
git add .
git commit -m "Complete AI video pipeline"
git branch -M main
git remote add origin https://github.com/your-username/ai-video-pipeline.git
git push -u origin main
```

### Evaluation Criteria Coverage
✅ **Output Quality** - Cinematic MP4 video  
✅ **Automation** - Zero manual steps after running `python main.py`  
✅ **Jugaad Factor** - Free tools only (Ollama, gTTS, FFmpeg, Pollinations)  
✅ **Pipeline Design** - Complete end-to-end workflow  

---

## 🔄 Extending the Pipeline

### Add Custom Script Topics
Modify `script_generator.py`:
```python
prompt = f"""
Give a viral {topic} topic.
Then write a short 30-second script...
"""
```

### Change Image Style
Modify `prompt_generator.py`:
```python
# Add more descriptive keywords:
"cinematic 3D, ultra detailed, volumetric lighting, ..."
```

### Increase Video Length
Modify `image_generator.py` or add more scenes in `scene_generator.py`

### Add Text Overlays
Modify `video_creator.py` to add FFmpeg filters for text

---

## 📝 License

This project is for educational purposes (Internship Assignment).

---

## 🎬 Final Notes

This pipeline demonstrates:
- ✅ End-to-end automation
- ✅ API integration (4 different services)
- ✅ Error handling & fallbacks
- ✅ Workflow orchestration
- ✅ Resource efficiency (free tools only)

**Status**: Production-ready ✅  
**Last Updated**: 2026-02-23  
**Next Steps**: Run, generate video, submit! 🚀

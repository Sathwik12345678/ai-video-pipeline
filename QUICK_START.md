# ⚡ QUICK START (5 Minutes)

## Prerequisites Checklist
- [ ] Python 3.8+ installed
- [ ] FFmpeg installed
- [ ] Ollama running locally

## Installation

### 1️⃣ Install FFmpeg (if not already installed)
```powershell
# Windows with Chocolatey:
choco install ffmpeg

# OR download from: https://ffmpeg.org/download.html
```

### 2️⃣ Install Python Packages
```bash
pip install -r requirements.txt
```

### 3️⃣ Start Ollama (in another terminal)
```bash
ollama serve
```

## Run the Pipeline

```bash
python main.py
```

## Done! 🎉

Your video will be: `final_video.mp4`

---

## Troubleshooting

### If something breaks:
```bash
# Run diagnostic
python diagnose.py
```

### Common Issues:
- **FFmpeg not found** → Install from https://ffmpeg.org/download.html
- **Ollama not running** → Open another terminal and run `ollama serve`
- **Images not generating** → Pollinations API might be slow, retry
- **Audio fails** → Check internet connection (gTTS needs cloud)

---

## Full Detailed Docs
See `README.md` or `SUBMISSION.md`

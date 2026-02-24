@echo off
REM ==========================================
REM AI Video Pipeline - Setup Script
REM ==========================================

echo.
echo ╔════════════════════════════════════════╗
echo ║  AI VIDEO PIPELINE - SETUP             ║
echo ╚════════════════════════════════════════╝
echo.

REM Check Python
echo [1/4] Checking Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.8+
    pause
    exit /b 1
)
echo ✓ Python found

REM Check FFmpeg
echo [2/4] Checking FFmpeg...
ffmpeg -version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠ FFmpeg not found
    echo.
    echo To install FFmpeg:
    echo   Option A: choco install ffmpeg
    echo   Option B: Download from https://ffmpeg.org/download.html
    echo.
    set /p continue="Continue anyway? (y/n): "
    if /i not "!continue!"=="y" exit /b 1
) else (
    echo ✓ FFmpeg found
)

REM Install Python packages
echo [3/4] Installing Python packages...
pip install -r requirements.txt >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Failed to install packages
    pip install -r requirements.txt
    pause
    exit /b 1
)
echo ✓ Packages installed

REM Check Ollama
echo [4/4] Checking Ollama...
curl -s http://localhost:11434/api/generate >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠ Ollama not running
    echo.
    echo To start Ollama:
    echo   1. Download from https://ollama.ai
    echo   2. Run: ollama serve
    echo   3. In another terminal: ollama pull llama3
    echo.
) else (
    echo ✓ Ollama is running
)

echo.
echo ╔════════════════════════════════════════╗
echo ║  ✓ SETUP COMPLETE                     ║
echo ╚════════════════════════════════════════╝
echo.
echo Ready to run:
echo   python main.py
echo.
pause

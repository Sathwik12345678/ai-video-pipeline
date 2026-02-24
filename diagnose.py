#!/usr/bin/env python3
"""
Diagnostic tool for AI Video Pipeline
Checks all dependencies and system configuration
"""

import subprocess
import sys
import os


def check_python():
    """Check Python version"""
    print("🐍 Python...")
    version = sys.version.split()[0]
    major, minor = map(int, version.split('.')[:2])
    
    if major >= 3 and minor >= 8:
        print(f"   ✅ Python {version}")
        return True
    else:
        print(f"   ❌ Python {version} (Need 3.8+)")
        return False


def check_ffmpeg():
    """Check FFmpeg installation"""
    print("\n🎬 FFmpeg...")
    try:
        result = subprocess.run(["ffmpeg", "-version"], capture_output=True, timeout=5)
        if result.returncode == 0:
            version = result.stdout.decode().split('\n')[0]
            print(f"   ✅ {version}")
            return True
    except Exception as e:
        print(f"   ❌ Not found: {e}")
        print("   → Download from https://ffmpeg.org/download.html")
        return False


def check_pip_packages():
    """Check installed pip packages"""
    print("\n📦 Required Packages...")
    
    required = {
        'requests': 'Web requests',
        'gtts': 'Google Text-to-Speech',
        'dotenv': 'Environment variables'
    }
    
    all_ok = True
    for package, description in required.items():
        try:
            __import__(package)
            print(f"   ✅ {package} ({description})")
        except ImportError:
            print(f"   ❌ {package} ({description}) - Missing!")
            all_ok = False
    
    return all_ok


def check_ollama():
    """Check Ollama connection"""
    print("\n🎯 Ollama...")
    try:
        result = subprocess.run(
            ["curl", "-s", "http://localhost:11434/api/generate"],
            capture_output=True,
            timeout=3
        )
        if result.returncode == 0:
            print("   ✅ Connected to http://localhost:11434")
            return True
    except:
        pass
    
    try:
        import requests
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3", "prompt": "test"},
            timeout=3
        )
        if response.status_code in [200, 500]:  # 500 = model not loaded
            print("   ✅ Ollama is running on http://localhost:11434")
            return True
    except:
        pass
    
    print("   ❌ Ollama not responding")
    print("   → Run: ollama serve")
    print("   → Or download from https://ollama.ai")
    return False


def check_directories():
    """Check if required directories exist"""
    print("\n📁 Directories...")
    
    dirs = ['images', 'audio']
    for dir_name in dirs:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
            print(f"   ✅ Created: {dir_name}/")
        else:
            print(f"   ✅ {dir_name}/")


def check_files():
    """Check if all source files exist"""
    print("\n📄 Source Files...")
    
    files = [
        'main.py',
        'script_generator.py',
        'scene_generator.py',
        'prompt_generator.py',
        'image_generator.py',
        'voice_generator.py',
        'video_creator.py',
        'config.py',
        'requirements.txt'
    ]
    
    all_ok = True
    for file in files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} - Missing!")
            all_ok = False
    
    return all_ok


def check_internet():
    """Check internet connectivity"""
    print("\n🌐 Internet...")
    try:
        import requests
        response = requests.get("https://www.google.com", timeout=3)
        if response.status_code == 200:
            print("   ✅ Connected")
            return True
    except:
        print("   ⚠️  Cannot reach google.com (gTTS might fail)")
        return False


def main():
    print("=" * 50)
    print("  AI VIDEO PIPELINE DIAGNOSTIC TOOL")
    print("=" * 50)
    
    checks = [
        ("Python", check_python()),
        ("FFmpeg", check_ffmpeg()),
        ("Pip Packages", check_pip_packages()),
        ("Ollama", check_ollama()),
        ("Directories", check_directories()),
        ("Source Files", check_files()),
        ("Internet", check_internet())
    ]
    
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    
    critical = ["Python", "FFmpeg", "Pip Packages", "Source Files", "Ollama"]
    
    for name, result in checks:
        status = "✅" if result else "❌"
        is_critical = " (CRITICAL)" if name in critical else ""
        print(f"{status} {name}{is_critical}")
    
    all_ok = all(result for _, result in checks)
    
    print("\n" + "=" * 50)
    if all_ok:
        print("✅ Ready to run: python main.py")
    else:
        print("⚠️  Some issues found. See above for details.")
    print("=" * 50)


if __name__ == "__main__":
    main()

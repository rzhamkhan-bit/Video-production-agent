#!/usr/bin/env python3
"""Non-invasive preflight for Documentary Agent. Does not reveal API key values."""
import os
import shutil
import urllib.request
import urllib.error
from pathlib import Path

def check_executable(name):
    return shutil.which(name) is not None

def check_comfyui():
    url = os.environ.get("COMFYUI_URL", "http://127.0.0.1:8188").rstrip("/")
    try:
        req = urllib.request.Request(url + "/system_stats", method="GET")
        with urllib.request.urlopen(req, timeout=2) as response:
            return response.status == 200
    except Exception:
        return False

def main():
    print("# Documentary Agent capability report")
    for exe in ("ffmpeg", "ffprobe", "python", "blender"):
        print(f"- {exe}: {'available' if check_executable(exe) else 'missing'}")
    print(f"- ComfyUI API: {'available' if check_comfyui() else 'missing/unreachable'}")
    for key in ("IMAGE_PROVIDER_API_KEY", "VIDEO_PROVIDER_API_KEY", "TTS_PROVIDER_API_KEY"):
        print(f"- {key}: {'configured' if os.environ.get(key) else 'not configured'}")
    print("\nNo credentials were displayed. No paid API calls were made.")

if __name__ == "__main__":
    main()

"""
Standalone Executable (.exe) Builder for AgriResilience AI
Uses PyInstaller to compile app.py and all assets into a single Windows .exe tool.
"""

import os
import sys
import subprocess

def build_exe():
    print("========================================================")
    print("📦 Building Standalone Windows .EXE for AgriResilience AI")
    print("========================================================")

    # 1. Install pyinstaller if not present
    try:
        import PyInstaller
    except ImportError:
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller", "Pillow", "requests"])

    # 2. Build executable command
    dist_dir = os.path.abspath("dist")
    build_dir = os.path.abspath("build")

    add_data_sep = ";" if os.name == "nt" else ":"

    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--onedir",
        "--name", "AgriResilienceAI",
        "--add-data", f"templates{add_data_sep}templates",
        "--add-data", f"static{add_data_sep}static",
        "--add-data", f"core{add_data_sep}core",
        "app.py"
    ]

    print(f"\nRunning command: {' '.join(cmd)}\n")
    ret = subprocess.call(cmd)
    if ret == 0:
        print("\n========================================================")
        print("✅ Executable Successfully Created!")
        print(f"📁 Location: {os.path.join(dist_dir, 'AgriResilienceAI', 'AgriResilienceAI.exe')}")
        print("========================================================")
    else:
        print("\n❌ Build failed. Please check the logs above.")

if __name__ == "__main__":
    build_exe()

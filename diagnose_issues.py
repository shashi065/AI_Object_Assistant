#!/usr/bin/env python3
"""Diagnose voice and detection issues."""

import speech_recognition as sr
import pyaudio
import os
import sys

from console_encoding import configure_utf8_output


configure_utf8_output()

try:
    import vosk
    VOSK_AVAILABLE = True
except ImportError:
    vosk = None
    VOSK_AVAILABLE = False

print("=" * 70)
print("Diagnosing Voice & Detection Issues")
print("=" * 70)

# Test 1: Vosk model
print("\n[1/4] Checking Vosk model...")
if not VOSK_AVAILABLE:
    print("[WARN] Vosk package is not installed; offline Vosk speech recognition is optional.")
    print("       Install it with: python -m pip install vosk")
vosk_paths = [
    "vosk-model-small-en-us-0.15",
    os.path.expanduser("~/.vosk/vosk-model-small-en-us-0.15"),
]
found = False
for path in vosk_paths:
    if os.path.exists(path):
        print(f"[OK] Vosk model found: {path}")
        found = True
        break
if not found:
    print("[FAIL] Vosk model NOT found - this is the issue!")

# Test 2: Microphone
print("\n[2/4] Testing microphone...")
try:
    p = pyaudio.PyAudio()
    print(f"[OK] Found {p.get_device_count()} audio devices")
    p.terminate()
except Exception as e:
    print(f"[FAIL] PyAudio error: {e}")

# Test 3: Speech Recognition
print("\n[3/4] Testing SpeechRecognition...")
try:
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("[OK] Microphone ready")
except Exception as e:
    print(f"[FAIL] Microphone access error: {e}")

# Test 4: Check YOLO
print("\n[4/4] Checking YOLO models...")
if os.path.exists("yolov8n.pt"):
    size = os.path.getsize("yolov8n.pt") / (1024*1024)
    print(f"[OK] yolov8n.pt ready ({size:.1f} MB)")
if os.path.exists("yolov8n-world.pt"):
    size = os.path.getsize("yolov8n-world.pt") / (1024*1024)
    print(f"[OK] yolov8n-world.pt ready ({size:.1f} MB)")
else:
    print("[WARN] yolov8n-world.pt not found (optional)")

print("\n" + "=" * 70)
print("Summary:")
print("=" * 70)
print("""
ISSUES IDENTIFIED:
1. Voice freezing: Likely async listening blocking
2. Speech not recognized: Check microphone/Vosk model
3. False positives (mouse = cell phone): Confidence threshold too high

FIXES TO APPLY:
1. Make voice listening non-blocking (async)
2. Verify microphone permissions
3. Lower confidence threshold to 0.15 for stricter detection
4. Enable YOLO-World for better object variety
""")

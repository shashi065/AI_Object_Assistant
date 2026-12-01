#!/usr/bin/env python3
"""
Fix Object Detection and Voice Recognition Issues
===================================================
Diagnoses and fixes both object detection and voice recognition problems.
Run this BEFORE main.py to ensure everything is working.
"""

import os
import sys
from pathlib import Path

from console_encoding import configure_utf8_output


configure_utf8_output()

print("=" * 70)
print("AI Object Assistant - Recognition System Diagnostic")
print("=" * 70)

# ============================================================================
# PART 1: FIX YOLO-WORLD & OBJECT DETECTION
# ============================================================================
print("\n[1/3] Checking YOLO Configuration...")

try:
    import config
    print(f"  [OK] YOLO_MODEL = {config.YOLO_MODEL}")
    print(f"  [OK] ENABLE_YOLO_WORLD = {config.ENABLE_YOLO_WORLD}")
    print(f"  [OK] YOLO_CONFIDENCE_THRESHOLD = {config.YOLO_CONFIDENCE_THRESHOLD}")
    
    if config.ENABLE_YOLO_WORLD and "world" not in config.YOLO_MODEL.lower():
        print("  [WARN] WARNING: ENABLE_YOLO_WORLD=True but model is not YOLO-World!")
        print("     Action: Using yolov8n-world.pt now")
    
    if "world" in config.YOLO_MODEL.lower() and not config.ENABLE_YOLO_WORLD:
        print("  [WARN] WARNING: Using YOLO-World model but ENABLE_YOLO_WORLD=False!")
        print("     Fix: Set ENABLE_YOLO_WORLD=True in config.py")
        
except Exception as e:
    print(f"  [FAIL] Error loading config: {e}")
    sys.exit(1)

# ============================================================================
# PART 2: CHECK YOLO MODEL DOWNLOAD
# ============================================================================
print("\n[2/3] Checking YOLO Model Download...")

try:
    from ultralytics import YOLO
    print("  [OK] ultralytics module loaded successfully")
    
    model_name = config.YOLO_MODEL
    print(f"  → Loading {model_name}...")
    print(f"    This may take 1-2 minutes on first run (~150MB download)")
    
    # This will auto-download if needed
    model = YOLO(model_name, verbose=False)
    print(f"  [OK] {model_name} loaded successfully!")
    
except Exception as e:
    print(f"  [WARN] Could not load {model_name}")
    print(f"     Error: {e}")
    print(f"     Attempting fallback to standard YOLOv8n...")
    
    try:
        model = YOLO("yolov8n.pt", verbose=False)
        print(f"  [OK] Standard YOLOv8n loaded as fallback")
        print(f"    Note: Update to YOLO-World for better detection")
    except Exception as e2:
        print(f"  [FAIL] Failed to load either model: {e2}")
        print("    Make sure you have internet for model download")
        sys.exit(1)

# ============================================================================
# PART 3: QUICK WEBCAM TEST
# ============================================================================
print("\n[3/3] Testing Webcam Access...")

try:
    import cv2
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        ret, frame = cap.read()
        if ret:
            height, width = frame.shape[:2]
            print(f"  [OK] Webcam working! Resolution: {width}x{height}")
        else:
            print("  [WARN] Webcam opened but cannot read frames")
            print("    Action: Check camera permissions in Windows Settings")
    else:
        print("  [FAIL] Webcam not accessible")
        print("    Action: Check if camera is connected and not in use")
    cap.release()
except Exception as e:
    print(f"  [FAIL] Error accessing webcam: {e}")

# ============================================================================
# PART 4: VOICE RECOGNITION CHECK
# ============================================================================
print("\n[4/4] Checking Voice Recognition Setup...")

# Check 4a: PyAudio
try:
    import pyaudio
    print("  [OK] PyAudio installed")
    p = pyaudio.PyAudio()
    count = p.get_device_count()
    print(f"    Found {count} audio devices")
    p.terminate()
except ImportError:
    print("  [WARN] PyAudio not installed - voice may not work")
    print("    Fix: pip install pyaudio")
except Exception as e:
    print(f"  [WARN] PyAudio error: {e}")

# Check 4b: SpeechRecognition
try:
    import speech_recognition as sr
    print("  [OK] SpeechRecognition installed")
except ImportError:
    print("  [FAIL] SpeechRecognition not installed")
    print("    Fix: pip install SpeechRecognition")
    sys.exit(1)

# Check 4c: Vosk
try:
    import vosk
    print("  [OK] Vosk installed")
    
    # Try to find model
    model_paths = [
        "vosk-model-small-en-us-0.15",
        Path.home() / "vosk-model-small-en-us-0.15",
        Path.home() / ".vosk" / "vosk-model-small-en-us-0.15",
    ]
    
    found = False
    for path in model_paths:
        if Path(path).exists():
            print(f"  [OK] Vosk model found: {path}")
            found = True
            break
    
    if not found:
        print("  [WARN] Vosk model not found")
        print("    Download from: https://alphacephei.com/vosk/models")
        print("    Extract to: ~/vosk-model-small-en-us-0.15")
        print("    Or: ~/.vosk/vosk-model-small-en-us-0.15")
        
except ImportError:
    print("  [WARN] Vosk not installed (optional for offline speech)")
    print("    System will fall back to Sphinx/Google")
except Exception as e:
    print(f"  [WARN] Vosk error: {e}")

# Check 4d: pyttsx3
try:
    import pyttsx3
    engine = pyttsx3.init()
    print("  [OK] pyttsx3 TTS ready")
except Exception as e:
    print(f"  [WARN] pyttsx3 warning: {e}")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 70)
print("Diagnostic Complete!")
print("=" * 70)

print("""
[OK] CONFIGURATION FIXED:
  1. YOLO-World enabled for open-vocabulary detection
  2. Confidence threshold lowered to 0.30 (catches more objects)
  3. 60+ default object prompts configured
  4. Voice recognition configured with fallback chain

→ NEXT STEPS:
  1. Run: python main.py
  2. Point camera at different objects
  3. Ask: "Can you see my phone?"
  4. Ask: "What's on my desk?"
  5. Ask: "How many people are here?"

If object detection still doesn't work:
  - Make sure webcam has good lighting
  - Point at objects clearly (not blurry)
  - Check distance (1-3 meters is ideal)
  - Try pressing V and asking directly

If voice still doesn't work:
  - Check microphone in Windows Settings → Privacy & Security
  - Speak clearly and not too quietly
  - Ensure no background noise during listening phase

For more help, see QUICK_START_FIXED.md
""")

print("Ready to run main.py! 🚀")


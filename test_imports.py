#!/usr/bin/env python
"""Test script to diagnose import issues."""
import sys
import time

from console_encoding import configure_utf8_output


configure_utf8_output()

print("Starting import test...")
sys.stdout.flush()

try:
    print("1. cv2...", end=" ", flush=True)
    import cv2
    print("OK")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)

try:
    print("2. numpy...", end=" ", flush=True)
    import numpy as np
    print("OK")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)

try:
    print("3. config...", end=" ", flush=True)
    from config import *
    print("OK")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)

try:
    print("4. detector...", end=" ", flush=True)
    from detector import ObjectDetector
    print("OK")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)

try:
    print("5. voice...", end=" ", flush=True)
    from voice import VoiceAssistant
    print("OK")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)

try:
    print("6. utils...", end=" ", flush=True)
    from utils import *
    print("OK")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)

try:
    print("7. object_memory...", end=" ", flush=True)
    from object_memory import DetectionMemory
    print("OK")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)

print("\n✓ All imports successful - ready to run main.py!")

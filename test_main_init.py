#!/usr/bin/env python
"""
Quick test of main.py to verify all imports and basic functionality work.
Does NOT require webcam or voice system - just tests initialization.
"""

import sys

from console_encoding import configure_utf8_output


configure_utf8_output()

print("=" * 70)
print("TESTING APPLICATION INITIALIZATION")
print("=" * 70)

try:
    print("\n[1] Importing configuration...")
    from config import (
        ENABLE_YOLO_WORLD,
        YOLO_MODEL,
        YOLO_WORLD_DEFAULT_PROMPTS,
        YOLO_WORLD_PROMPT_TIMEOUT,
    )
    print(f"  ✓ Configuration loaded")
    print(f"    - Model: {YOLO_MODEL}")
    print(f"    - YOLO-World: {ENABLE_YOLO_WORLD}")

    print("\n[2] Importing detector...")
    from detector import ObjectDetector
    print(f"  ✓ Detector module imported")

    print("\n[3] Importing utils...")
    from utils import (
        FPSCounter,
        format_object_summary,
        match_query_to_detections,
        generate_response,
        get_detection_prompt,
    )
    print(f"  ✓ Utils module imported")

    print("\n[4] Importing voice assistant...")
    from voice import VoiceAssistant
    print(f"  ✓ Voice module imported")

    print("\n[5] Creating detector instance...")
    detector = ObjectDetector(
        model_name=YOLO_MODEL,
        enable_yolo_world=ENABLE_YOLO_WORLD,
        default_prompts=YOLO_WORLD_DEFAULT_PROMPTS if ENABLE_YOLO_WORLD else None,
        prompt_timeout=YOLO_WORLD_PROMPT_TIMEOUT,
    )
    print(f"  ✓ Detector created successfully")

    print("\n[6] Testing query-to-prompt extraction...")
    test_query = "Can you see a shoe?"
    extracted_prompt = get_detection_prompt(test_query)
    print(f"  Query: '{test_query}'")
    print(f"  Extracted: '{extracted_prompt}'")
    print(f"  ✓ Extraction working")

    print("\n[7] Testing detection memory...")
    import numpy as np
    dummy_frame = np.zeros((720, 1280, 3), dtype=np.uint8)
    detections = detector.detect(dummy_frame)
    print(f"  ✓ Detection memory initialized")

    print("\n[8] Testing response generation...")
    response_yes = generate_response(True, "shoe")
    response_no = generate_response(False, "shoe")
    print(f"  Found: '{response_yes}'")
    print(f"  Not found: '{response_no}'")
    print(f"  ✓ Response generation working")

    print("\n" + "=" * 70)
    print("✓ ALL COMPONENTS INITIALIZED SUCCESSFULLY")
    print("=" * 70)
    print("\nThe application is ready to run!")
    print("To start: python main.py")
    print()
    print("⚠ Note: Voice and webcam tests require actual hardware.")
    print()

except Exception as e:
    print(f"\n✗ Error during initialization: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

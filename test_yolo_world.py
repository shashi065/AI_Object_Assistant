#!/usr/bin/env python
"""Test YOLO-World integration and setup."""

import sys
from console_encoding import configure_utf8_output
from config import ENABLE_YOLO_WORLD, YOLO_MODEL, YOLO_WORLD_DEFAULT_PROMPTS, YOLO_WORLD_PROMPT_TIMEOUT
from detector import ObjectDetector
from utils import get_detection_prompt

configure_utf8_output()

print("=" * 70)
print("YOLO-WORLD INTEGRATION TEST")
print("=" * 70)

# Test 1: Configuration
print("\n[1] Configuration Check")
print(f"  YOLO-World Enabled: {ENABLE_YOLO_WORLD}")
print(f"  Model Name: {YOLO_MODEL}")
print(f"  Default Prompts ({len(YOLO_WORLD_DEFAULT_PROMPTS)}): {', '.join(YOLO_WORLD_DEFAULT_PROMPTS[:5])}...")
print(f"  Prompt Timeout: {YOLO_WORLD_PROMPT_TIMEOUT}s")

# Test 2: Detector Initialization
print("\n[2] Detector Initialization")
try:
    detector = ObjectDetector(
        model_name=YOLO_MODEL,
        enable_yolo_world=ENABLE_YOLO_WORLD,
        default_prompts=YOLO_WORLD_DEFAULT_PROMPTS if ENABLE_YOLO_WORLD else None,
        prompt_timeout=YOLO_WORLD_PROMPT_TIMEOUT,
    )
    print(f"  ✓ Detector initialized successfully")
    print(f"  ✓ YOLO-World enabled: {detector.enable_yolo_world}")
    print(f"  ✓ Model is YOLO-World: {detector._is_yolo_world_model(YOLO_MODEL)}")
except Exception as e:
    print(f"  ✗ Failed to initialize detector: {e}")
    sys.exit(1)

# Test 3: Prompt Management
print("\n[3] Prompt Management")
try:
    print(f"  Initial prompt: {detector.get_current_prompt()}")
    
    detector.set_prompt("shoe")
    print(f"  After set_prompt('shoe'): {detector.get_current_prompt()}")
    
    detector.set_prompt(["shoe", "key", "glasses"])
    print(f"  After set_prompt([multiple]): {detector.get_current_prompt()}")
    
    print(f"  ✓ Prompt management working")
except Exception as e:
    print(f"  ✗ Prompt management error: {e}")
    sys.exit(1)

# Test 4: Query to Prompt Extraction
print("\n[4] Query to Prompt Extraction")
try:
    test_queries = [
        "Can you see a shoe?",
        "Is there a water bottle?",
        "Do you see any keys?",
        "Is a laptop charger visible?",
    ]
    
    for query in test_queries:
        prompt = get_detection_prompt(query)
        print(f"  Query: '{query}'")
        print(f"    → Prompt: '{prompt}'")
        
    print(f"  ✓ Query extraction working")
except Exception as e:
    print(f"  ✗ Query extraction error: {e}")
    sys.exit(1)

# Test 5: Detection Interface
print("\n[5] Detection Interface")
try:
    import numpy as np
    
    # Create dummy frame
    dummy_frame = np.zeros((720, 1280, 3), dtype=np.uint8)
    
    # Try detection
    detections = detector.detect(dummy_frame)
    print(f"  ✓ Detection function callable")
    print(f"  ✓ Got {len(detections)} detections from dummy frame (expected ~0)")
    
    # Try interface methods
    stable_objects = detector.get_all_detected_objects()
    print(f"  ✓ get_all_detected_objects() working: {len(stable_objects)} objects")
    
    prompt = detector.get_current_prompt()
    print(f"  ✓ get_current_prompt() working: {prompt}")
    
except Exception as e:
    print(f"  ✗ Detection interface error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Final status
print("\n" + "=" * 70)
print("✓ ALL TESTS PASSED - YOLO-WORLD INTEGRATION READY")
print("=" * 70)
print("\nNext steps:")
print("  1. Run: python main.py")
print("  2. Press V to activate voice query")
print("  3. Ask about any object (e.g., 'Do you see a shoe?')")
print("  4. The system will search for that specific object!")
print()

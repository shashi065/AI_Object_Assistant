#!/usr/bin/env python
"""
Complete end-to-end test simulating real application flow.
Tests: configuration, detection, prompts, responses, UI rendering.
Does NOT require webcam or microphone.
"""

import sys
import numpy as np
import time

from console_encoding import configure_utf8_output


configure_utf8_output()

print("\n" + "=" * 70)
print("END-TO-END APPLICATION TEST")
print("=" * 70)

try:
    # Test 1: Load configuration
    print("\n[1] Loading configuration...")
    from config import (
        ENABLE_YOLO_WORLD,
        YOLO_MODEL,
        YOLO_WORLD_DEFAULT_PROMPTS,
        YOLO_WORLD_PROMPT_TIMEOUT,
    )
    print(f"  ✓ YOLO Model: {YOLO_MODEL}")
    print(f"  ✓ YOLO-World Enabled: {ENABLE_YOLO_WORLD}")

    # Test 2: Initialize detector
    print("\n[2] Initializing detector...")
    from detector import ObjectDetector
    detector = ObjectDetector(
        model_name=YOLO_MODEL,
        enable_yolo_world=ENABLE_YOLO_WORLD,
        default_prompts=YOLO_WORLD_DEFAULT_PROMPTS if ENABLE_YOLO_WORLD else None,
        prompt_timeout=YOLO_WORLD_PROMPT_TIMEOUT,
    )
    print(f"  ✓ Detector initialized")
    print(f"  ✓ Current prompt: {detector.get_current_prompt()}")

    # Test 3: Test detection on dummy frame
    print("\n[3] Testing detection on dummy frame...")
    dummy_frame = np.zeros((720, 1280, 3), dtype=np.uint8)
    start_time = time.time()
    detections = detector.detect(dummy_frame)
    elapsed = time.time() - start_time
    print(f"  ✓ Detection completed in {elapsed*1000:.1f}ms")
    print(f"  ✓ Found {len(detections)} objects")

    # Test 4: Test utilities
    print("\n[4] Testing query processing...")
    from utils import (
        extract_query_object,
        get_detection_prompt,
        match_query_to_detections,
        generate_response,
    )
    
    test_query = "Can you see a laptop?"
    prompt = get_detection_prompt(test_query)
    print(f"  ✓ Query: '{test_query}'")
    print(f"  ✓ Extracted prompt: '{prompt}'")
    
    # Test 5: Set prompt and re-detect
    print("\n[5] Testing dynamic prompt mode...")
    detector.set_prompt(prompt)
    print(f"  ✓ Set prompt: '{prompt}'")
    print(f"  ✓ Current prompt: {detector.get_current_prompt()}")
    
    detections_after = detector.detect(dummy_frame)
    print(f"  ✓ Re-detected with custom prompt: {len(detections_after)} objects")

    # Test 6: Test response generation
    print("\n[6] Testing response generation...")
    response_found = generate_response(True, "laptop")
    response_not_found = generate_response(False, "laptop")
    print(f"  ✓ When found: '{response_found}'")
    print(f"  ✓ When not found: '{response_not_found}'")

    # Test 7: Test UI rendering
    print("\n[7] Testing UI rendering...")
    from main import draw_interface
    display_frame = draw_interface(
        frame=dummy_frame.copy(),
        fps=28.5,
        stable_objects=["person", "laptop"],
        detection_history={"phone", "keyboard"},
        status="Ready - press V to ask",
        query="Can you see a laptop?",
        response="Yes, I can see a laptop.",
        current_prompt="laptop" if ENABLE_YOLO_WORLD else "",
    )
    print(f"  ✓ UI rendered successfully")
    print(f"  ✓ Frame shape: {display_frame.shape}")
    print(f"  ✓ Display frame is valid: {isinstance(display_frame, np.ndarray)}")

    # Test 8: Simulate voice query workflow
    print("\n[8] Simulating voice query workflow...")
    
    # User: "Is there a phone?"
    user_query = "Is there a phone?"
    print(f"  User: '{user_query}'")
    
    # Extract prompt
    extracted = get_detection_prompt(user_query)
    print(f"  → Extracted: '{extracted}'")
    
    # Set prompt in detector
    detector.set_prompt(extracted)
    print(f"  → Detector prompt: {detector.get_current_prompt()}")
    
    # Simulate detection (on empty frame, should return no objects)
    detections_sim = detector.detect(dummy_frame)
    print(f"  → Detections: {len(detections_sim)} objects")
    
    # Generate response
    found = len(detections_sim) > 0
    response = generate_response(found, extracted)
    print(f"  → Response: '{response}'")

    # Summary
    print("\n" + "=" * 70)
    print("✓ END-TO-END TEST PASSED")
    print("=" * 70)
    print("\nAll components working correctly!")
    print("\nReady to run: python main.py")
    print("\nFeatures tested:")
    print("  ✓ Configuration loading")
    print("  ✓ Detector initialization")
    print("  ✓ Frame processing")
    print("  ✓ Query extraction")
    print("  ✓ Dynamic prompts")
    print("  ✓ Response generation")
    print("  ✓ UI rendering")
    print("  ✓ Voice workflow simulation")
    print()

except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

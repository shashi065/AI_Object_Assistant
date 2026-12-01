"""Test suite for position detection functionality."""

import numpy as np
from detector import ObjectDetector, Detection


def test_position_detection():
    """Test object position detection in frame."""
    print("=" * 60)
    print("TESTING POSITION DETECTION")
    print("=" * 60)
    
    detector = ObjectDetector(model_name="yolov8n.pt")
    frame_width, frame_height = 1280, 720
    
    # Test cases: (box, expected_horizontal, expected_vertical)
    test_cases = [
        # Left side
        ((0, 0, 200, 200), "left", "top"),
        ((0, 250, 200, 450), "left", "middle"),
        ((0, 500, 200, 700), "left", "bottom"),
        
        # Center
        ((427, 0, 627, 200), "center", "top"),
        ((427, 250, 627, 450), "center", "middle"),
        ((427, 500, 627, 700), "center", "bottom"),
        
        # Right side
        ((1080, 0, 1280, 200), "right", "top"),
        ((1080, 250, 1280, 450), "right", "middle"),
        ((1080, 500, 1280, 700), "right", "bottom"),
    ]
    
    passed = 0
    failed = 0
    
    for box, exp_h, exp_v in test_cases:
        detection = Detection(
            label="test_object",
            confidence=0.9,
            box=box,
        )
        
        pos = detector.get_object_position(detection, frame_width, frame_height)
        
        h_match = pos["horizontal"] == exp_h
        v_match = pos["vertical"] == exp_v
        
        if h_match and v_match:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1
        
        print(f"[{status}] Box {box}")
        print(f"      Expected: {exp_h} {exp_v}")
        print(f"      Got:      {pos['horizontal']} {pos['vertical']}")
    
    print(f"\nResults: {passed} passed, {failed} failed")
    return passed, failed


def test_detection_summary():
    """Test detection summary generation."""
    print("\n" + "=" * 60)
    print("TESTING DETECTION SUMMARY")
    print("=" * 60)
    
    detector = ObjectDetector(model_name="yolov8n.pt")
    frame_width, frame_height = 1280, 720
    
    # Create sample detections
    detections = [
        Detection("bottle", 0.95, (100, 100, 300, 300)),  # left top
        Detection("bottle", 0.87, (150, 400, 350, 600)),  # left middle
        Detection("laptop", 0.92, (500, 150, 700, 350)),  # center top
    ]
    
    summary = detector.get_detections_summary(detections, frame_width, frame_height)
    
    print(f"\nDetections Summary:")
    for obj_name, data in summary.items():
        print(f"\n{obj_name}:")
        print(f"  Count: {data['count']}")
        print(f"  Avg Confidence: {data['confidence_avg']:.2f}")
        print(f"  Positions: {data['positions']}")
    
    # Verify
    assert summary["bottle"]["count"] == 2, "Bottle count should be 2"
    assert summary["laptop"]["count"] == 1, "Laptop count should be 1"
    print("\n[PASS] Detection summary working correctly")


if __name__ == "__main__":
    passed, failed = test_position_detection()
    test_detection_summary()
    print("\n" + "=" * 60)
    print(f"OVERALL: {passed} tests passed, {failed} tests failed")
    print("=" * 60)

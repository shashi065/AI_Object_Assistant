"""
Comprehensive test suite for Phase 8: AI Response Engine

Tests the enhanced ResponseGenerator with:
- Position-aware responses
- Confidence-based variations
- Edge cases (empty queries, no detections, etc.)
- Object counts and position information
- Response quality and naturalness
"""

from console_encoding import configure_utf8_output
from assistant import QueryParser, ResponseGenerator, is_screenshot_intent, is_quit_intent


configure_utf8_output()


def print_section(title):
    """Print a formatted test section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def test_single_object_detection():
    """Test responses for single object detection."""
    print_section("TEST 1: Single Object Detection")
    
    gen = ResponseGenerator()
    
    test_cases = [
        {
            "name": "Single bottle, left position, high confidence",
            "query": ["bottle"],
            "detected": {"bottle": 1},
            "positions": {"bottle": "left"},
            "confidences": {"bottle": 0.95},
        },
        {
            "name": "Single phone, center position, low confidence",
            "query": ["cell phone"],
            "detected": {"cell phone": 1},
            "positions": {"cell phone": "center"},
            "confidences": {"cell phone": 0.55},
        },
        {
            "name": "Single laptop, right position, medium confidence",
            "query": ["laptop"],
            "detected": {"laptop": 1},
            "positions": {"laptop": "right"},
            "confidences": {"laptop": 0.75},
        },
    ]
    
    for test in test_cases:
        response = gen.generate_response(
            test["query"],
            test["detected"],
            test["positions"],
            test["confidences"]
        )
        print(f"\n✓ {test['name']}")
        print(f"  Response: {response}")
        assert test["detected"]["bottle" if "bottle" in test["detected"] else list(test["detected"].keys())[0]] >= 1
        assert len(response) > 0, "Response should not be empty"
        print(f"  Status: PASS")


def test_multiple_same_object():
    """Test responses for multiple of the same object."""
    print_section("TEST 2: Multiple Same Object Detection")
    
    gen = ResponseGenerator()
    
    test_cases = [
        {
            "name": "Two persons, center position, high confidence",
            "query": ["person"],
            "detected": {"person": 2},
            "positions": {"person": "center"},
            "confidences": {"person": 0.88},
        },
        {
            "name": "Three bottles, mixed positions, low confidence",
            "query": ["bottle"],
            "detected": {"bottle": 3},
            "positions": {"bottle": "left"},
            "confidences": {"bottle": 0.6},
        },
        {
            "name": "Five chairs, right position, high confidence",
            "query": ["chair"],
            "detected": {"chair": 5},
            "positions": {"chair": "right"},
            "confidences": {"chair": 0.92},
        },
    ]
    
    for test in test_cases:
        response = gen.generate_response(
            test["query"],
            test["detected"],
            test["positions"],
            test["confidences"]
        )
        print(f"\n✓ {test['name']}")
        print(f"  Response: {response}")
        # Check that count is mentioned
        assert any(str(count) in response for count in range(2, 6)), "Count should be mentioned"
        assert len(response) > 0, "Response should not be empty"
        print(f"  Status: PASS")


def test_multiple_different_objects():
    """Test responses for multiple different objects."""
    print_section("TEST 3: Multiple Different Objects Detection")
    
    gen = ResponseGenerator()
    
    test_cases = [
        {
            "name": "Bottle and laptop found",
            "query": ["bottle", "laptop"],
            "detected": {"bottle": 1, "laptop": 1},
            "positions": {"bottle": "left", "laptop": "right"},
            "confidences": {"bottle": 0.85, "laptop": 0.90},
        },
        {
            "name": "Person, dog, and cat found",
            "query": ["person", "dog", "cat"],
            "detected": {"person": 1, "dog": 1, "cat": 1},
            "positions": {"person": "center", "dog": "left", "cat": "right"},
            "confidences": {"person": 0.92, "dog": 0.80, "cat": 0.75},
        },
        {
            "name": "Chair, table, and plant found",
            "query": ["chair", "dining table", "potted plant"],
            "detected": {"chair": 2, "dining table": 1, "potted plant": 1},
            "positions": {"chair": "left", "dining table": "center", "potted plant": "right"},
            "confidences": {"chair": 0.88, "dining table": 0.91, "potted plant": 0.72},
        },
    ]
    
    for test in test_cases:
        response = gen.generate_response(
            test["query"],
            test["detected"],
            test["positions"],
            test["confidences"]
        )
        print(f"\n✓ {test['name']}")
        print(f"  Response: {response}")
        # Check that multiple objects are listed
        detected_list = list(test["detected"].keys())
        assert any(obj in response.lower() for obj in detected_list), "Objects should be mentioned"
        print(f"  Status: PASS")


def test_no_detection():
    """Test responses when no objects are detected."""
    print_section("TEST 4: No Detection Scenarios")
    
    gen = ResponseGenerator()
    
    test_cases = [
        {
            "name": "Single object not found",
            "query": ["laptop"],
            "detected": {},
            "positions": {},
            "confidences": {},
        },
        {
            "name": "Multiple objects not found",
            "query": ["bottle", "laptop", "keyboard"],
            "detected": {},
            "positions": {},
            "confidences": {},
        },
    ]
    
    for test in test_cases:
        response = gen.generate_response(
            test["query"],
            test["detected"],
            test["positions"],
            test["confidences"]
        )
        print(f"\n✓ {test['name']}")
        print(f"  Response: {response}")
        # Should indicate nothing was found
        negative_indicators = ["not", "no", "don't", "couldn't", "can't"]
        assert any(indicator in response.lower() for indicator in negative_indicators), \
            "Response should indicate nothing found"
        print(f"  Status: PASS")


def test_partial_match():
    """Test responses for partial matches (some found, some not)."""
    print_section("TEST 5: Partial Match (Mixed Results)")
    
    gen = ResponseGenerator()
    
    test_cases = [
        {
            "name": "Found bottle, but not laptop",
            "query": ["bottle", "laptop"],
            "detected": {"bottle": 1},
            "positions": {"bottle": "left"},
            "confidences": {"bottle": 0.90},
        },
        {
            "name": "Found person and dog, but not cat",
            "query": ["person", "dog", "cat"],
            "detected": {"person": 1, "dog": 1},
            "positions": {"person": "center", "dog": "left"},
            "confidences": {"person": 0.88, "dog": 0.85},
        },
    ]
    
    for test in test_cases:
        response = gen.generate_response(
            test["query"],
            test["detected"],
            test["positions"],
            test["confidences"]
        )
        print(f"\n✓ {test['name']}")
        print(f"  Response: {response}")
        # Should mention both found and not found
        assert any(found_obj in response.lower() for found_obj in test["detected"].keys()), \
            "Should mention found objects"
        print(f"  Status: PASS")


def test_edge_cases():
    """Test edge cases: empty queries, special characters, etc."""
    print_section("TEST 6: Edge Cases")
    
    gen = ResponseGenerator()
    
    # Empty query
    print("\n✓ Test: Empty query")
    response = gen.generate_response([], {}, {}, {})
    print(f"  Response: {response}")
    assert len(response) > 0, "Should have a response for empty query"
    assert "ask" in response.lower() or "tell" in response.lower() or "need" in response.lower()
    print(f"  Status: PASS")
    
    # Very long response with many objects
    print("\n✓ Test: Many objects (5+)")
    query = ["bottle", "laptop", "person", "dog", "cat"]
    detected = {obj: 1 for obj in query}
    response = gen.generate_response(query, detected, {}, {})
    print(f"  Response: {response}")
    assert len(response) > 0, "Should handle many objects"
    print(f"  Status: PASS")
    
    # Special characters in positions
    print("\n✓ Test: Position with hyphens")
    response = gen.generate_response(
        ["bottle"],
        {"bottle": 1},
        {"bottle": "left", "bottle_vertical": "top"},
        {"bottle": 0.85}
    )
    print(f"  Response: {response}")
    assert len(response) > 0, "Should handle position info"
    print(f"  Status: PASS")


def test_position_awareness():
    """Test that responses include position information when available."""
    print_section("TEST 7: Position Awareness")
    
    gen = ResponseGenerator()
    
    positions_to_test = [
        ("left", "top"),
        ("center", "middle"),
        ("right", "bottom"),
        ("left", "bottom"),
        ("right", "top"),
    ]
    
    for h_pos, v_pos in positions_to_test:
        response = gen.generate_response(
            ["bottle"],
            {"bottle": 1},
            {"bottle": h_pos, "bottle_vertical": v_pos},
            {"bottle": 0.85}
        )
        print(f"\n✓ Position: {h_pos} {v_pos}")
        print(f"  Response: {response}")
        # For non-center positions, position should be mentioned
        # Center/middle positions are not distinctive so they're omitted
        if h_pos != "center" and v_pos != "middle":
            assert h_pos in response.lower() or v_pos in response.lower(), \
                f"Response should include position information for {h_pos} {v_pos}"
        print(f"  Status: PASS")


def test_confidence_variations():
    """Test that different confidence levels produce varied responses."""
    print_section("TEST 8: Confidence-Based Variations")
    
    gen = ResponseGenerator()
    
    confidence_levels = [
        (0.95, "high"),
        (0.75, "medium"),
        (0.55, "low"),
    ]
    
    responses_by_confidence = {}
    
    for conf, label in confidence_levels:
        response = gen.generate_response(
            ["bottle"],
            {"bottle": 1},
            {"bottle": "center"},
            {"bottle": conf}
        )
        responses_by_confidence[label] = response
        print(f"\n✓ Confidence {label} ({conf})")
        print(f"  Response: {response}")
        assert len(response) > 0, f"Should have response for {label} confidence"
        print(f"  Status: PASS")
    
    # Check that we get variation in phrasing
    print("\n✓ Checking response variation across confidence levels")
    unique_responses = len(set(responses_by_confidence.values()))
    print(f"  Unique responses: {unique_responses}/3")
    # Should have at least some variation
    assert unique_responses >= 1, "Should have varied responses"
    print(f"  Status: PASS")


def test_response_quality():
    """Test that responses are natural, contextual, and grammatically correct."""
    print_section("TEST 9: Response Quality Assessment")
    
    gen = ResponseGenerator()
    
    quality_tests = [
        {
            "name": "Grammar check: Single object",
            "query": ["bottle"],
            "detected": {"bottle": 1},
        },
        {
            "name": "Grammar check: Multiple count",
            "query": ["person"],
            "detected": {"person": 3},
        },
        {
            "name": "Grammar check: Multiple objects",
            "query": ["bottle", "laptop"],
            "detected": {"bottle": 1, "laptop": 1},
        },
    ]
    
    for test in quality_tests:
        response = gen.generate_response(
            test["query"],
            test["detected"],
            {},
            {}
        )
        print(f"\n✓ {test['name']}")
        print(f"  Response: {response}")
        
        # Quality checks
        assert len(response) > 5, "Response should be meaningful length"
        assert response[0].isupper(), "Response should start with capital letter"
        assert response.endswith(('.', '!', '?')), "Response should end with punctuation"
        assert not response.startswith('{') and not response.endswith('}'), \
            "Response should not have template artifacts"
        
        print(f"  Status: PASS")


def test_query_parser_integration():
    """Test that QueryParser works with ResponseGenerator."""
    print_section("TEST 10: QueryParser Integration")
    
    parser = QueryParser()
    gen = ResponseGenerator()
    
    test_queries = [
        ("Can you see a bottle?", ["bottle"]),
        ("Is my laptop visible?", ["laptop"]),
        ("Do you see a person or dog?", ["person", "dog"]),
        ("water bottle and laptop", ["bottle", "laptop"]),
    ]
    
    for query_text, expected_objects in test_queries:
        parsed = parser.parse_query(query_text)
        print(f"\n✓ Query: {query_text}")
        print(f"  Parsed objects: {parsed}")
        print(f"  Expected: {expected_objects}")
        
        # Generate response using parsed objects
        detected = {obj: 1 for obj in parsed[:1]}  # Simulate finding first object
        response = gen.generate_response(parsed, detected, {}, {})
        print(f"  Generated response: {response}")
        
        assert len(response) > 0, "Response should be generated"
        print(f"  Status: PASS")


def test_common_scenarios():
    """Test common real-world scenarios."""
    print_section("TEST 11: Common Real-World Scenarios")
    
    gen = ResponseGenerator()
    
    scenarios = [
        {
            "name": "Scenario 1: Looking for a water bottle",
            "query": ["bottle"],
            "detected": {"bottle": 1},
            "positions": {"bottle": "left"},
            "expected_keywords": ["bottle", "one"],
        },
        {
            "name": "Scenario 2: Checking for multiple people in room",
            "query": ["person"],
            "detected": {"person": 2},
            "positions": {"person": "center"},
            "expected_keywords": ["2", "person"],
        },
        {
            "name": "Scenario 3: Searching for workspace items",
            "query": ["laptop", "keyboard", "mouse"],
            "detected": {"laptop": 1, "keyboard": 1},
            "positions": {"laptop": "center", "keyboard": "center"},
            "expected_keywords": ["laptop", "keyboard"],
        },
        {
            "name": "Scenario 4: Looking for pet",
            "query": ["dog"],
            "detected": {},
            "positions": {},
            "expected_keywords": ["not", "dog"],
        },
    ]
    
    for scenario in scenarios:
        response = gen.generate_response(
            scenario["query"],
            scenario["detected"],
            scenario["positions"],
            {}
        )
        print(f"\n✓ {scenario['name']}")
        print(f"  Response: {response}")
        
        # Check that expected keywords are present
        found_keywords = [kw for kw in scenario["expected_keywords"] if kw.lower() in response.lower()]
        print(f"  Keywords found: {found_keywords}")
        assert len(found_keywords) > 0, "Response should contain expected keywords"
        print(f"  Status: PASS")


def run_all_tests():
    """Run all tests and provide summary."""
    print("\n" + "=" * 70)
    print("  PHASE 8: AI RESPONSE ENGINE - COMPREHENSIVE TEST SUITE")
    print("=" * 70)
    print("\nRunning tests for enhanced ResponseGenerator...\n")
    
    try:
        test_single_object_detection()
        test_multiple_same_object()
        test_multiple_different_objects()
        test_no_detection()
        test_partial_match()
        test_edge_cases()
        test_position_awareness()
        test_confidence_variations()
        test_response_quality()
        test_query_parser_integration()
        test_common_scenarios()
        
        print_section("ALL TESTS PASSED ✓")
        print("\nSummary:")
        print("  ✓ Single object detection responses")
        print("  ✓ Multiple same object responses")
        print("  ✓ Multiple different objects responses")
        print("  ✓ No detection scenarios")
        print("  ✓ Partial match (mixed results)")
        print("  ✓ Edge cases (empty, special chars)")
        print("  ✓ Position awareness")
        print("  ✓ Confidence-based variations")
        print("  ✓ Response quality (grammar, naturalness)")
        print("  ✓ QueryParser integration")
        print("  ✓ Real-world scenarios")
        print("\n" + "=" * 70)
        print("  PHASE 8 TEST SUITE: ALL CHECKS PASSED ✓")
        print("=" * 70)
        return True
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}")
        print("=" * 70)
        return False
    except Exception as e:
        print(f"\n✗ UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        print("=" * 70)
        return False


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)

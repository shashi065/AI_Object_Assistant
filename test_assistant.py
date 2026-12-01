"""Test suite for assistant.py query parsing and response generation."""

from assistant import QueryParser, ResponseGenerator, is_screenshot_intent


def test_query_parser():
    """Test query parser functionality."""
    parser = QueryParser()
    
    print("=" * 60)
    print("TESTING QUERY PARSER")
    print("=" * 60)
    
    test_cases = [
        ("Can you see a bottle?", ["bottle"]),
        ("Is my phone visible?", ["cell phone"]),
        ("water bottle and laptop", ["bottle", "laptop"]),
        ("Can you see a bottle and a laptop?", ["bottle", "laptop"]),
        ("Is chair or phone visible?", ["chair", "cell phone"]),
        ("Can you find my remote control?", ["remote"]),
        ("Do you see a dog or cat?", ["dog", "cat"]),
        ("Do you see glasses or spectacles?", ["glasses"]),
        ("Show me the keyboard", ["keyboard"]),
        ("water bottle on a chair", ["bottle", "chair"]),
    ]
    
    passed = 0
    failed = 0
    
    for query, expected in test_cases:
        result = parser.parse_query(query)
        status = "PASS" if set(result) == set(expected) else "FAIL"
        print(f"[{status}] Query: '{query}'")
        print(f"  Expected: {expected}")
        print(f"  Got:      {result}")
        
        if set(result) == set(expected):
            passed += 1
        else:
            failed += 1
        print()
    
    print(f"Results: {passed} passed, {failed} failed")
    return passed, failed


def test_response_generator():
    """Test response generation."""
    print("\n" + "=" * 60)
    print("TESTING RESPONSE GENERATOR")
    print("=" * 60)
    
    gen = ResponseGenerator()
    
    print("\n1. Single object found:")
    query_objs = ["bottle"]
    detected = {"bottle": 1}
    response = gen.generate_response(query_objs, detected, {"bottle": "left"})
    print(f"   Query: {query_objs}")
    print(f"   Response: {response}\n")
    
    print("2. Multiple objects found:")
    query_objs = ["person"]
    detected = {"person": 3}
    response = gen.generate_response(query_objs, detected, {"person": "center"})
    print(f"   Query: {query_objs}")
    print(f"   Response: {response}\n")
    
    print("3. Object not found:")
    query_objs = ["laptop"]
    detected = {}
    response = gen.generate_response(query_objs, detected)
    print(f"   Query: {query_objs}")
    print(f"   Response: {response}\n")
    
    print("4. Mixed results:")
    query_objs = ["bottle", "laptop"]
    detected = {"bottle": 1}
    response = gen.generate_response(query_objs, detected, {"bottle": "left"})
    print(f"   Query: {query_objs}")
    print(f"   Response: {response}\n")
    
    print("5. Multiple different objects found:")
    query_objs = ["bottle", "laptop"]
    detected = {"bottle": 1, "laptop": 1}
    response = gen.generate_response(query_objs, detected)
    print(f"   Query: {query_objs}")
    print(f"   Response: {response}\n")


def test_screenshot_intent():
    """Test screenshot command detection."""
    print("=" * 60)
    print("TESTING COMMAND DETECTION")
    print("=" * 60)
    
    test_cases = [
        ("take snapshot", True),
        ("capture screen", True),
        ("save picture", True),
        ("screenshot please", True),
        ("show me a bottle", False),
        ("quit the app", False),
    ]
    
    for query, should_capture in test_cases:
        result = is_screenshot_intent(query)
        status = "PASS" if result == should_capture else "FAIL"
        print(f"[{status}] '{query}' -> Screenshot: {result}")


if __name__ == "__main__":
    # Run all tests
    parser_passed, parser_failed = test_query_parser()
    test_response_generator()
    test_screenshot_intent()
    
    print("\n" + "=" * 60)
    print(f"SUMMARY: {parser_passed} parser tests passed, {parser_failed} failed")
    print("=" * 60)

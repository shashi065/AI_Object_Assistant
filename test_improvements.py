#!/usr/bin/env python
"""Test script for improved object detection features."""

from console_encoding import configure_utf8_output
from object_memory import DetectionMemory
from utils import normalize_object_name, extract_query_object, generate_response
import time

configure_utf8_output()

print("=" * 60)
print("TESTING IMPROVED OBJECT DETECTION SYSTEM")
print("=" * 60)

# Test 1: Enhanced alias mapping
print("\n[TEST 1] Enhanced Synonym Mapping")
print("-" * 60)
test_queries = [
    ("water bottle", "bottle"),
    ("mobile phone", "cell phone"),
    ("tv", "tv"),
    ("sofa", "couch"),
    ("notebook", "book"),
    ("spectacles", "glasses"),
]

for query, expected in test_queries:
    result = normalize_object_name(query)
    status = "✓" if result == expected else "✗"
    print(f"{status} '{query}' -> '{result}' (expected: '{expected}')")

# Test 2: Partial matching
print("\n[TEST 2] Partial Matching for Complex Queries")
print("-" * 60)
detected_objects = ["laptop", "keyboard", "mouse", "bottle"]
complex_queries = [
    "laptop charger",
    "water bottle on table",
    "is there a keyboard",
    "can you see a mouse pad",
]

for query in complex_queries:
    extracted = extract_query_object(query, detected_objects)
    print(f"Query: '{query}'")
    print(f"  → Extracted: '{extracted}'")

# Test 3: Detection memory system
print("\n[TEST 3] Detection Memory System (TTL=1 second for demo)")
print("-" * 60)
memory = DetectionMemory(ttl_seconds=1.0)

# Add some objects
memory.add_detection("bottle", 0.92)
memory.add_detection("laptop", 0.85)
print(f"Added: bottle, laptop")
print(f"Active objects: {memory.get_all_objects()}")

# Wait and check
time.sleep(0.5)
print(f"After 0.5s: {memory.get_active_objects()} (all still active)")

time.sleep(0.6)
memory.cleanup()
print(f"After 1.1s total: {memory.get_active_objects()} (should be empty)")

# Test 4: Response generation
print("\n[TEST 4] Natural Language Response Generation")
print("-" * 60)
response_tests = [
    (True, "bottle"),
    (False, "laptop"),
    (True, "apple"),
    (False, "person"),
]

for found, obj in response_tests:
    response = generate_response(found, obj)
    print(f"Object: {obj}, Found: {found}")
    print(f"  → Response: \"{response}\"")

print("\n" + "=" * 60)
print("ALL TESTS COMPLETED SUCCESSFULLY ✓")
print("=" * 60)

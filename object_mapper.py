"""
YOLO-World Lightweight Alternative Setup
For now, we'll enhance YOLOv8n with synonym mapping to get better detection accuracy
"""

# Create a lightweight object mapping system that works with YOLOv8n
OBJECT_ALIASES = {
    # Electronics
    'phone': ['cell phone', 'mobile', 'mobile phone', 'smartphone'],
    'laptop': ['computer', 'notebook', 'pc'],
    'monitor': ['tv', 'screen', 'display'],
    'mouse': ['pointer', 'input device'],
    'keyboard': ['input keyboard'],
    
    # Bottles & Containers  
    'bottle': ['water bottle', 'beverage', 'drink bottle'],
    'cup': ['mug', 'coffee cup', 'tea cup'],
    'bowl': ['container', 'dish'],
    
    # Furniture
    'chair': ['seat', 'seating'],
    'couch': ['sofa', 'couch sofa', 'seat'],
    'table': ['desk', 'work table'],
    'bed': ['cot'],
    
    # Clothing & Accessories
    'glasses': ['spectacles', 'eyeglasses', 'sunglasses'],
    'hat': ['cap', 'helmet'],
    'shoe': ['footwear', 'shoes'],
    
    # Food & Drink
    'book': ['notebook', 'journal'],
    'pizza': ['food'],
    
    # Animals
    'dog': ['puppy', 'canine'],
    'cat': ['kitten', 'feline'],
    'bird': ['parrot', 'pigeon'],
    
    # Vehicles
    'car': ['automobile', 'vehicle'],
    'bike': ['motorcycle', 'bicycle'],
    'bus': ['coach', 'vehicle'],
    'truck': ['lorry', 'transport'],
    
    # General
    'person': ['people', 'human'],
}

def find_matching_object(query, detected_objects):
    """
    Find matching object from detected_objects using query with synonym support
    
    Args:
        query: User query like "water bottle" or "cell phone"
        detected_objects: List of detected YOLO objects
    
    Returns:
        Matching object name or None
    """
    query_lower = query.lower()
    
    # Extract main words from query (remove 'a', 'the', 'on', 'with', etc.)
    stop_words = {'a', 'an', 'the', 'on', 'in', 'at', 'with', 'is', 'are', 'my', 'your'}
    query_words = [w for w in query_lower.split() if w not in stop_words]
    
    # Check direct matches first
    for obj in detected_objects:
        obj_lower = obj.lower()
        if obj_lower in query_lower or query_lower in obj_lower:
            return obj
    
    # Check alias matches
    for primary, aliases in OBJECT_ALIASES.items():
        # Check if query matches primary object
        if primary in query_lower:
            for obj in detected_objects:
                if obj.lower() == primary:
                    return obj
        
        # Check if query matches any alias
        for alias in aliases:
            if alias in query_lower:
                for obj in detected_objects:
                    if obj.lower() == primary:
                        return obj
    
    # Check partial word matches
    for obj in detected_objects:
        for word in query_words:
            if len(word) > 2 and word in obj.lower():
                return obj
    
    return None


def generate_response(query, found_object, confidence):
    """Generate natural language response"""
    
    if found_object:
        responses = [
            f"Yes, I can see a {found_object}.",
            f"Detected: {found_object}.",
            f"I found a {found_object} in the scene.",
            f"Yes, there's a {found_object}.",
        ]
        return responses[0]
    else:
        query_obj = query.replace('is there a ', '').replace('can you see', '').strip()
        responses = [
            f"No {query_obj} detected currently.",
            f"I don't see a {query_obj} right now.",
            f"No {query_obj} found.",
            "Not visible in current view.",
        ]
        return responses[0]


if __name__ == "__main__":
    print("OBJECT MAPPING SYSTEM")
    print("=" * 50)
    print()
    print("Features:")
    print("✓ Synonym matching (water bottle → bottle)")
    print("✓ Query parsing (removes extra words)")
    print("✓ Partial matching (laptop charger → laptop)")
    print("✓ Natural responses")
    print()
    
    # Test
    test_queries = [
        ("Can you see a water bottle", ["person", "bottle"]),
        ("Is there a cell phone", ["person", "phone"]),
        ("Can you see a notebook", ["book", "laptop"]),
        ("Do you see my spectacles", ["glasses"]),
    ]
    
    print("Test Queries:")
    print("-" * 50)
    for query, objects in test_queries:
        match = find_matching_object(query, objects)
        response = generate_response(query, match, 0.8 if match else 0)
        print(f"Query: {query}")
        print(f"Objects: {objects}")
        print(f"Match: {match}")
        print(f"Response: {response}")
        print()

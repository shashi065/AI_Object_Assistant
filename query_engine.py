"""
Smart Query Engine
Intelligent matching between user queries and detected objects
Supports natural language, synonyms, partial matches, and context
"""

class SmartQueryEngine:
    def __init__(self):
        # Expanded synonym database for universal matching
        self.synonyms = {
            "phone": ["cell phone", "mobile", "mobile phone", "smartphone", "device", "handset"],
            "laptop": ["computer", "notebook", "pc", "machine"],
            "monitor": ["screen", "tv", "display", "television"],
            "cup": ["mug", "coffee cup", "tea cup", "drinking glass"],
            "bottle": ["water bottle", "drink", "container", "flask"],
            "chair": ["seat", "seating", "bench"],
            "sofa": ["couch", "furniture", "couch sofa", "settee"],
            "dog": ["pet", "canine", "puppy", "animal"],
            "cat": ["pet", "feline", "kitten", "animal"],
            "bird": ["flying animal", "feathered creature"],
            "car": ["vehicle", "automobile", "transport"],
            "book": ["notebook", "journal", "reading material"],
            "glasses": ["spectacles", "eyewear", "goggles"],
            "keyboard": ["input device", "keys"],
            "mouse": ["input device", "pointer"],
            "speaker": ["audio", "sound"],
            "light": ["lamp", "bulb", "illumination"],
            "door": ["entrance", "exit"],
            "window": ["opening", "glass"],
            "plant": ["flower", "vegetation", "nature"],
            "food": ["meal", "dish", "eating"],
            "water": ["liquid", "drink", "beverage"],
            "person": ["human", "people", "someone"],
            "wall": ["surface", "structure"],
            "floor": ["ground", "surface"],
            "furniture": ["chair", "table", "sofa", "bed"],
        }
        
        # Stop words to ignore in queries
        self.stop_words = {
            "a", "an", "the", "is", "are", "was", "were", "be", "been",
            "on", "in", "at", "from", "to", "for", "with", "by", "about",
            "and", "or", "but", "not", "no", "yes", "can", "could", "would",
            "should", "will", "have", "has", "do", "does", "my", "your",
            "his", "her", "its", "this", "that", "these", "those", "i",
            "you", "he", "she", "it", "we", "they", "there", "where", "what",
            "when", "why", "how", "which", "who", "whom"
        }
        
        # Query history for context
        self.query_history = []
        self.detected_history = []
    
    def parse_query(self, query):
        """Parse query into meaningful words"""
        # Convert to lowercase
        query = query.lower()
        
        # Remove punctuation
        import string
        query = query.translate(str.maketrans('', '', string.punctuation))
        
        # Split into words
        words = query.split()
        
        # Filter out stop words
        keywords = [w for w in words if w not in self.stop_words and len(w) > 1]
        
        return keywords
    
    def find_matches(self, query, detected_objects):
        """Find matching objects from detected objects"""
        query_lower = query.lower()
        keywords = self.parse_query(query)
        
        matches = []
        
        # Direct match
        for obj in detected_objects:
            if obj.lower() in query_lower or query_lower in obj.lower():
                matches.append((obj, "exact", 1.0))
        
        # Synonym match
        for obj in detected_objects:
            obj_lower = obj.lower()
            for primary, synonyms in self.synonyms.items():
                if obj_lower == primary:
                    for synonym in synonyms:
                        if synonym in query_lower:
                            matches.append((obj, "synonym", 0.9))
        
        # Keyword match
        for obj in detected_objects:
            obj_lower = obj.lower()
            for keyword in keywords:
                if keyword in obj_lower or obj_lower in keyword:
                    if len(keyword) > 3:  # Only match substantial words
                        matches.append((obj, "keyword", 0.8))
        
        # Category match (broader)
        for obj in detected_objects:
            obj_lower = obj.lower()
            if "person" in keywords and obj_lower == "person":
                matches.append((obj, "category", 0.7))
            elif "animal" in keywords and obj_lower in ["dog", "cat", "bird"]:
                matches.append((obj, "category", 0.7))
            elif "furniture" in keywords and obj_lower in ["chair", "table", "bed", "sofa"]:
                matches.append((obj, "category", 0.7))
        
        # Remove duplicates and sort by confidence
        unique_matches = {}
        for obj, match_type, confidence in matches:
            if obj not in unique_matches:
                unique_matches[obj] = (match_type, confidence)
            else:
                # Keep highest confidence
                if confidence > unique_matches[obj][1]:
                    unique_matches[obj] = (match_type, confidence)
        
        # Sort by confidence
        sorted_matches = sorted(unique_matches.items(), key=lambda x: x[1][1], reverse=True)
        
        return sorted_matches
    
    def generate_response(self, query, detected_objects, found_objects=None):
        """Generate natural language response"""
        if found_objects is None:
            found_objects = self.find_matches(query, detected_objects)
        
        if not found_objects:
            # No matches
            query_obj = query.replace("is there a", "").replace("can you see", "").strip()
            return f"I don't see a {query_obj} right now."
        
        # One match
        if len(found_objects) == 1:
            obj_name = found_objects[0][0]
            confidence = found_objects[0][1][1]
            
            if confidence >= 0.9:
                return f"Yes, I can see a {obj_name}."
            elif confidence >= 0.7:
                return f"I found a {obj_name} in the scene."
            else:
                return f"There appears to be a {obj_name}."
        
        # Multiple matches
        object_names = [obj[0] for obj in found_objects[:3]]
        if len(found_objects) > 3:
            return f"I see {len(found_objects)} objects including: {', '.join(object_names[:3])}..."
        else:
            return f"I see: {', '.join(object_names)}."
    
    def add_context(self, query, detected_objects):
        """Add query to history for context awareness"""
        self.query_history.append(query)
        self.detected_history.append(detected_objects)
        
        # Keep only last 10
        if len(self.query_history) > 10:
            self.query_history.pop(0)
            self.detected_history.pop(0)
    
    def suggest_next_query(self):
        """Suggest next query based on current objects"""
        if self.detected_history:
            current_objects = self.detected_history[-1]
            if len(current_objects) > 0:
                return f"Try asking: 'How many {current_objects[0]}s are there?'"
        return "Ask me anything about what you see!"

if __name__ == "__main__":
    print("=== SMART QUERY ENGINE TEST ===\n")
    
    engine = SmartQueryEngine()
    
    # Test 1: Direct match
    print("TEST 1: Direct Match")
    detected = ["person", "dog", "cat", "table"]
    query = "Can you see a dog?"
    matches = engine.find_matches(query, detected)
    response = engine.generate_response(query, detected, matches)
    print(f"Query: {query}")
    print(f"Detected: {detected}")
    print(f"Response: {response}\n")
    
    # Test 2: Synonym match
    print("TEST 2: Synonym Match")
    query = "Can you see my mobile?"
    matches = engine.find_matches(query, detected + ["phone"])
    response = engine.generate_response(query, detected + ["phone"], matches)
    print(f"Query: {query}")
    print(f"Response: {response}\n")
    
    # Test 3: Partial match
    print("TEST 3: Partial Match")
    query = "Is there a water bottle?"
    matches = engine.find_matches(query, ["person", "bottle", "table"])
    response = engine.generate_response(query, ["person", "bottle", "table"], matches)
    print(f"Query: {query}")
    print(f"Response: {response}\n")
    
    # Test 4: No match
    print("TEST 4: No Match")
    query = "Do you see an elephant?"
    matches = engine.find_matches(query, ["person", "dog", "table"])
    response = engine.generate_response(query, ["person", "dog", "table"], matches)
    print(f"Query: {query}")
    print(f"Response: {response}\n")
    
    # Test 5: Multiple objects
    print("TEST 5: Multiple Objects")
    query = "What do you see?"
    detected = ["person", "dog", "cat", "table", "chair", "phone"]
    matches = engine.find_matches(query, detected)
    response = engine.generate_response(query, detected, matches)
    print(f"Query: {query}")
    print(f"Response: {response}")

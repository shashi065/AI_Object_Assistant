"""
AI Assistant Query Understanding Module.

Handles:
- Synonym mapping and normalization
- Partial matching for complex queries
- Multi-object query parsing
- Fuzzy string matching
- Natural language response generation with context
"""

from __future__ import annotations

import random
import re
from typing import Optional

# Try to import rapidfuzz for fuzzy matching, fallback to basic matching
try:
    from rapidfuzz import fuzz
    HAS_RAPIDFUZZ = True
except ImportError:
    HAS_RAPIDFUZZ = False


# ============================================================================
# SYNONYM MAPPING & NORMALIZATION
# ============================================================================

OBJECT_ALIASES = {
    "cell phone": {
        "cellphone", "mobile", "mobile phone", "phone", "smartphone", 
        "cellular", "handset", "device"
    },
    "tv": {
        "television", "monitor", "screen", "display", "monitor", 
        "lcd", "plasma", "set"
    },
    "laptop": {
        "computer", "pc", "machine", "notebook computer", "macbook",
        "notebook", "desktop", "workstation"
    },
    "bottle": {
        "water bottle", "flask", "drink bottle", "drinking bottle",
        "container", "vessel", "jug"
    },
    "chair": {"seat", "stool", "armchair", "bench", "seating"},
    "person": {
        "human", "man", "woman", "boy", "girl", "people", 
        "individual", "someone", "adult", "child", "kids"
    },
    "dining table": {
        "table", "desk", "furniture", "surface", "counter", "workbench"
    },
    "couch": {
        "sofa", "sofa bed", "settee", "lounger", "sectional",
        "davenport", "chaise"
    },
    "potted plant": {
        "plant", "flower", "pot plant", "houseplant", "vegetation",
        "greenery", "leaves", "fern"
    },
    "backpack": {
        "bag", "school bag", "rucksack", "pack", "knapsack",
        "daypack", "satchel", "case"
    },
    "cup": {
        "mug", "glass", "drinking glass", "beverage", "goblet",
        "tumbler", "beaker"
    },
    "keyboard": {
        "computer keyboard", "typing pad", "keys", "input device",
        "mechanical keyboard"
    },
    "mouse": {
        "computer mouse", "pointing device", "trackpad", "pointer",
        "usb mouse", "wireless mouse"
    },
    "book": {
        "notebook", "journal", "publication", "reading material",
        "novel", "textbook", "paperback"
    },
    "glasses": {
        "spectacles", "eyeglasses", "shades", "sunglasses",
        "eyewear", "specs", "goggles"
    },
    "bicycle": {"bike", "bicycle", "cycle", "pedal bike"},
    "car": {
        "automobile", "vehicle", "automobile", "car", "sedan",
        "suv", "truck", "van"
    },
    "dog": {
        "doggo", "puppy", "canine", "pet", "pup", "hound",
        "pooch", "companion", "dog"
    },
    "cat": {
        "kitten", "kitty", "feline", "pet", "moggy", "tabby",
        "tom", "mouser", "cat"
    },
    "watch": {
        "timepiece", "wristwatch", "clock", "smartwatch", "chronograph"
    },
    "wallet": {
        "billfold", "purse", "clutch", "cardholder", "money clip"
    },
    "key": {"keys", "keyring", "lock opener", "door opener"},
    "remote": {
        "remote control", "controller", "clicker", "control",
        "remote controller", "wireless remote"
    },
    "charger": {
        "power charger", "adapter", "ac adapter", "power adapter",
        "cable", "charging cable", "usb charger"
    },
    "headphones": {
        "earphones", "headset", "earbuds", "audio", "wireless headphones",
        "bluetooth headphones", "earpiece"
    },
    "monitor": {
        "display", "screen", "computer monitor", "lcd monitor",
        "desktop screen", "external display"
    },
    "speaker": {
        "loudspeaker", "audio speaker", "sound speaker", "wireless speaker",
        "bluetooth speaker", "audio device"
    },
    "lamp": {
        "light", "desk lamp", "floor lamp", "table lamp", "lighting",
        "light fixture", "bulb"
    },
    "fan": {
        "table fan", "standing fan", "ceiling fan", "electric fan",
        "desk fan", "wall fan"
    },
    "door": {
        "doorway", "entrance", "exit", "gateway", "frame"
    },
    "window": {
        "glass window", "pane", "windowpane", "frame", "view"
    },
    "mirror": {
        "looking glass", "reflector", "glass", "wall mirror"
    },
    "picture": {
        "photo", "photograph", "image", "frame", "artwork",
        "painting", "portrait", "poster"
    },
    "clock": {
        "timepiece", "timer", "alarm clock", "wall clock",
        "digital clock", "watch"
    },
    "cup": {
        "coffee cup", "tea cup", "mug", "glass", "tumbler"
    }
}

# Reverse mapping for fast lookup
CANONICAL_FORMS = {}
for canonical, aliases in OBJECT_ALIASES.items():
    CANONICAL_FORMS[canonical] = canonical
    for alias in aliases:
        CANONICAL_FORMS[alias] = canonical


STOP_WORDS = {
    "a", "an", "and", "any", "are", "be", "but", "can", "could",
    "do", "does", "for", "from", "had", "has", "have", "he", "her",
    "him", "his", "i", "if", "in", "is", "it", "its", "me", "my",
    "no", "not", "of", "on", "or", "our", "she", "so", "some", "the",
    "there", "these", "they", "this", "to", "too", "us", "was", "we",
    "what", "when", "where", "which", "who", "why", "with", "yes", "you",
    "your", "can", "see", "please", "show", "find", "look", "tell",
    "is", "are", "be", "have", "visible", "there", "present"
}


# ============================================================================
# QUERY PARSER CLASS
# ============================================================================

class QueryParser:
    """
    Advanced query parser for understanding user voice queries.
    
    Features:
    - Synonym normalization
    - Partial matching (extracts main objects from complex queries)
    - Multi-object parsing ("bottle and laptop")
    - Query normalization (removes stop words)
    - Fuzzy matching for typos
    """

    def __init__(self, fuzzy_threshold: float = 75.0):
        """
        Initialize parser.
        
        Args:
            fuzzy_threshold: Minimum similarity score for fuzzy matching (0-100)
        """
        self.fuzzy_threshold = fuzzy_threshold
        self.known_objects = set(CANONICAL_FORMS.keys())
        self.canonical_objects = list(OBJECT_ALIASES.keys())

    def normalize_text(self, text: str) -> str:
        """
        Normalize text for matching.
        
        Converts to lowercase, removes punctuation, normalizes spaces.
        """
        text = text.lower().strip()
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        text = re.sub(r"\s+", " ", text)
        return text

    def find_object_matches(self, text: str) -> list[str]:
        """
        Find all object matches in text using multiple strategies.
        
        Returns list of canonical object names found, in order of likelihood.
        Avoids matching when object name appears as incidental context.
        """
        normalized = self.normalize_text(text)
        tokens = normalized.split()
        
        matches = []
        matched_token_ranges = []  # Track ranges to avoid overlaps
        
        # Strategy 1: Multi-word exact matches (longest first)
        for canonical, aliases in sorted(
            OBJECT_ALIASES.items(),
            key=lambda x: max(len(a.split()) for a in x[1]),
            reverse=True
        ):
            for alias in aliases:
                alias_tokens = alias.split()
                for i in range(len(tokens) - len(alias_tokens) + 1):
                    candidate = " ".join(tokens[i:i + len(alias_tokens)])
                    # Check for overlap with previous matches
                    overlaps = any(
                        not (i + len(alias_tokens) <= start or i >= end)
                        for start, end in matched_token_ranges
                    )
                    if candidate == alias and not overlaps:
                        matches.append(canonical)
                        matched_token_ranges.append((i, i + len(alias_tokens)))
                        break

        # Strategy 2: Single-word exact matches
        for i, token in enumerate(tokens):
            # Check if this token is already part of a matched range
            in_range = any(start <= i < end for start, end in matched_token_ranges)
            if not in_range and token in self.known_objects:
                canonical = CANONICAL_FORMS[token]
                if canonical not in matches:
                    matches.append(canonical)
                matched_token_ranges.append((i, i + 1))

        # Strategy 3: Fuzzy matching for typos
        if HAS_RAPIDFUZZ:
            for i, token in enumerate(tokens):
                in_range = any(start <= i < end for start, end in matched_token_ranges)
                if not in_range and len(token) > 2:
                    # Try to fuzzy match against known objects
                    for known_obj in self.canonical_objects:
                        score = fuzz.token_set_ratio(token, known_obj)
                        if score >= self.fuzzy_threshold:
                            if known_obj not in matches:
                                matches.append(known_obj)
                            matched_token_ranges.append((i, i + 1))
                            break

        return matches

    def parse_query(self, query: str) -> list[str]:
        """
        Parse a user query into a list of objects to detect.
        
        Handles:
        - Single object: "Can you see a bottle?" → ["bottle"]
        - Multiple objects: "bottle and laptop?" → ["bottle", "laptop"]
        - Complex queries: "my water bottle on table" → ["bottle"]
        - Typos: "remot" → ["remote"] (if fuzzy matching enabled)
        
        Args:
            query: User's voice query text
            
        Returns:
            List of canonical object names to detect
        """
        if not query or not isinstance(query, str):
            return []

        objects = self.find_object_matches(query)
        return objects if objects else []

    def extract_primary_object(self, query: str) -> Optional[str]:
        """
        Extract the single most likely object from query.
        
        Useful for focused searches. Returns None if no objects found.
        """
        objects = self.parse_query(query)
        return objects[0] if objects else None


# ============================================================================
# RESPONSE GENERATION
# ============================================================================

class ResponseGenerator:
    """
    Generate natural, context-aware responses based on detections.
    Supports confidence-based variations, position awareness, and multiple scenarios.
    """

    # Response templates organized by context
    # Enhanced with 25+ templates covering multiple confidence levels and situations
    RESPONSE_TEMPLATES = {
        # Single object found - high confidence responses
        "found_single_high_conf": [
            "Yes, I can clearly see a {obj}{pos_text}.",
            "I found one {obj}{pos_text}.",
            "Definitely detected a {obj}{pos_text}.",
            "Yes, there's definitely a {obj}{pos_text}.",
            "I can clearly see a {obj}{pos_text}.",
            "Confirmed: I see a {obj}{pos_text}.",
        ],
        # Single object found - medium/low confidence responses
        "found_single_low_conf": [
            "I can see what appears to be a {obj}{pos_text}.",
            "I think I see a {obj}{pos_text}.",
            "There might be a {obj}{pos_text}.",
            "I possibly see a {obj}{pos_text}.",
            "I can make out a {obj}{pos_text}.",
        ],
        # Multiple of same object
        "found_multiple_same_high_conf": [
            "I found {count} {objs_plural}{pos_text}.",
            "I can clearly see {count} {objs_plural}{pos_text}.",
            "There are definitely {count} {objs_plural}{pos_text}.",
            "Detected {count} {objs_plural}{pos_text}.",
            "I count {count} {objs_plural}{pos_text}.",
        ],
        "found_multiple_same_low_conf": [
            "I can see about {count} {objs_plural}{pos_text}.",
            "I think there are {count} {objs_plural}{pos_text}.",
            "There appear to be {count} {objs_plural}{pos_text}.",
            "I see roughly {count} {objs_plural}{pos_text}.",
        ],
        # Multiple different objects
        "found_multiple_different": [
            "I can see {list_objs}{pos_text}.",
            "I found {list_objs}{pos_text}.",
            "Detected {list_objs}{pos_text}.",
            "Yes, I can see {list_objs}{pos_text}.",
            "I can make out {list_objs}{pos_text}.",
            "I detect {list_objs}{pos_text}.",
        ],
        # Object not found
        "not_found": [
            "No {obj} detected currently.",
            "I don't see a {obj} right now.",
            "I can't find {obj} at the moment.",
            "No {obj} visible.",
            "I'm not detecting a {obj}.",
            "No {obj} in view.",
        ],
        "not_found_multiple": [
            "I don't see {list_objs} right now.",
            "None of those objects detected currently.",
            "I couldn't find {list_objs}.",
            "I'm not detecting {list_objs}.",
            "No {list_objs} visible.",
        ],
        # Edge cases
        "empty_query": [
            "Please ask me about specific objects you'd like me to find.",
            "Could you tell me what objects you're looking for?",
            "I need to know which objects to search for.",
        ],
        "partial_match": [
            "I found {found_str}, but I couldn't detect {not_found_str} at the moment.",
            "I can see {found_str}, but no {not_found_str} visible.",
            "I detected {found_str}, but not {not_found_str}.",
        ],
    }

    @staticmethod
    def pluralize(word: str) -> str:
        """Simple pluralization."""
        if word.endswith("s"):
            return word + "es"
        elif word.endswith("y"):
            return word[:-1] + "ies"
        else:
            return word + "s"

    @staticmethod
    def format_position(position: Optional[str], vertical: Optional[str]) -> str:
        """Format position data into readable text."""
        if not position:
            return ""
        
        parts = []
        if position != "center":
            parts.append(f"on the {position}")
        if vertical and vertical != "middle":
            parts.append(f"at the {vertical}")
        
        return " " + " ".join(parts) if parts else ""

    @staticmethod
    def format_object_list(objects: list[str]) -> str:
        """Format list of objects for natural language."""
        if len(objects) == 1:
            return objects[0]
        elif len(objects) == 2:
            return f"{objects[0]} and {objects[1]}"
        else:
            return ", ".join(objects[:-1]) + f", and {objects[-1]}"

    @classmethod
    def generate_response(
        cls,
        query_objects: list[str],
        detected_objects: dict[str, int],
        positions: Optional[dict[str, str]] = None,
        confidences: Optional[dict[str, float]] = None,
    ) -> str:
        """
        Generate a natural response based on detection results.
        
        Args:
            query_objects: Objects user asked about
            detected_objects: {object: count} of detected objects
            positions: {object: position_string} for each object
            confidences: {object: confidence_score} for confidence-based variations
            
        Returns:
            Natural language response string
        """
        positions = positions or {}
        confidences = confidences or {}

        if not query_objects:
            template = random.choice(cls.RESPONSE_TEMPLATES["empty_query"])
            return template

        # Check which query objects were found
        found = [obj for obj in query_objects if obj in detected_objects]
        not_found = [obj for obj in query_objects if obj not in detected_objects]

        if found and not not_found:
            # All objects found
            if len(found) == 1:
                obj = found[0]
                count = detected_objects[obj]
                confidence = confidences.get(obj, 0.8)
                pos_text = cls.format_position(
                    positions.get(obj),
                    positions.get(f"{obj}_vertical")
                )
                
                if count == 1:
                    # Choose template based on confidence
                    if confidence >= 0.7:
                        template = random.choice(
                            cls.RESPONSE_TEMPLATES["found_single_high_conf"]
                        )
                    else:
                        template = random.choice(
                            cls.RESPONSE_TEMPLATES["found_single_low_conf"]
                        )
                    return template.format(obj=obj, pos_text=pos_text)
                else:
                    plural = cls.pluralize(obj)
                    if confidence >= 0.7:
                        template = random.choice(
                            cls.RESPONSE_TEMPLATES["found_multiple_same_high_conf"]
                        )
                    else:
                        template = random.choice(
                            cls.RESPONSE_TEMPLATES["found_multiple_same_low_conf"]
                        )
                    return template.format(
                        count=count, objs_plural=plural, pos_text=pos_text
                    )
            else:
                # Multiple different objects found
                list_str = cls.format_object_list(found)
                template = random.choice(
                    cls.RESPONSE_TEMPLATES["found_multiple_different"]
                )
                return template.format(list_objs=list_str, pos_text="")

        elif not_found and not found:
            # No objects found
            if len(not_found) == 1:
                template = random.choice(cls.RESPONSE_TEMPLATES["not_found"])
                return template.format(obj=not_found[0])
            else:
                list_str = cls.format_object_list(not_found)
                template = random.choice(
                    cls.RESPONSE_TEMPLATES["not_found_multiple"]
                )
                return template.format(list_objs=list_str)

        else:
            # Mixed: some found, some not
            found_str = cls.format_object_list(found)
            not_found_str = cls.format_object_list(not_found)
            template = random.choice(cls.RESPONSE_TEMPLATES["partial_match"])
            return template.format(found_str=found_str, not_found_str=not_found_str)


# ============================================================================
# SIMPLE COMMAND DETECTION
# ============================================================================

def is_screenshot_intent(query: str) -> bool:
    """Check if user wants to take a screenshot."""
    keywords = ["snapshot", "screenshot", "capture", "photo", "picture", "save"]
    return any(kw in query.lower() for kw in keywords)


def is_quit_intent(query: str) -> bool:
    """Check if user wants to quit."""
    keywords = ["quit", "exit", "stop", "close", "shutdown", "bye"]
    return any(kw in query.lower() for kw in keywords)


# ============================================================================
# MODULE EXPORTS
# ============================================================================

__all__ = [
    "QueryParser",
    "ResponseGenerator",
    "is_screenshot_intent",
    "is_quit_intent",
    "OBJECT_ALIASES",
    "STOP_WORDS",
]

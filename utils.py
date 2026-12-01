from __future__ import annotations

import re
import time
from collections import Counter, deque
from typing import Iterable


STOP_WORDS = {
    "a",
    "an",
    "any",
    "are",
    "can",
    "could",
    "do",
    "does",
    "have",
    "i",
    "in",
    "is",
    "me",
    "please",
    "present",
    "see",
    "show",
    "shown",
    "the",
    "there",
    "this",
    "visible",
    "you",
}

OBJECT_ALIASES = {
    "cell phone": {"cellphone", "mobile", "mobile phone", "phone", "smartphone", "cellular"},
    "tv": {"television", "monitor", "screen", "display"},
    "laptop": {"computer", "pc", "machine", "notebook computer"},
    "bottle": {"water bottle", "flask", "drink bottle", "drinking bottle"},
    "chair": {"seat", "stool"},
    "person": {"human", "man", "woman", "boy", "girl", "people", "individual", "someone"},
    "dining table": {"table", "desk", "furniture", "surface"},
    "couch": {"sofa", "sofa bed", "settee", "lounger"},
    "potted plant": {"plant", "flower", "pot plant", "houseplant", "vegetation"},
    "backpack": {"bag", "school bag", "rucksack", "pack", "knapsack"},
    "cup": {"mug", "glass", "drinking glass", "beverage"},
    "keyboard": {"computer keyboard", "typing pad"},
    "mouse": {"computer mouse", "pointing device"},
    "book": {"notebook", "journal", "publication", "reading material"},
    "glasses": {"spectacles", "eyeglasses", "shades", "sunglasses"},
    "fan": {"table fan", "standing fan", "ceiling fan", "electric fan"},
    "bicycle": {"bike", "bicycle"},
    "car": {"automobile", "vehicle", "vehicle"},
    "dog": {"doggo", "puppy", "canine", "pet"},
    "cat": {"kitten", "kitty", "feline", "pet"},
}


class FPSCounter:
    """Small rolling FPS helper for stable display."""

    def __init__(self, window_size: int = 20) -> None:
        self.timestamps: deque[float] = deque(maxlen=window_size)

    def update(self) -> float:
        now = time.perf_counter()
        self.timestamps.append(now)
        if len(self.timestamps) < 2:
            return 0.0

        elapsed = self.timestamps[-1] - self.timestamps[0]
        if elapsed <= 0:
            return 0.0
        return (len(self.timestamps) - 1) / elapsed


def normalize_text(text: str) -> str:
    """Normalize labels and spoken text for simple matching."""
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text


def normalize_object_name(name: str) -> str:
    normalized = normalize_text(name)
    for canonical, aliases in OBJECT_ALIASES.items():
        if normalized == canonical or normalized in aliases:
            return canonical
    return normalized


def extract_query_object(query: str, known_objects: Iterable[str]) -> str:
    """
    Find the most likely object name in a natural spoken query.
    
    Handles complex queries like "is there a laptop charger" or "water bottle on table".
    Matches longest candidate first to avoid false positives.
    
    Returns the extracted object name, which can be used as a detection prompt.
    """
    normalized_query = normalize_text(query)
    normalized_known = [normalize_object_name(obj) for obj in known_objects]

    candidates = set(normalized_known)
    for canonical, aliases in OBJECT_ALIASES.items():
        candidates.add(canonical)
        candidates.update(aliases)

    longest_first = sorted(candidates, key=len, reverse=True)
    for candidate in longest_first:
        if candidate and candidate in normalized_query:
            return normalize_object_name(candidate)

    tokens = [
        token
        for token in normalized_query.split()
        if token not in STOP_WORDS and len(token) > 1
    ]
    if not tokens:
        return ""

    counts = Counter(tokens)
    return normalize_object_name(counts.most_common(1)[0][0])


def get_detection_prompt(query: str) -> str:
    """
    Extract the object name from a query to use as a YOLO-World detection prompt.
    
    This enables dynamic object detection based on what the user asks.
    
    Args:
        query: User's spoken or typed query (e.g., "Can you see a shoe?")
    
    Returns:
        The object name to search for (e.g., "shoe")
    """
    return extract_query_object(query, [])


def match_query_to_detections(query: str, detected_objects: Iterable[str]) -> tuple[bool, str]:
    """Match a query object against the latest stable detection labels."""
    detected = {normalize_object_name(obj) for obj in detected_objects}
    requested = extract_query_object(query, detected)
    if not requested:
        return False, "object"

    if requested in detected:
        return True, requested

    for detected_name in detected:
        if requested in detected_name or detected_name in requested:
            return True, detected_name

    return False, requested


def format_object_summary(objects: Iterable[str], limit: int = 8) -> str:
    unique = sorted(set(objects))
    if not unique:
        return "No stable objects"
    if len(unique) > limit:
        shown = ", ".join(unique[:limit])
        return f"{shown}, +{len(unique) - limit} more"
    return ", ".join(unique)


def generate_response(found: bool, object_name: str) -> str:
    """
    Generate a natural language response for query results.
    
    Args:
        found: Whether the object was detected
        object_name: The object name being queried
    
    Returns:
        Natural language response
    """
    clean_name = object_name.lower().strip()
    
    if found:
        article = "an" if clean_name[0] in "aeiou" else "a"
        responses = [
            f"Yes, I can see {article} {clean_name}.",
            f"Yes, {article} {clean_name} is visible.",
            f"I can detect {article} {clean_name}.",
            f"Yes, {clean_name} is currently detected.",
        ]
        return responses[sum(ord(c) for c in clean_name) % len(responses)]
    else:
        responses = [
            f"No {clean_name} detected currently.",
            f"I don't see {article if clean_name[0] in 'aeiou' else 'a'} {clean_name}.",
            f"{clean_name.capitalize()} is not visible right now.",
            f"No {clean_name} found in the current frame.",
        ]
        return responses[sum(ord(c) for c in clean_name) % len(responses)]

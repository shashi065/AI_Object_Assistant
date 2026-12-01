"""Time-based detection memory to smooth out temporary frame drops."""

from __future__ import annotations

import time
from collections import defaultdict
from dataclasses import dataclass
from typing import Iterable


@dataclass
class MemoryEntry:
    """Single object in memory with timestamp."""

    label: str
    timestamp: float
    confidence: float = 0.0


class DetectionMemory:
    """
    Maintains a time-based cache of detected objects.
    
    Objects persist for a configurable TTL even if not detected in current frame.
    This smooths out temporary frame drops and reduces flickering.
    """

    def __init__(self, ttl_seconds: float = 3.0) -> None:
        """
        Initialize memory.
        
        Args:
            ttl_seconds: How long to keep objects (default 3 seconds)
        """
        self.ttl = ttl_seconds
        self.memory: dict[str, MemoryEntry] = {}

    def add_detection(self, label: str, confidence: float = 0.0) -> None:
        """
        Add or update a detected object in memory.
        
        Args:
            label: Object class name
            confidence: Detection confidence (0-1)
        """
        self.memory[label] = MemoryEntry(
            label=label,
            timestamp=time.time(),
            confidence=confidence,
        )

    def add_detections(self, labels: Iterable[str]) -> None:
        """Add multiple detections at once."""
        now = time.time()
        for label in labels:
            if label not in self.memory:
                self.memory[label] = MemoryEntry(label=label, timestamp=now)
            else:
                self.memory[label].timestamp = now

    def get_all_objects(self) -> list[str]:
        """
        Get all objects currently in memory (including expired).
        
        Returns:
            Sorted list of object names
        """
        return sorted(self.memory.keys())

    def get_active_objects(self) -> list[str]:
        """
        Get objects that haven't expired yet.
        
        Returns:
            Sorted list of non-expired object names
        """
        now = time.time()
        active = [
            label
            for label, entry in self.memory.items()
            if now - entry.timestamp < self.ttl
        ]
        return sorted(active)

    def cleanup(self) -> None:
        """Remove expired entries from memory."""
        now = time.time()
        expired = [
            label
            for label, entry in self.memory.items()
            if now - entry.timestamp >= self.ttl
        ]
        for label in expired:
            del self.memory[label]

    def clear(self) -> None:
        """Clear all memory."""
        self.memory.clear()

    def get_age(self, label: str) -> float:
        """Get how many seconds ago an object was last detected."""
        if label not in self.memory:
            return float("inf")
        return time.time() - self.memory[label].timestamp

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from typing import Deque, Iterable
import time
import os

# Suppress PyTorch warnings and optimize CPU usage
os.environ['PYTORCH_ENABLE_MPS_FALLBACK'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import cv2
import numpy as np

from object_memory import DetectionMemory

_YOLO = None
_YOLO_WORLD = None


def _load_ultralytics():
    """Import Ultralytics only when the detector is created."""
    global _YOLO, _YOLO_WORLD
    if _YOLO is not None and _YOLO_WORLD is not None:
        return _YOLO, _YOLO_WORLD

    started = time.perf_counter()
    print("  Loading PyTorch/Ultralytics libraries... this can take 20-60 seconds", flush=True)
    try:
        from ultralytics import YOLO, YOLOWorld
    except ImportError as e:
        print(f"  Error importing YOLO: {e}")
        print("  Please run: python fix_pytorch.py")
        raise

    elapsed = time.perf_counter() - started
    print(f"  Libraries loaded in {elapsed:.1f}s", flush=True)
    _YOLO = YOLO
    _YOLO_WORLD = YOLOWorld
    return YOLO, YOLOWorld


@dataclass(frozen=True)
class Detection:
    """Single object detection returned by YOLO."""

    label: str
    confidence: float
    box: tuple[int, int, int, int]


class ObjectDetector:
    """
    Flexible object detector supporting both standard YOLOv8 (fixed COCO classes)
    and YOLO-World (open-vocabulary detection with text prompts).
    """

    def __init__(
        self,
        model_name: str = "yolov8n.pt",
        confidence_threshold: float = 0.45,
        history_size: int = 8,
        stable_min_count: int = 2,
        memory_ttl: float = 3.0,
        enable_yolo_world: bool = True,
        default_prompts: list[str] | None = None,
        prompt_timeout: float = 10.0,
    ) -> None:
        """
        Initialize detector.
        
        Args:
            model_name: Model file (e.g., "yolov8n.pt", "yolov8n-world.pt")
            confidence_threshold: Min confidence for detections
            history_size: Frames to track for stability
            stable_min_count: Min frames for object to be "stable"
            memory_ttl: Seconds to keep objects in memory
            enable_yolo_world: Try YOLO-World detection with text prompts
            default_prompts: List of default prompt texts for YOLO-World
            prompt_timeout: Seconds before custom prompt expires
        """
        self.model_name = model_name
        self.enable_yolo_world = enable_yolo_world and self._is_yolo_world_model(model_name)
        YOLO, YOLOWorld = _load_ultralytics()
        print(f"  Loading model weights: {model_name}", flush=True)
        started = time.perf_counter()
        self.model = YOLOWorld(model_name) if self.enable_yolo_world else YOLO(model_name)
        print(f"  Model ready in {time.perf_counter() - started:.1f}s", flush=True)
        self.confidence_threshold = confidence_threshold
        self.stable_min_count = stable_min_count
        self.history: Deque[list[str]] = deque(maxlen=history_size)
        self.last_detections: list[Detection] = []
        self.memory = DetectionMemory(ttl_seconds=memory_ttl)
        
        # YOLO-World settings
        self.default_prompts = default_prompts or []
        self.current_prompts = self.default_prompts.copy()
        self.prompt_set_time = 0.0
        self.prompt_timeout = prompt_timeout
        self.use_text_prompts = self.enable_yolo_world and bool(self.current_prompts)
        self._applied_prompt_key = ""

        if self.use_text_prompts:
            self._apply_yolo_world_prompts()

    @staticmethod
    def _is_yolo_world_model(model_name: str) -> bool:
        """Check if model is a YOLO-World variant."""
        return "world" in model_name.lower()

    def set_prompt(self, prompt: str | list[str]) -> None:
        """
        Set a custom detection prompt (YOLO-World only).
        
        Args:
            prompt: Single prompt string or list of prompts
            
        Example:
            detector.set_prompt("shoe")  # Search for shoes
            detector.set_prompt(["shoe", "key"])  # Search for shoes or keys
        """
        if not self.enable_yolo_world:
            return  # Silently ignore if not using YOLO-World
        
        if isinstance(prompt, str):
            self.current_prompts = [prompt]
        else:
            self.current_prompts = list(prompt) if prompt else self.default_prompts.copy()
        
        self.prompt_set_time = time.time()
        self.use_text_prompts = bool(self.current_prompts)
        self._apply_yolo_world_prompts()

    def _apply_yolo_world_prompts(self) -> None:
        """Apply YOLO-World classes using the official set_classes API."""
        if not self.enable_yolo_world or not self.current_prompts:
            return

        prompts = [item.strip().lower() for item in self.current_prompts if item and item.strip()]
        prompt_key = "|".join(prompts)
        if not prompts or prompt_key == self._applied_prompt_key:
            return

        started = time.perf_counter()
        print(f"  Applying {len(prompts)} YOLO-World text prompts...", flush=True)
        self.model.set_classes(prompts)
        self._applied_prompt_key = prompt_key
        print(f"  Text prompts ready in {time.perf_counter() - started:.1f}s", flush=True)

    def _should_reset_prompt(self) -> bool:
        """Check if custom prompt has expired."""
        if not self.enable_yolo_world or not self.default_prompts:
            return False
        
        elapsed = time.time() - self.prompt_set_time
        return elapsed > self.prompt_timeout

    def detect(self, frame: np.ndarray) -> list[Detection]:
        """Run detection and return filtered detections."""
        # Reset prompt if expired
        if self._should_reset_prompt():
            self.current_prompts = self.default_prompts.copy()
            self.use_text_prompts = bool(self.current_prompts)
            self._apply_yolo_world_prompts()

        try:
            # Build prediction kwargs
            pred_kwargs = {
                "conf": self.confidence_threshold,
                "verbose": False,
                "imgsz": 640,
            }
            
            results = self.model.predict(frame, **pred_kwargs)
        except Exception as e:
            print(f"Detection error: {e}")
            return []

        detections: list[Detection] = []
        for result in results:
            names = result.names
            for box in result.boxes:
                confidence = float(box.conf[0])
                class_id = int(box.cls[0])
                
                # Get label from model names or use text prompt if available
                if isinstance(names, dict):
                    label = str(names.get(class_id, f"object_{class_id}")).lower()
                else:
                    label = str(names[class_id] if class_id < len(names) else f"object_{class_id}").lower()
                
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
                detections.append(
                    Detection(
                        label=label,
                        confidence=confidence,
                        box=(x1, y1, x2, y2),
                    )
                )

        self.last_detections = detections
        detection_labels = [item.label for item in detections]
        
        self.memory.add_detections(detection_labels)
        self.memory.cleanup()
        
        self.history.append(detection_labels)
        return detections

    def get_stable_objects(self) -> list[str]:
        """Return object names that persist across recent frames."""
        counts: Counter[str] = Counter()
        for labels in self.history:
            counts.update(set(labels))

        stable = [
            label
            for label, count in counts.items()
            if count >= self.stable_min_count
        ]
        return sorted(stable)

    def get_all_detected_objects(self) -> list[str]:
        """
        Return all currently detected objects from both current frame and memory.
        
        This combines immediate detections with the memory buffer to handle
        temporary frame drops and provide a more stable object list.
        """
        current = set(item.label for item in self.last_detections)
        remembered = set(self.memory.get_active_objects())
        return sorted(current | remembered)

    def get_current_prompt(self) -> str:
        """Get currently active detection prompt (for UI display)."""
        if not self.enable_yolo_world or not self.current_prompts:
            return "Standard COCO detection"
        return ", ".join(self.current_prompts[:3]) + (
            f", +{len(self.current_prompts) - 3} more" 
            if len(self.current_prompts) > 3 
            else ""
        )

    @staticmethod
    def draw_detections(frame: np.ndarray, detections: Iterable[Detection]) -> np.ndarray:
        """Draw readable bounding boxes and labels on a frame."""
        output = frame.copy()
        for detection in detections:
            x1, y1, x2, y2 = detection.box
            color = _color_for_label(detection.label)
            label_text = f"{detection.label} {detection.confidence:.2f}"

            _draw_box_with_corners(output, x1, y1, x2, y2, color)
            text_size, baseline = cv2.getTextSize(
                label_text,
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                2,
            )
            text_width, text_height = text_size
            label_y1 = max(0, y1 - text_height - baseline - 8)
            label_y2 = max(text_height + baseline + 8, y1)

            label_overlay = output.copy()
            cv2.rectangle(label_overlay, (x1, label_y1), (x1 + text_width + 14, label_y2), color, -1)
            cv2.addWeighted(label_overlay, 0.82, output, 0.18, 0, output)
            cv2.putText(
                output,
                label_text,
                (x1 + 7, label_y2 - baseline - 4),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 255, 255),
                2,
                cv2.LINE_AA,
            )

        return output

    def get_object_position(
        self,
        detection: Detection,
        frame_width: int,
        frame_height: int,
    ) -> dict[str, str]:
        """
        Calculate object position in frame (6-zone system).
        
        Returns:
            {"horizontal": "left"/"center"/"right", "vertical": "top"/"middle"/"bottom"}
        """
        x1, y1, x2, y2 = detection.box
        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2
        
        # Horizontal zones
        h_third = frame_width / 3
        if center_x < h_third:
            horizontal = "left"
        elif center_x < 2 * h_third:
            horizontal = "center"
        else:
            horizontal = "right"
        
        # Vertical zones
        v_third = frame_height / 3
        if center_y < v_third:
            vertical = "top"
        elif center_y < 2 * v_third:
            vertical = "middle"
        else:
            vertical = "bottom"
        
        return {
            "horizontal": horizontal,
            "vertical": vertical,
        }

    def get_detections_summary(
        self,
        detections: list[Detection],
        frame_width: int,
        frame_height: int,
    ) -> dict:
        """
        Get summary of detections with counts and positions.
        
        Returns:
            {
                "object_name": {
                    "count": int,
                    "confidence_avg": float,
                    "positions": ["left", "center", ...]
                }
            }
        """
        summary: dict = {}
        
        for detection in detections:
            label = detection.label
            if label not in summary:
                summary[label] = {
                    "count": 0,
                    "confidence_avg": 0.0,
                    "positions": [],
                    "detections": [],
                }
            
            pos = self.get_object_position(detection, frame_width, frame_height)
            position_str = f"{pos['horizontal']} {pos['vertical']}"
            
            summary[label]["count"] += 1
            summary[label]["detections"].append(detection)
            summary[label]["positions"].append(position_str)
        
        # Calculate average confidence
        for label in summary:
            detections_for_label = summary[label]["detections"]
            if detections_for_label:
                avg_conf = sum(d.confidence for d in detections_for_label) / len(detections_for_label)
                summary[label]["confidence_avg"] = avg_conf
            del summary[label]["detections"]  # Clean up
        
        return summary


def _color_for_label(label: str) -> tuple[int, int, int]:
    """Generate a consistent BGR color for an object label."""
    palette = [
        (58, 134, 255),
        (0, 180, 216),
        (42, 157, 143),
        (255, 183, 3),
        (251, 133, 0),
        (216, 17, 89),
    ]
    return palette[sum(ord(char) for char in label) % len(palette)]


def _draw_box_with_corners(
    frame: np.ndarray,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    color: tuple[int, int, int],
) -> None:
    """Draw a clean box with stronger corners for a modern detection look."""
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 1, lineType=cv2.LINE_AA)
    corner = max(14, min(28, int(min(x2 - x1, y2 - y1) * 0.18)))
    thickness = 3

    cv2.line(frame, (x1, y1), (x1 + corner, y1), color, thickness, cv2.LINE_AA)
    cv2.line(frame, (x1, y1), (x1, y1 + corner), color, thickness, cv2.LINE_AA)
    cv2.line(frame, (x2, y1), (x2 - corner, y1), color, thickness, cv2.LINE_AA)
    cv2.line(frame, (x2, y1), (x2, y1 + corner), color, thickness, cv2.LINE_AA)
    cv2.line(frame, (x1, y2), (x1 + corner, y2), color, thickness, cv2.LINE_AA)
    cv2.line(frame, (x1, y2), (x1, y2 - corner), color, thickness, cv2.LINE_AA)
    cv2.line(frame, (x2, y2), (x2 - corner, y2), color, thickness, cv2.LINE_AA)
    cv2.line(frame, (x2, y2), (x2, y2 - corner), color, thickness, cv2.LINE_AA)

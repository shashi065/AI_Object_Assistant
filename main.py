from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from console_encoding import configure_utf8_output


configure_utf8_output()


def _restart_inside_project_venv() -> None:
    """Make `python main.py` use the project venv before heavy imports run."""
    if os.environ.get("AI_OBJECT_ASSISTANT_VENV_BOOTSTRAPPED") == "1":
        return

    project_dir = Path(__file__).resolve().parent
    venv_python = project_dir / ".venv" / "Scripts" / "python.exe"
    if not venv_python.exists():
        return

    current_python = Path(sys.executable).resolve()
    if current_python == venv_python.resolve():
        return

    os.environ["AI_OBJECT_ASSISTANT_VENV_BOOTSTRAPPED"] = "1"
    try:
        exit_code = subprocess.call(
            [str(venv_python), str(Path(__file__).resolve()), *sys.argv[1:]]
        )
    except KeyboardInterrupt:
        print("\nStartup cancelled.")
        exit_code = 130
    raise SystemExit(exit_code)


_restart_inside_project_venv()

import datetime
import time
from collections import Counter

print("Starting Python vision libraries... please wait.", flush=True)
import cv2
import numpy as np
print("Vision libraries ready.", flush=True)

from assistant import QueryParser, ResponseGenerator, is_screenshot_intent, is_quit_intent
from config import (
    ENABLE_YOLO_WORLD,
    YOLO_CONFIDENCE_THRESHOLD,
    YOLO_MODEL,
    YOLO_WORLD_DEFAULT_PROMPTS,
    YOLO_WORLD_PROMPT_TIMEOUT,
)
from detector import ObjectDetector
from utils import (
    FPSCounter,
    format_object_summary,
    match_query_to_detections,
    get_detection_prompt,
)
from voice import VoiceAssistant


WINDOW_NAME = "AI Object Assistant - Edge Demo"

# UI Colors (Modern theme)
COLOR_BG_DARK = (24, 28, 35)
COLOR_TEXT_PRIMARY = (255, 255, 255)
COLOR_TEXT_SECONDARY = (180, 220, 255)
COLOR_ACCENT_GREEN = (60, 220, 130)
COLOR_ACCENT_CYAN = (110, 230, 255)
COLOR_ACCENT_ORANGE = (25, 160, 255)
COLOR_TEXT_MUTED = (100, 120, 150)

# Detection history tracking
class DetectionHistory:
    def __init__(self, max_age=1.5):
        self.history = []
        self.max_age = max_age
    
    def add(self, objects: list[str]):
        self.history.append((time.time(), objects))
        self.cleanup()
    
    def cleanup(self):
        now = time.time()
        self.history = [(t, objs) for t, objs in self.history if now - t < self.max_age]
    
    def get_all_recent(self) -> set[str]:
        self.cleanup()
        all_objs = set()
        for _, objs in self.history:
            all_objs.update(objs)
        return all_objs


def save_screenshot(frame: np.ndarray) -> str:
    """Save the current camera frame and return its path."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = os.path.join("screenshots", f"screenshot_{timestamp}.png")
    os.makedirs("screenshots", exist_ok=True)
    cv2.imwrite(screenshot_path, frame)
    return screenshot_path


def main() -> int:
    print("\n" + "=" * 70)
    print("AI Object Assistant - Smart Voice-Assisted Edge Vision System")
    print("=" * 70)
    
    print("\n[1/4] Loading configuration...")
    print(f"  Model: {YOLO_MODEL}")
    print(f"  Confidence threshold: {YOLO_CONFIDENCE_THRESHOLD:.2f}")
    if ENABLE_YOLO_WORLD:
        print("  YOLO-World enabled: prompted open-vocabulary detection")
        print("    Ask for an object and the detector will search for that prompt")
    else:
        print(f"  Using standard YOLO (80 COCO classes)")
    
    print("\n[2/4] Initializing YOLO detector...")
    print("  First launch is slow while PyTorch starts and model weights are prepared.")
    print("  Please wait for the 'YOLO detector loaded successfully' message.")
    try:
        detector = ObjectDetector(
            model_name=YOLO_MODEL,
            confidence_threshold=YOLO_CONFIDENCE_THRESHOLD,
            enable_yolo_world=ENABLE_YOLO_WORLD,
            default_prompts=YOLO_WORLD_DEFAULT_PROMPTS if ENABLE_YOLO_WORLD else None,
            prompt_timeout=YOLO_WORLD_PROMPT_TIMEOUT,
        )
        print(f"  ✓ YOLO detector loaded successfully")
    except Exception as exc:
        print(f"  ✗ Failed to load YOLO model: {exc}")
        print("    Troubleshooting:")
        print("    1. Run: python fix_recognition.py")
        print("    2. Check internet (first run needs ~150MB model download)")
        print("    3. Check: pip install -r requirements.txt")
        return 1

    print("\n[3/4] Initializing voice system...")
    try:
        voice = VoiceAssistant()
        voice_mode = "Vosk offline + fallback" if voice.vosk_available else "fallback recognizers"
        print(f"  ✓ Voice system ready ({voice_mode})")
    except Exception as exc:
        print(f"  ⚠ Voice system unavailable: {exc}")
        print(f"    Continuing without voice (press V to retry)")
        voice = None

    print("\n[4/4] Opening webcam...")
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("  ✗ Unable to open webcam")
        print("    Troubleshooting:")
        print("    1. Check camera is connected")
        print("    2. Grant camera permissions in Windows Settings")
        print("    3. Close other camera apps (Zoom, Teams, etc.)")
        return 1

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    print(f"  ✓ Webcam opened (1280x720)")
    
    print("\n" + "=" * 70)
    print("System Ready! Controls:")
    print("  V = Voice query (ask about objects, take screenshot, etc.)")
    print("  S = Save screenshot")
    print("  Q = Quit")
    print("=" * 70 + "\n")

    fps_counter = FPSCounter()
    detection_history = DetectionHistory()
    status_message = "Ready - press V to ask about an object"
    last_query = ""
    last_response = ""
    status_until = 0.0
    current_prompt = ""

    cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                status_message = "Camera frame not available"
                continue

            detections = detector.detect(frame)
            stable_objects = detector.get_all_detected_objects()
            detection_history.add(stable_objects)
            fps = fps_counter.update()
            
            # Get current detection prompt for display
            if ENABLE_YOLO_WORLD:
                current_prompt = detector.get_current_prompt()

            display = detector.draw_detections(frame, detections)
            display = draw_interface(
                display,
                fps=fps,
                stable_objects=stable_objects,
                detection_history=detection_history.get_all_recent(),
                status=status_message,
                query=last_query,
                response=last_response,
                current_prompt=current_prompt if ENABLE_YOLO_WORLD else "",
            )

            cv2.imshow(WINDOW_NAME, display)
            key = cv2.waitKey(1) & 0xFF

            if time.time() > status_until and status_until > 0:
                status_message = "Ready - press V to ask about an object"
                status_until = 0.0

            if key == ord("q"):
                print("Closing application...")
                break

            if key == ord("s"):
                screenshot_path = save_screenshot(frame)
                last_response = "Screenshot saved successfully."
                print(f"Screenshot saved to {screenshot_path}")
                print(f"Assistant: {last_response}")
                status_message = last_response
                status_until = time.time() + 3
                if voice is not None:
                    voice.speak(last_response)
                continue

            if key == ord("v"):
                if voice is None:
                    status_message = "Voice system unavailable"
                    last_response = status_message
                    status_until = time.time() + 4
                    continue

                status_message = "Listening..."
                cv2.imshow(
                    WINDOW_NAME,
                    draw_interface(
                        detector.draw_detections(frame, detections),
                        fps=fps,
                        stable_objects=stable_objects,
                        detection_history=detection_history.get_all_recent(),
                        status=status_message,
                        query=last_query,
                        response=last_response,
                        current_prompt=current_prompt if ENABLE_YOLO_WORLD else "",
                    ),
                )
                cv2.waitKey(1)

                result = voice.listen_for_query()
                if result.success:
                    last_query = result.text
                    print(f"Recognized query: {last_query}")
                    
                    # Check for screenshot intent (Phase 9)
                    if is_screenshot_intent(last_query):
                        screenshot_path = save_screenshot(frame)
                        last_response = "Screenshot saved successfully."
                        print(f"Screenshot saved to {screenshot_path}")
                        print(f"Assistant: {last_response}")
                        status_message = last_response
                        status_until = time.time() + 3
                        voice.speak(last_response)
                    
                    # Check for quit intent
                    elif is_quit_intent(last_query):
                        last_response = "Goodbye!"
                        print(f"Assistant: {last_response}")
                        voice.speak(last_response)
                        break
                    
                    # Regular object detection query
                    else:
                        # Extract detection prompt from query (for YOLO-World)
                        if ENABLE_YOLO_WORLD:
                            prompt = get_detection_prompt(last_query)
                            if prompt:
                                print(f"Setting detection prompt: {prompt}")
                                detector.set_prompt(prompt)
                                detections = detector.detect(frame)
                                stable_objects = detector.get_all_detected_objects()
                        
                        # Use ResponseGenerator for intelligent response
                        # Parse the query to get requested objects
                        parser = QueryParser()
                        query_objects = parser.parse_query(last_query)
                        
                        # Get detection summary with positions and confidence
                        height, width = frame.shape[:2]
                        detection_summary = detector.get_detections_summary(
                            detections, width, height
                        )
                        
                        # Build detected_objects dict and positions/confidences dicts
                        detected_objects = {label: info["count"] for label, info in detection_summary.items()}
                        
                        # Get primary position for each object (use most common)
                        positions = {}
                        for label, info in detection_summary.items():
                            if info["positions"]:
                                pos_counts = Counter(info["positions"])
                                most_common_pos = pos_counts.most_common(1)[0][0]
                                pos_parts = most_common_pos.split()
                                if len(pos_parts) >= 2:
                                    positions[label] = pos_parts[0]
                                    positions[f"{label}_vertical"] = pos_parts[1]
                                else:
                                    positions[label] = most_common_pos
                        
                        # Get average confidence for each object
                        confidences = {label: info["confidence_avg"] for label, info in detection_summary.items()}
                        
                        # Generate response using ResponseGenerator
                        last_response = ResponseGenerator.generate_response(
                            query_objects, detected_objects, positions, confidences
                        )
                        
                        print(f"Query objects parsed: {query_objects}")
                        print(f"Detected objects: {detected_objects}")
                        print(f"Positions: {positions}")
                        print(f"Assistant: {last_response}")
                        status_message = last_response
                        status_until = time.time() + 5
                        voice.speak(last_response)
                else:
                    last_query = ""
                    last_response = result.message
                    print(f"Assistant: {last_response}")
                    status_message = last_response
                    status_until = time.time() + 3

    except KeyboardInterrupt:
        print("Interrupted by user.")
    finally:
        cap.release()
        cv2.destroyAllWindows()

    return 0


def draw_interface(
    frame: np.ndarray,
    fps: float,
    stable_objects: list[str],
    detection_history: set[str],
    status: str,
    query: str,
    response: str,
    current_prompt: str = "",
) -> np.ndarray:
    """Render a polished, lightweight OpenCV HUD."""
    height, width = frame.shape[:2]

    top_h = 76
    bottom_h = 118
    side_w = min(330, max(260, width // 4))
    margin = 14

    status_mode = _status_mode(status)
    status_color = _status_color(status_mode)
    fps_color = COLOR_ACCENT_GREEN if fps >= 15 else COLOR_ACCENT_ORANGE

    # Top command bar.
    _draw_panel(frame, 0, 0, width, top_h, COLOR_BG_DARK, 0.88)
    cv2.line(frame, (0, top_h), (width, top_h), status_color, 1, cv2.LINE_AA)
    _put_text(frame, "AI Object Assistant", (margin, 29), 0.82, COLOR_TEXT_PRIMARY, 2)
    _put_text(
        frame,
        "Edge vision + voice query   |   V ask   S screenshot   Q quit",
        (margin, 56),
        0.48,
        COLOR_TEXT_SECONDARY,
        1,
    )

    fps_text = f"{fps:.1f} FPS"
    fps_x = width - max(130, cv2.getTextSize(fps_text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0][0] + 24)
    _put_text(frame, fps_text, (fps_x, 31), 0.7, fps_color, 2)
    _put_text(frame, "YOLOv8n local", (fps_x, 56), 0.43, COLOR_TEXT_MUTED, 1)

    # Right information rail.
    rail_x = width - side_w
    rail_top = top_h + 12
    rail_bottom = height - bottom_h - 12
    if rail_bottom - rail_top > 180:
        _draw_panel(frame, rail_x, rail_top, width - 12, rail_bottom, (18, 22, 28), 0.78)
        cv2.line(frame, (rail_x, rail_top), (rail_x, rail_bottom), status_color, 1, cv2.LINE_AA)

        _put_text(frame, "LIVE OBJECTS", (rail_x + 16, rail_top + 28), 0.55, COLOR_ACCENT_CYAN, 2)
        object_counts = Counter(stable_objects)
        if object_counts:
            y = rail_top + 58
            for idx, (name, count) in enumerate(object_counts.most_common(8)):
                color = COLOR_TEXT_PRIMARY if idx < 4 else COLOR_TEXT_SECONDARY
                label = f"{name.title()}"
                count_text = f"x{count}" if count > 1 else "seen"
                _put_text(frame, _truncate(label, 22), (rail_x + 18, y), 0.49, color, 1)
                _put_text(frame, count_text, (width - 72, y), 0.43, COLOR_TEXT_MUTED, 1)
                y += 26
        else:
            _put_text(frame, "Scanning frame...", (rail_x + 18, rail_top + 62), 0.48, COLOR_TEXT_MUTED, 1)

        recent = sorted(detection_history)
        y = min(rail_bottom - 76, rail_top + 292)
        _put_text(frame, "RECENT MEMORY", (rail_x + 16, y), 0.52, COLOR_ACCENT_GREEN, 2)
        y += 28
        recent_text = ", ".join(item.title() for item in recent[:6]) if recent else "No recent objects"
        for line in _wrap_text(recent_text, side_w - 34, 0.42, 1)[:2]:
            _put_text(frame, line, (rail_x + 18, y), 0.42, COLOR_TEXT_SECONDARY, 1)
            y += 22

    # Bottom assistant console.
    panel_y = height - bottom_h
    _draw_panel(frame, 0, panel_y, width, height, COLOR_BG_DARK, 0.88)
    cv2.line(frame, (0, panel_y), (width, panel_y), status_color, 1, cv2.LINE_AA)

    _put_text(frame, status_mode.upper(), (margin, panel_y + 28), 0.58, status_color, 2)
    _put_text(frame, _truncate(status, 86), (130, panel_y + 28), 0.52, COLOR_TEXT_PRIMARY, 1)

    prompt = current_prompt if current_prompt and current_prompt != "Standard COCO detection" else ""
    if prompt:
        _put_text(frame, "Prompt", (margin, panel_y + 57), 0.44, COLOR_ACCENT_GREEN, 1)
        _put_text(frame, _truncate(prompt, 92), (88, panel_y + 57), 0.43, COLOR_TEXT_SECONDARY, 1)

    if query:
        assistant_text = f"Query: {query}"
    elif response:
        assistant_text = f"Assistant: {response}"
    else:
        assistant_text = "Assistant: Ready for a short object query."

    y = panel_y + 86
    for line in _wrap_text(assistant_text, width - 36, 0.5, 1)[:2]:
        _put_text(frame, line, (margin, y), 0.5, COLOR_TEXT_SECONDARY, 1)
        y += 23

    return frame


def _draw_panel(
    frame: np.ndarray,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    color: tuple[int, int, int],
    alpha: float,
) -> None:
    overlay = frame.copy()
    cv2.rectangle(overlay, (x1, y1), (x2, y2), color, -1)
    cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)


def _put_text(
    frame: np.ndarray,
    text: str,
    origin: tuple[int, int],
    scale: float,
    color: tuple[int, int, int],
    thickness: int,
) -> None:
    x, y = origin
    cv2.putText(frame, text, (x + 1, y + 1), cv2.FONT_HERSHEY_SIMPLEX, scale, (0, 0, 0), thickness + 1, cv2.LINE_AA)
    cv2.putText(frame, text, origin, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness, cv2.LINE_AA)


def _wrap_text(text: str, max_width: int, scale: float, thickness: int) -> list[str]:
    lines: list[str] = []
    current = ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        width = cv2.getTextSize(candidate, cv2.FONT_HERSHEY_SIMPLEX, scale, thickness)[0][0]
        if width <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def _truncate(text: str, max_chars: int) -> str:
    return text if len(text) <= max_chars else text[: max_chars - 3] + "..."


def _status_mode(status: str) -> str:
    lowered = status.lower()
    if "listening" in lowered:
        return "listening"
    if "not found" in lowered or "error" in lowered or "unavailable" in lowered:
        return "alert"
    if "detected" in lowered or "saved" in lowered:
        return "success"
    return "ready"


def _status_color(mode: str) -> tuple[int, int, int]:
    if mode == "listening":
        return COLOR_ACCENT_CYAN
    if mode == "success":
        return COLOR_ACCENT_GREEN
    if mode == "alert":
        return COLOR_ACCENT_ORANGE
    return COLOR_TEXT_MUTED


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nStartup cancelled.")
        sys.exit(130)

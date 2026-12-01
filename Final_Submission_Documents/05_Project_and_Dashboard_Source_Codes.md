# Project and Dashboard Source Codes

## Project Title

Vision Language Model for Object Identification on IoT EDGE Device

## Source Code Package Overview

The project source code is available in the `AI_Object_Assistant` directory. The implementation is written in Python and follows a modular structure. The local dashboard is implemented using OpenCV, and the object detection model is integrated through the Ultralytics YOLO/YOLO-World API.

---

## Folder Structure

```text
AI_Object_Assistant/
  main.py
  detector.py
  voice.py
  assistant.py
  utils.py
  object_memory.py
  object_mapper.py
  config.py
  requirements.txt
  tests/
  screenshots/
  diagrams/
  Final_Submission_Documents/
```

Note: Test files are present in the root project folder with names such as `test_assistant.py`, `test_imports.py`, `test_voice.py`, and related files.

---

## Main Project Source Code Files

| File | Description |
|---|---|
| `main.py` | Main application entry point. It initializes the detector, voice assistant, webcam, local dashboard, keyboard controls, screenshot command, and response workflow. |
| `detector.py` | Object detection module. It loads YOLO or YOLO-World, applies prompts, runs inference, returns detections, and draws bounding boxes. |
| `voice.py` | Voice module. It handles microphone input, speech-to-text, and text-to-speech output. |
| `assistant.py` | Assistant logic. It parses user query intent, generates responses, and identifies commands such as screenshot or quit. |
| `utils.py` | Utility functions for FPS calculation, query matching, object prompt extraction, normalization, and object summary formatting. |
| `object_memory.py` | Detection memory module. It keeps recently detected objects for a few seconds to reduce flicker. |
| `object_mapper.py` | Object vocabulary and alias mapping support. |
| `config.py` | Central configuration for model, confidence threshold, webcam, voice, UI, prompts, and feature flags. |
| `requirements.txt` | Python dependency list required to run the project. |

---

## Dashboard Source Code

The final dashboard is a local OpenCV dashboard, not a cloud dashboard. It is implemented mainly in:

- `main.py`
- `detector.py`
- `config.py`

Dashboard features:

- Live webcam frame.
- Object bounding boxes.
- Object labels.
- Detection confidence values.
- FPS counter.
- Current status message.
- Last voice query.
- Assistant response.
- Active YOLO-World prompt.
- Recent detected object summary.

---

## Machine Learning Model Source Integration

The project uses a pretrained YOLO-World model through the Ultralytics library. The model is not trained from scratch in this project. The model integration is implemented in `detector.py`.

Configured model in `config.py`:

```python
YOLO_MODEL = "yolov8s-worldv2.pt"
YOLO_CONFIDENCE_THRESHOLD = 0.20
YOLO_IMG_SIZE = 640
ENABLE_YOLO_WORLD = True
```

Main detection class:

```python
class ObjectDetector:
    """
    Flexible object detector supporting both standard YOLOv8 and YOLO-World.
    """
```

---

## Important Source Code Responsibilities

### 1. Application Startup

Implemented in `main.py`.

Responsibilities:

- Load configuration.
- Initialize YOLO detector.
- Initialize voice assistant.
- Open webcam.
- Start real-time loop.

### 2. Object Detection

Implemented in `detector.py`.

Responsibilities:

- Load model.
- Apply YOLO-World prompt classes.
- Run detection on each frame.
- Filter detections by confidence.
- Store detections in memory.
- Draw detection output.

### 3. Voice Query Flow

Implemented in `voice.py`, `assistant.py`, and `utils.py`.

Responsibilities:

- Listen after pressing `V`.
- Convert speech to text.
- Detect command intent.
- Extract requested object.
- Match object with detection list.
- Generate and speak response.

### 4. Detection Memory

Implemented in `object_memory.py`.

Purpose:

- Reduces flickering caused by temporary detection loss.
- Keeps recently detected objects available for matching.
- Improves user experience during live demonstration.

---

## Test Source Code Files

| Test File | Purpose |
|---|---|
| `test_imports.py` | Verifies required modules can be imported. |
| `test_assistant.py` | Tests assistant query parsing and response behavior. |
| `test_voice.py` | Tests voice module behavior where possible. |
| `test_positions.py` | Tests position or UI-related logic. |
| `test_yolo_world.py` | Tests YOLO-World related functionality. |
| `test_e2e.py` | End-to-end workflow checks. |

---

## How to Submit Source Codes

Submit the complete `AI_Object_Assistant` folder with:

- Python source files.
- `requirements.txt`.
- Documentation files.
- `Final_Submission_Documents`.
- `diagrams`.
- `screenshots` with final working screenshots.

Do not submit only screenshots of code. The complete runnable project folder should be submitted so that the evaluator can execute the system.

---

## Source Code Execution Entry Point

The main entry point is:

```powershell
python main.py
```

The system then opens the local dashboard and starts live object detection.


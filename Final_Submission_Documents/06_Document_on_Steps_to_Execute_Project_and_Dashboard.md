# Document on Steps to Execute the Project and Dashboard

## Project Title

Vision Language Model for Object Identification on IoT EDGE Device

## Purpose of This Document

This document explains how to install, configure, run, and test the AI Object Assistant project and its local OpenCV dashboard.

---

## 1. System Requirements

### Hardware Requirements

| Hardware | Minimum Requirement |
|---|---|
| Laptop/Desktop | Windows 10/11, 64-bit |
| RAM | 4 GB minimum, 8 GB recommended |
| Camera | Built-in webcam or USB webcam |
| Microphone | Built-in or external microphone |
| Speaker | Built-in speaker, headphones, or external speaker |
| Storage | Minimum 2 GB free space recommended |

### Software Requirements

| Software | Requirement |
|---|---|
| Python | Python 3.11 or newer |
| IDE | Visual Studio Code recommended |
| Package Manager | pip |
| Internet | Required for first dependency/model download |

---

## 2. Project Folder

Open the following folder:

```text
AI_Object_Assistant
```

Important files:

```text
main.py              Main execution file
requirements.txt    Dependency list
config.py           Project configuration
detector.py         Object detection logic
voice.py            Voice input/output logic
```

---

## 3. Installation Steps

### Step 1: Open Terminal

Open PowerShell or VS Code terminal inside the `AI_Object_Assistant` folder.

### Step 2: Create Virtual Environment

```powershell
python -m venv .venv
```

### Step 3: Activate Virtual Environment

```powershell
.\.venv\Scripts\activate
```

After activation, the terminal should show `(.venv)`.

### Step 4: Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### Step 5: Install Required Libraries

```powershell
pip install -r requirements.txt
```

If PyAudio installation fails on Windows, try:

```powershell
pip install pipwin
pipwin install pyaudio
```

---

## 4. Configuration Steps

Open `config.py` and confirm the following important settings:

```python
YOLO_MODEL = "yolov8s-worldv2.pt"
YOLO_CONFIDENCE_THRESHOLD = 0.20
ENABLE_YOLO_WORLD = True
WEBCAM_INDEX = 0
```

If the default webcam does not work, change:

```python
WEBCAM_INDEX = 1
```

Use `0` for the built-in or first connected camera and `1` for the second camera.

---

## 5. Run the Project

From the activated virtual environment, run:

```powershell
python main.py
```

On the first run, the YOLO model may take time to download if it is not already available. After successful initialization, an OpenCV window named `AI Object Assistant - Edge Demo` will open.

---

## 6. Dashboard Usage

The local dashboard displays:

- Live webcam feed.
- Bounding boxes around detected objects.
- Object labels.
- Confidence values.
- FPS counter.
- System status.
- Last recognized query.
- Assistant response.
- Active detection prompt.

### Keyboard Controls

| Key | Action |
|---|---|
| `V` | Start voice query |
| `Q` | Quit application safely |

---

## 7. Voice Query Testing

After the dashboard opens:

1. Place an object clearly in front of the webcam.
2. Press `V`.
3. Speak a short query clearly.
4. Wait for the system response.

Recommended queries:

```text
Is there a laptop?
Can you see a bottle?
Is a chair present?
Do you see a phone?
Take a screenshot.
```

Expected result:

- The system recognizes the query.
- The requested object is extracted.
- The detector checks visible objects.
- A response appears on screen.
- The response is spoken through the speaker.

---

## 8. Screenshot Capture

The project supports screenshot intent. Say:

```text
Take a screenshot.
```

The screenshot will be saved in:

```text
screenshots/
```

Use this folder for final report images.

---

## 9. Testing the Project

To run available tests:

```powershell
python -m pytest
```

If `pytest` is not installed:

```powershell
pip install pytest
python -m pytest
```

Basic manual tests:

| Test | Expected Output |
|---|---|
| Run `python main.py` | Dashboard opens |
| Show object to camera | Bounding box and label appear |
| Press `V` | Listening status appears |
| Ask "Is there a laptop?" | Spoken/text response appears |
| Press `Q` | Application closes safely |

---

## 10. Troubleshooting

| Problem | Possible Cause | Solution |
|---|---|---|
| Webcam not opening | Camera in use by another app | Close Zoom/Teams/Camera app and retry |
| Black camera screen | Wrong camera index | Change `WEBCAM_INDEX` in `config.py` |
| Microphone not working | Permission disabled | Enable microphone permission in Windows settings |
| PyAudio install fails | Windows audio build issue | Use `pipwin install pyaudio` |
| Model loading fails | Dependency/model issue | Reinstall requirements and allow model download |
| Low FPS | CPU load or high resolution | Close other apps or reduce resolution |
| Poor detection | Low light or small object | Improve lighting and move object closer |
| Voice not recognized | Noise or unclear speech | Use a quiet room and short queries |

---

## 11. Precautions

- Keep the system on charging during demonstration.
- Use a stable internet connection during first setup.
- Keep demo objects visible and well-lit.
- Speak clearly and avoid long sentences.
- Do not run another camera application at the same time.
- Do not delete the virtual environment after setup unless reinstalling.

---

## 12. Expected Final Demonstration Flow

1. Start the project using `python main.py`.
2. Show the live dashboard.
3. Place a known object in front of the camera.
4. Show detection label and bounding box.
5. Press `V`.
6. Ask whether the object is present.
7. Show the spoken and on-screen response.
8. Say "Take a screenshot" to capture output.
9. Press `Q` to close the application.

---

## 13. Conclusion

Following these steps, the project and dashboard can be executed successfully on a Windows laptop or desktop. The application demonstrates live object detection, voice query handling, local dashboard output, and speech response as a complete edge-AI prototype.


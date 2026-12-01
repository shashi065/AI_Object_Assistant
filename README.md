# AI Object Assistant

**Vision Language Model for Object Identification on an IoT Edge Device**

AI Object Assistant is a local, voice-enabled computer-vision application. It opens a webcam feed, detects objects in real time with YOLO-World, and answers natural-language questions such as *“Can you see a bottle?”*. The application is designed for an edge-style demonstration: detection and text-to-speech run locally on the computer.

## Highlights

- Real-time webcam object detection using YOLO-World open-vocabulary prompts.
- Voice questions via microphone, including object-name synonyms such as `mobile` → `cell phone` and `sofa` → `couch`.
- Offline Vosk speech recognition when the included model is available.
- Spoken responses using Windows text-to-speech (`pyttsx3`).
- On-screen bounding boxes, object labels, confidence scores, FPS, and status messages.
- Screenshot capture and detection-memory smoothing for a steadier demo experience.

## Project structure

```text
AI_Object_Assistant/
├── main.py                         # Application entry point
├── config.py                       # Model, camera, voice, and UI settings
├── detector.py                     # YOLO / YOLO-World detection
├── voice.py                        # Vosk, SpeechRecognition, and text-to-speech
├── assistant.py                    # Query parsing and response generation
├── utils.py                        # Object matching and helper functions
├── requirements.txt                # Python dependencies
├── vosk-model-small-en-us-0.15/    # Included offline English speech model
├── test_*.py                       # Automated checks
└── screenshots/                    # Screenshots saved by the app
```

## Requirements

- Windows 10 or Windows 11
- Python 3.11 or later
- A webcam
- A microphone for voice queries
- Internet access for the first dependency/model download
- Git, because one dependency is installed from GitHub

> The first launch may take longer because Python packages and the YOLO-World weights need to be prepared. Model weight files are deliberately not stored in this repository; Ultralytics downloads them when needed.

## Quick start (Windows PowerShell)

Open PowerShell in the project folder, then run:

```powershell
git clone https://github.com/shashi065/AI_Object_Assistant.git
cd AI_Object_Assistant

py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python main.py
```

If PowerShell prevents activation, run this command once **in the current PowerShell window**, then activate the environment again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

You can also run the app directly after the virtual environment has been created. `main.py` detects and uses `.venv` automatically:

```powershell
python main.py
```

## How to use the application

1. Start the application with `python main.py`.
2. Allow Windows camera and microphone access if prompted.
3. Wait for the webcam window and the **System Ready** message.
4. Place an object in view of the camera.
5. Press `V`, then ask a short question, for example:
   - `Is there a bottle?`
   - `Can you see a laptop?`
   - `Do you see a mobile?`
6. Read the on-screen response and listen to the spoken answer.

### Keyboard controls

| Key | Action |
| --- | --- |
| `V` | Listen for a voice query |
| `S` | Save the current camera frame in `screenshots/` |
| `Q` | Quit the application safely |

## Speech-recognition modes

The included `vosk-model-small-en-us-0.15` folder enables offline English speech recognition. If Vosk is unavailable, the app tries PocketSphinx, then (by default) Google Speech Recognition as an online fallback.

To require local/offline recognition only, disable the fallback before launching the app:

```powershell
$env:ALLOW_ONLINE_STT = "0"
python main.py
```

To restore the default fallback behavior:

```powershell
$env:ALLOW_ONLINE_STT = "1"
python main.py
```

## Configuration

Common settings are in [`config.py`](config.py):

- `YOLO_MODEL` — selected YOLO or YOLO-World weight file.
- `YOLO_CONFIDENCE_THRESHOLD` — minimum detection confidence.
- `WEBCAM_INDEX` — camera number (`0` is normally the built-in/default camera).
- `WEBCAM_WIDTH` and `WEBCAM_HEIGHT` — camera resolution.
- `VOICE_TIMEOUT` and `VOICE_PHRASE_TIME_LIMIT` — listening duration.
- `OBJECT_ALIASES` — synonyms understood by the query matcher.

For a faster but less detailed model, change `YOLO_MODEL` to a compatible smaller YOLO-World model and launch the app again.

## Run checks

After installing dependencies, run the project checks from the project folder:

```powershell
python test_imports.py
python test_main_init.py
python test_assistant.py
python test_improvements.py
python test_voice.py
python test_yolo_world.py
python test_e2e.py
```

The test scripts are intended to validate modules and may require installed vision/audio dependencies. Tests that need a webcam, microphone, model download, or a Windows text-to-speech service depend on the computer’s available hardware and permissions.

## Troubleshooting

### `py` or Python 3.11 is not found

Install Python 3.11+ from [python.org](https://www.python.org/downloads/windows/), then reopen PowerShell and repeat the setup commands.

### PyAudio installation fails

First update packaging tools and retry:

```powershell
python -m pip install --upgrade pip setuptools wheel
python -m pip install pyaudio
```

If it still fails, install a compatible PyAudio wheel for your Python version and architecture, then run `python -m pip install -r requirements.txt` again.

### The webcam does not open

- Close Zoom, Teams, Camera, or any program currently using the camera.
- In Windows Settings, allow desktop apps to access the camera.
- If you have multiple cameras, set `WEBCAM_INDEX` in `config.py` to `1` or another available index.

### Voice queries are not recognized

- Check Windows microphone permissions and select the correct default input device.
- Speak short, object-focused questions in a quiet room.
- Confirm that `vosk-model-small-en-us-0.15/` remains in the project folder for offline speech recognition.
- Enable the fallback with `$env:ALLOW_ONLINE_STT = "1"` if an internet connection is available.

### The YOLO model does not load

- Confirm the dependency installation completed: `python -m pip install -r requirements.txt`.
- Keep an internet connection available for the first model download.
- Check the model name in `config.py` and delete only an incomplete downloaded model file before retrying.

### Low frame rate

- Reduce `WEBCAM_WIDTH` and `WEBCAM_HEIGHT` in `config.py`.
- Use a smaller YOLO model.
- Close other CPU- or GPU-intensive programs.

## Documentation

Additional project material is available in:

- [Installation guide](INSTALLATION.md)
- [Usage guide](USAGE_GUIDE.md)
- [Architecture](ARCHITECTURE.md)
- [Project execution report](PROJECT_EXECUTION_REPORT.md)
- [Final submission documents](Final_Submission_Documents/README_Submission_Index.md)

## Notes

Detection quality depends on lighting, distance, camera quality, object visibility, and the prompt wording. This is a project prototype; it should not be used as the sole basis for safety-critical or accessibility-critical decisions.

## License

No license has been added yet. Add one before redistributing or accepting outside contributions.

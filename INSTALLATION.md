# Installation & Setup Guide

## Complete Step-by-Step Installation

### System Requirements

| Requirement | Specification |
|-------------|---------------|
| OS | Windows 10/11 |
| Python | 3.11 (or create venv with 3.11) |
| RAM | 4GB minimum (8GB recommended) |
| Disk | 2GB free space |
| GPU | Optional (will use CPU if not available) |
| Webcam | USB camera or integrated |
| Microphone | Internal or USB microphone |

### Pre-Installation Checklist

- [ ] Windows 10/11 installed
- [ ] Python 3.11 available (check: `python --version`)
- [ ] Git installed (optional but recommended)
- [ ] VS Code installed (optional but recommended)
- [ ] Internet connection (for downloading dependencies)

---

## Installation Steps

### Step 1: Create Python 3.11 Virtual Environment

**If you have Python 3.11 installed globally:**
```powershell
cd C:\Users\SHASHI\OneDrive\Desktop\Vision Language Model for Object Identification on IoT EDGE Device\AI_Object_Assistant
python -m venv .venv
```

**If you only have Python 3.13 (or other version):**
```powershell
py -3.11 -m venv .venv
```

**Expected output:**
```
created virtual environment PyVenv with post mods
```

### Step 2: Activate Virtual Environment

```powershell
.\.venv\Scripts\activate
```

**You should see:**
```
(.venv) PS C:\Users\SHASHI\OneDrive\Desktop\...\AI_Object_Assistant>
```

### Step 3: Upgrade pip

```powershell
python -m pip install --upgrade pip
```

**Expected output:**
```
Successfully installed pip-24.0
```

### Step 4: Install Python Dependencies

```powershell
pip install -r requirements.txt
```

**Expected packages:**
- ultralytics (YOLOv8)
- opencv-python (OpenCV)
- SpeechRecognition
- pyttsx3 (Text-to-Speech)
- numpy
- pyaudio (Microphone)

**Time required:** 3-5 minutes on first install

### Step 5: Install PyAudio (if it fails)

If `pip install pyaudio` fails:

```powershell
pip install pipwin
pipwin install pyaudio
```

### Step 6: Verify Installation

```powershell
python verify_all.py
```

**Expected output:**
```
======================================================================
FINAL VERIFICATION REPORT - Object Detection Improvements
======================================================================
✓ Test 1: Module Integration
  All modules imported successfully!

✓ Test 2: Synonym Mapping
  All 4 alias tests passed!

✓ Test 3: Smart Partial Matching
  ✓ 'laptop charger' → 'laptop'
  ✓ 'water bottle on table' → 'bottle'

✓ Test 4: Response Quality
  ✓ bottle (found): "I can detect a bottle."
  ...

✓ Test 5: Detection Memory System
  ✓ Added 2 objects to memory
  ✓ TTL cleanup working (objects expired)

======================================================================
VERIFICATION COMPLETE - ALL TESTS PASSED ✓
```

---

## Common Installation Issues & Solutions

### Issue 1: "python: command not found"

**Cause**: Python not in PATH

**Solution**:
```powershell
# Use full path
C:\Python311\python -m venv .venv

# OR reinstall Python with "Add Python to PATH" checked
```

### Issue 2: "py -3.11: command not found"

**Cause**: Python 3.11 not installed

**Solution**:
```powershell
# Use py launcher to list versions
py --list-paths

# Install Python 3.11 from https://www.python.org/
```

### Issue 3: "No module named 'ultralytics'"

**Cause**: Venv not activated or dependencies not installed

**Solution**:
```powershell
# Check venv is activated (should see (.venv) in prompt)
.\.venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue 4: "pip: command not found"

**Cause**: Venv not activated

**Solution**:
```powershell
# Activate venv
.\.venv\Scripts\activate

# Then try pip again
pip --version
```

### Issue 5: PyAudio Installation Fails

**Cause**: Missing build tools

**Solution**:
```powershell
# Use pipwin (easier on Windows)
pip install pipwin
pipwin install pyaudio

# OR install Visual C++ Build Tools from Microsoft
```

### Issue 6: "Permission denied" on .venv\Scripts\activate

**Cause**: Execution policy

**Solution**:
```powershell
# Set execution policy temporarily
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activating
.\.venv\Scripts\activate
```

---

## Verification of Components

### 1. Python Installation
```powershell
python --version
# Expected: Python 3.11.x
```

### 2. Virtual Environment
```powershell
# Activate venv
.\.venv\Scripts\activate

# Check pip is from venv
where pip
# Should show: ..\AI_Object_Assistant\.venv\Scripts\pip.exe
```

### 3. Key Dependencies
```powershell
# Check each import works
python -c "import torch; print('PyTorch OK')"
python -c "import cv2; print('OpenCV OK')"
python -c "import speech_recognition; print('SpeechRecognition OK')"
python -c "import pyttsx3; print('pyttsx3 OK')"
```

### 4. Webcam Access
```powershell
python -c "import cv2; cap = cv2.VideoCapture(0); print('Webcam OK' if cap.isOpened() else 'Webcam FAILED'); cap.release()"
```

### 5. Microphone Access
```powershell
python -c "import speech_recognition as sr; r = sr.Recognizer(); print('Microphone OK' if sr.Microphone().list_microphone_indexes() else 'Microphone FAILED')"
```

---

## First Run Setup

### Run 1: Initial Execution

```powershell
python main.py
```

**First run (30-60 seconds):**
- YOLO model downloading (~40MB)
- Model loading into memory
- Webcam initialization
- Display window opening

**Subsequent runs (5-10 seconds):**
- YOLO model cached locally
- Much faster startup

### Windows Permissions Dialogs

You may see these dialogs (normal):

1. **Camera permission**: Click "Allow"
2. **Microphone permission**: Click "Allow"
3. **Windows Defender/Firewall**: Click "Allow"

### Initial Status

Once running, you should see:
- OpenCV window opened
- Webcam feed showing
- Status: "Ready - press V to ask about an object"
- FPS counter in top right
- Detected objects list at bottom

---

## Hardware Acceleration (Optional)

### Enable GPU Support (NVIDIA Only)

If you have NVIDIA GPU:

```powershell
# Install CUDA support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# YOLOv8 will automatically use GPU
```

**Benefits:**
- 2-3x faster inference
- More stable FPS
- Can handle higher resolution

---

## Troubleshooting Installation

### Check YOLO Model Cache

```powershell
# YOLOv8 caches model at:
# Windows: %USERPROFILE%\AppData\Local\yolo

# Check if model exists:
echo %USERPROFILE%\AppData\Local\yolo
```

### Clear Cache (if model corrupted)

```powershell
# Remove model cache
Remove-Item -Recurse "$env:USERPROFILE\AppData\Local\yolo"

# Restart application (will redownload)
python main.py
```

### Check Internet Connection

```powershell
# Test connectivity
Test-NetConnection -ComputerName github.com -Port 443
# Should show: TcpTestSucceeded : True
```

### Full Fresh Install

If everything fails:

```powershell
# Deactivate venv
deactivate

# Remove venv
Remove-Item -Recurse .\.venv

# Clear Python cache
python -B -c "import shutil; shutil.rmtree('__pycache__', ignore_errors=True)"

# Remove YOLO cache
Remove-Item -Recurse "$env:USERPROFILE\AppData\Local\yolo"

# Start fresh
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python verify_all.py
```

---

## Next Steps

Once installation is complete:

1. Read [USAGE_GUIDE.md](USAGE_GUIDE.md) for how to use the application
2. Read [DOCUMENTATION.md](DOCUMENTATION.md) for technical details
3. Run `python main.py` to launch the application
4. Press V and try asking about objects!

---

## Support

If you encounter issues:

1. Check the error message carefully
2. Search this document for the issue
3. Try the solution
4. Run `python verify_all.py` to check system
5. Check logs in Python console

**Common successful installation time:** 10-15 minutes

**Happy coding!** 🚀

# Internship Project Technical Report

## Title Page

| Field | Details |
|---|---|
| Title of Problem Statement | Vision Language Model for Object Identification on IoT EDGE Device |
| Category of Problem Statement | Artificial Intelligence, Computer Vision, IoT Edge Computing |
| Name of Student | Varkala Shashidhar<br>Aditya Dass<br>B. Jai Aditya |
| Roll No. | 160723735091<br>16072373576<br>160723735094 |
| Section | B |
| Department | Electronics and Communication Engineering |
| College Name | Methodist College of Engineering and Technology, Hyderabad |
| Submitted At | Centre of Excellence - IIoT, MCET, Abids, Hyderabad |
| Internship Organization | PRAGYATMIKA |
| Date of Submission | 05/12/2026 |

---

## Table of Contents

1. Project Description
2. Project Analysis
3. Resource Specification Report
4. Project Design Document
5. Project Test Document
6. Project Output
7. Project Execution
8. Conclusion
9. Future Improvements
10. Self-Criticism of Execution

---

## 1. Project Description

### 1.1 Introduction to the Project

The project titled "Vision Language Model for Object Identification on IoT EDGE Device" is an edge-AI application that combines real-time computer vision with voice-based interaction. The system captures live video through a webcam, detects visible objects using a YOLO-World object detection model, accepts spoken queries from the user, and responds through both screen text and speech.

The project demonstrates how artificial intelligence can be executed locally on a laptop or edge device without depending on cloud vision APIs. This makes the solution suitable for privacy-sensitive, low-connectivity, and cost-conscious environments.

### 1.2 Purpose of Project

The purpose of the project is to develop a smart assistant that can answer object-presence questions such as:

- "Is there a laptop?"
- "Can you see a bottle?"
- "Is a chair present?"

The system performs live object detection, understands the object mentioned in the voice query, matches it with current detections, and gives a natural response.

### 1.3 Importance of Project

This project is important because it shows a practical implementation of AI at the edge. It reduces dependency on cloud servers, keeps camera data local, and creates a hands-free method for checking objects in a physical environment. Such systems can support accessibility, smart classrooms, home automation, laboratory inventory checks, and low-cost AI demonstrations.

### 1.4 Challenges Due to Problem Statement

The main challenges identified during execution were:

| Challenge | Description | Implemented Handling |
|---|---|---|
| Real-time detection | Object detection must run continuously without heavy delay. | Lightweight YOLO-World inference with 640 image size and optimized webcam loop. |
| Voice recognition | Speech input may fail because of background noise or microphone limitations. | SpeechRecognition integration with timeouts and fallback handling. |
| Natural query variation | Users may say "mobile", "phone", or "smartphone" for the same object. | Synonym mapping and query normalization. |
| Temporary detection flicker | Objects may disappear briefly due to lighting, motion, or camera blur. | Detection memory with time-to-live buffering. |
| Edge deployment constraints | Edge devices may have limited CPU, RAM, and storage. | Modular Python design and configurable model/settings. |

### 1.5 Proposed Solution

The proposed solution is a Python-based local application named AI Object Assistant. It uses:

- OpenCV for webcam input and visual dashboard display.
- Ultralytics YOLO-World for prompted open-vocabulary object detection.
- SpeechRecognition and PyAudio for microphone-based voice queries.
- pyttsx3 for local text-to-speech output.
- A query processing layer for object extraction, synonym handling, and response generation.

### 1.6 Target Users of Application

- Students and researchers learning edge AI and computer vision.
- Elderly users or users with mobility limitations.
- Laboratory and workshop users who need hands-free object confirmation.
- Smart home or smart classroom prototype users.
- Developers building local AI assistant applications.

### 1.7 Target Beneficiaries of Application

The main beneficiaries are educational institutions, AI/IoT learners, accessibility-focused users, and organizations that need privacy-preserving object identification without cloud dependency.

---

## 2. Project Analysis

### 2.1 Feasibility Study Report

#### 2.1.1 Technical Feasibility

The project is technically feasible using a standard Windows laptop, webcam, microphone, and Python environment. The implemented system uses YOLO-World through the Ultralytics library and can run locally after dependency and model setup. The code is modular, making it possible to migrate the same logic to future IoT edge devices such as Raspberry Pi or NVIDIA Jetson.

#### 2.1.2 Operational Feasibility

The application is simple to operate. The user starts the program, allows webcam/microphone access, presses `V` for a voice query, asks about an object, and receives a spoken and visual response. The workflow is suitable for demonstrations and educational use.

#### 2.1.3 Economic Feasibility

The system uses open-source Python libraries and commonly available hardware. No paid cloud vision API, paid speech API, or proprietary dashboard is required. This makes the solution economically feasible for student projects and prototype demonstrations.

#### 2.1.4 Time Feasibility

The project was completed in phases: requirement study, object detection setup, voice integration, query matching, UI/dashboard improvement, testing, documentation, and final packaging. The modular approach made it possible to complete the project within the internship timeline.

### 2.2 System Study Report

#### 2.2.1 Interview Reports

Informal requirement discussions were considered from the perspective of students, mentors, and potential users. The common expectations were that the system should be easy to run, should not require cloud setup, should show visible object outputs, and should provide simple voice interaction.

#### 2.2.2 Case Studies

| Case Study | Observation | Project Relevance |
|---|---|---|
| Smart home object assistant | Users want quick confirmation of object presence. | The system answers object queries from live camera input. |
| Laboratory/workshop item check | Users need to confirm tools or objects without interrupting work. | Voice-based checking supports hands-free operation. |
| Privacy-focused vision systems | Cloud video upload may not be acceptable. | Local edge processing keeps camera data on device. |

#### 2.2.3 Literature Survey

The project is based on established concepts in real-time object detection, edge AI, speech processing, and human-computer interaction. YOLO-based object detection is widely used because it provides a strong balance of speed and accuracy. Edge computing is preferred when latency, privacy, and connectivity are important.

#### 2.2.4 References Used

- Ultralytics YOLO and YOLO-World documentation.
- OpenCV Python documentation.
- SpeechRecognition Python library documentation.
- pyttsx3 offline text-to-speech documentation.
- Python packaging and virtual environment documentation.

### 2.3 Analysis Report

#### 2.3.1 System Block Diagram

```text
Webcam Input -> OpenCV Frame Capture -> YOLO-World Detection
                                          |
Microphone Input -> Speech Recognition -> Query Parser
                                          |
Detected Objects + Parsed Query -> Matching Engine -> Response Generator
                                          |
                              OpenCV Dashboard + Speaker Output
```

#### 2.3.2 System Flow Diagram

```text
Start
  |
Load configuration and YOLO model
  |
Initialize voice system and webcam
  |
Capture video frame
  |
Run object detection
  |
Display detections on local dashboard
  |
Did user press V?
  |-- No -> Continue detection loop
  |-- Yes -> Listen to voice query
              |
          Convert speech to text
              |
          Extract requested object
              |
          Set YOLO-World prompt if required
              |
          Match query against detected objects
              |
          Speak and display response
              |
          Continue detection loop
  |
Did user press Q?
  |-- Yes -> Release camera and exit
  |-- No -> Continue
```

#### 2.3.3 Project Requirement Specification

| Requirement Type | Specification |
|---|---|
| Functional | Detect objects from live webcam feed. |
| Functional | Accept voice query through microphone. |
| Functional | Match requested object with current detections. |
| Functional | Respond using screen text and speech. |
| Functional | Save screenshot when screenshot intent is spoken. |
| Non-functional | Run locally with minimum cloud dependency. |
| Non-functional | Provide understandable UI and status messages. |
| Non-functional | Handle camera/model/voice errors gracefully. |

#### 2.3.4 Task List and Priorities

| Priority | Task | Status |
|---|---|---|
| High | Implement real-time webcam capture | Completed |
| High | Integrate YOLO/YOLO-World detection | Completed |
| High | Add voice query capture | Completed |
| High | Add object query matching | Completed |
| Medium | Add detection memory and smoothing | Completed |
| Medium | Improve local dashboard UI | Completed |
| Medium | Add screenshot and quit intents | Completed |
| Medium | Write tests and documentation | Completed |
| Low | Prepare future IoT deployment path | Documented |

#### 2.3.5 Time Plan

| Phase | Activity |
|---|---|
| Phase 1 | Requirement study and project setup |
| Phase 2 | Webcam and OpenCV pipeline |
| Phase 3 | YOLO model integration |
| Phase 4 | Voice input and speech output |
| Phase 5 | Query parser and matching engine |
| Phase 6 | UI/dashboard enhancement |
| Phase 7 | Testing, debugging, and documentation |
| Phase 8 | Final submission package preparation |

---

## 3. Resource Specification Report

### 3.1 Hardware

#### Bill of Material

| Component | Quantity | Purpose |
|---|---:|---|
| Laptop/Desktop PC | 1 | Runs the application and AI inference |
| Webcam/Built-in Camera | 1 | Captures live video frames |
| Microphone | 1 | Captures voice query |
| Speaker/Headphones | 1 | Plays text-to-speech response |
| Display Monitor | 1 | Shows local dashboard and detection results |

#### Development Board / Microcontroller Specification

The final executed project runs on a Windows laptop/desktop as an IoT edge prototype. No external microcontroller is required for the submitted execution. Future deployment can target Raspberry Pi 4/5 or NVIDIA Jetson Nano/Orin Nano after model optimization.

### 3.2 Software

| Software / IDE | Specification |
|---|---|
| Operating System | Windows 10/11 |
| Programming Language | Python 3.11+ |
| IDE | Visual Studio Code |
| Version Control | Git |
| Package Manager | pip |

#### Python Libraries

| Library | Use |
|---|---|
| ultralytics | YOLO and YOLO-World object detection |
| opencv-python | Webcam capture and dashboard rendering |
| SpeechRecognition | Speech-to-text interface |
| pyttsx3 | Offline text-to-speech output |
| pyaudio | Microphone audio input |
| numpy | Numerical and image array processing |

### 3.3 Machine Learning / Computer Vision Models

| Model | Specification |
|---|---|
| YOLO-World | Prompted open-vocabulary object detection |
| Model File | `yolov8s-worldv2.pt` as configured in `config.py` |
| Input Size | 640 image size for inference |
| Confidence Threshold | 0.20 configured for open-vocabulary detection |
| Object Coverage | Common indoor/outdoor prompts plus custom query prompts |

### 3.4 IoT Dashboard / Application

The project uses a local OpenCV dashboard instead of a cloud IoT dashboard. The dashboard displays:

- Live webcam feed.
- Bounding boxes and object labels.
- Confidence values.
- FPS counter.
- Current voice query.
- System response.
- Active YOLO-World prompt.
- Recent/stable detected objects.

This local dashboard is suitable for edge-AI execution because it avoids cloud latency and keeps visual data on the device.

---

## 4. Project Design Document

### 4.1 Modules of Project

| Module | Responsibility |
|---|---|
| `main.py` | Application loop, webcam control, UI dashboard, keyboard control |
| `detector.py` | YOLO/YOLO-World model loading, detection, drawing, prompt handling |
| `voice.py` | Voice input, speech recognition, text-to-speech |
| `assistant.py` | Query parsing, response generation, command intents |
| `utils.py` | FPS tracking, query matching, prompt extraction, formatting |
| `object_memory.py` | TTL-based detection memory |
| `object_mapper.py` | Object alias and vocabulary support |
| `config.py` | Centralized system settings |

### 4.2 Hardware Schematic

```text
                +-----------------------------+
                |     Laptop / Edge Device    |
                |                             |
Camera -------->|  USB/Built-in Camera Input  |
Microphone ---->|  Audio Input                |
Speaker <-------|  Audio Output               |
Display <-------|  OpenCV Dashboard Output    |
                |                             |
                |  Python + YOLO-World Model  |
                +-----------------------------+
```

### 4.3 Pseudo Code / Algorithm

```text
Initialize configuration
Load YOLO-World model
Initialize voice assistant
Open webcam

while application is running:
    read frame from webcam
    run object detection on frame
    store detected objects in memory buffer
    draw bounding boxes and dashboard UI
    show frame to user

    if user presses V:
        listen for voice query
        convert speech to text
        if query means screenshot:
            save current frame
        else if query means quit:
            exit application
        else:
            extract requested object
            set YOLO-World prompt
            compare requested object with detections
            generate response
            display and speak response

    if user presses Q:
        exit application

release webcam
close windows
```

### 4.4 Final Source Code of Project

The final source code is available in the project folder:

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
```

The code is modular and includes comments/docstrings for important classes and functions.

### 4.5 Cloud Dashboard / Application Design Steps

The executed project uses a local dashboard. Design steps:

1. Capture webcam frames using OpenCV.
2. Run object detection on each frame.
3. Draw bounding boxes, labels, and confidence values.
4. Add status panels for FPS, query, response, and prompts.
5. Refresh dashboard continuously until the user exits.

### 4.6 Final Source Code for IoT Dashboard / IDE Design

The local dashboard logic is implemented mainly in `main.py` and `detector.py`. OpenCV is used to render the live video, detection overlays, status messages, and object summaries.

### 4.7 Final Source Code for Machine Learning Model

The ML model is used through the Ultralytics API. Custom model training is not part of the final execution. The model integration code is implemented in `detector.py`, and model configuration is defined in `config.py`.

### 4.8 Structure and Samples of Dataset

No custom dataset was collected or trained for the final execution. The project uses a pretrained YOLO-World model with prompt-based object detection. For future fine-tuning, a dataset structure can be:

```text
dataset/
  images/
    train/
    val/
  labels/
    train/
    val/
  data.yaml
```

---

## 5. Project Test Document

### 5.1 Test Cases of Project Hardware

| Test Case | Expected Result | Status |
|---|---|---|
| Webcam connection test | Webcam feed opens successfully | Passed |
| Microphone test | Voice input is captured | Passed |
| Speaker test | System response is audible | Passed |
| Display test | OpenCV window shows dashboard | Passed |

### 5.2 Test Cases of Project Software

| Test Case | Expected Result | Status |
|---|---|---|
| Start application | Model, voice system, and webcam initialize | Passed |
| Press `V` | System enters listening mode | Passed |
| Press `Q` | Application exits safely | Passed |
| Screenshot command | Screenshot is saved in `screenshots/` | Passed |
| Invalid/noisy voice | System handles failure without crash | Passed |

### 5.3 Test Cases of Machine Learning Model

| Test Case | Expected Result | Status |
|---|---|---|
| Common object visible | Object label appears with bounding box | Passed |
| Object query match | Correct positive response is generated | Passed |
| Object absent | Correct negative response is generated | Passed |
| Prompt update | YOLO-World searches for requested object | Passed |
| Low-confidence objects | Threshold filters uncertain detections | Passed |

---

## 6. Project Output

### 6.1 Image of Connected Working Hardware

Add final photograph here:

```text
Laptop/Desktop + Webcam + Microphone + Speaker/Headphones
```

Recommended file location: `screenshots/hardware_setup.jpg`

### 6.2 Screenshot of Working Software Output

Add screenshots showing:

- Live webcam dashboard.
- Bounding boxes and object labels.
- FPS counter.
- Voice query and response text.

Recommended file location: `screenshots/software_output.png`

### 6.3 Screenshot of Working Dashboard / App Output

The OpenCV local dashboard is the working app dashboard. Add screenshot:

```text
AI Object Assistant - Edge Demo window
```

### 6.4 Screenshot of Working Machine Learning Model Output

Add screenshot showing object detection labels and confidence values on the webcam feed.

---

## 7. Project Execution

### 7.1 Step-by-Step Execution

1. Open terminal in `AI_Object_Assistant`.
2. Create a virtual environment:

```powershell
python -m venv .venv
```

3. Activate the virtual environment:

```powershell
.\.venv\Scripts\activate
```

4. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Run the application:

```powershell
python main.py
```

6. Use controls:

| Key | Action |
|---|---|
| `V` | Ask a voice query |
| `Q` | Quit application |

### 7.2 Precautions

- Ensure the webcam is not being used by another application.
- Keep the room well-lit for better detection.
- Speak clearly in a low-noise environment.
- Allow camera and microphone permissions in Windows settings.
- Use Python 3.11+ and install dependencies inside a virtual environment.
- On first model run, allow time for model download if the model file is not already present.

---

## 8. Conclusion

The project successfully implements a local edge-AI assistant for object identification through computer vision and voice interaction. It captures live camera input, detects objects using YOLO-World, accepts natural spoken queries, and responds through both visual and audio feedback. The final system is modular, practical, and suitable for educational demonstration as well as future IoT edge deployment.

---

## 9. Future Improvements

- Deploy the system on Raspberry Pi or NVIDIA Jetson hardware.
- Add a web-based dashboard for remote LAN monitoring.
- Add multilingual speech recognition and response.
- Fine-tune a custom YOLO model for institution-specific objects.
- Add object location descriptions such as left, right, near, and far.
- Store detection history for analytics and audit reports.

---

## 10. Self-Criticism of Execution

The project successfully demonstrates the core concept, but some limitations remain. Detection accuracy depends on lighting, camera quality, prompt wording, and object visibility. The current dashboard is local rather than cloud-based. Speech recognition can be affected by background noise and microphone quality. A future version should include a dedicated embedded hardware deployment, a better offline speech model, and a custom-trained dataset for improved accuracy in selected environments.


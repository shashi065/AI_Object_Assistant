# Internship Project Presentation

## Presentation Title

Vision Language Model for Object Identification on IoT EDGE Device

Prepared by: Varkala Shashidhar, Aditya Dass, B. Jai Aditya  
Roll No.: 160723735091, 16072373576, 160723735094  
Department and Section: ECE, B  
Internship Organization: PRAGYATMIKA  
Submitted at: Centre of Excellence - IIoT, MCET, Hyderabad

---

## Slide 1: Introduction

**Title:** Vision Language Model for Object Identification on IoT EDGE Device

Content:

- Name of Internship: Industry Internship Program on IIoT / Edge AI
- Student Name: Varkala Shashidhar, Aditya Dass, B. Jai Aditya
- Roll No.: 160723735091, 16072373576, 160723735094
- Department and Section: ECE, B
- Internship Organization: PRAGYATMIKA
- Submitted at: Centre of Excellence - IIoT, MCET, Hyderabad

Speaker note:

Good morning/afternoon. Our names are Varkala Shashidhar, Aditya Dass, and B. Jai Aditya, and we completed our internship project on "Vision Language Model for Object Identification on IoT EDGE Device." The project demonstrates a local AI assistant that detects objects using a camera and answers voice queries from the user.

---

## Slide 2: Acknowledgement

Content:

- Thanks to PRAGYATMIKA.
- Thanks to Centre of Excellence - IIoT, MCET.
- Thanks to mentors and faculty coordinators.
- Thanks to department for technical guidance and support.

Speaker note:

I sincerely thank my mentors, faculty members, and the internship organization for their support throughout the project execution.

---

## Slide 3: Internship Organization Details

Content:

- Organization: PRAGYATMIKA.
- Training focus: IIoT, AI, automation, embedded systems, and edge computing.
- Internship mode: Project-based technical learning.
- Project execution location: Centre of Excellence - IIoT, MCET, Abids, Hyderabad.

---

## Slide 4: Problem Statement

Content:

- Users often need to confirm whether a particular object is present nearby.
- Manual searching is time-consuming and not always convenient.
- Cloud vision systems can create privacy, cost, and internet-dependency concerns.
- The project solves this by running object detection locally and allowing voice queries.

Problem statement:

To develop an AI-based edge system that identifies objects from a live camera feed and responds to user voice queries about object presence.

---

## Slide 5: Category / Domain of Problem

Content:

- Artificial Intelligence.
- Computer Vision.
- IoT Edge Computing.
- Voice Interaction.
- Human-Computer Interaction.

---

## Slide 6: Solution Approach

Content:

1. Capture live video from webcam.
2. Detect objects using YOLO-World.
3. Show detections on a local OpenCV dashboard.
4. Accept voice query through microphone.
5. Extract requested object from query.
6. Match query with detected objects.
7. Respond through text and speech.

Speaker note:

The main idea is to combine vision and language interaction in a lightweight edge application.

---

## Slide 7: Target Users and Beneficiaries

Content:

Target users:

- Students and AI/IoT learners.
- Elderly users or users with mobility limitations.
- Smart home users.
- Laboratory and workshop users.
- Researchers and prototype developers.

Target beneficiaries:

- Educational institutions.
- Accessibility-focused users.
- Smart environment developers.
- Organizations needing privacy-preserving vision systems.

---

## Slide 8: Feasibility of Solution

Content:

| Feasibility Type | Explanation |
|---|---|
| Technical | Uses Python, OpenCV, YOLO-World, and standard laptop hardware. |
| Operational | Easy to run with simple keyboard controls and voice queries. |
| Economic | Uses open-source software and common hardware. |
| Time | Modular execution allowed completion within internship duration. |

---

## Slide 9: Technology Stack

Content:

| Component | Technology |
|---|---|
| Language | Python 3.11+ |
| Computer Vision | OpenCV |
| AI Model | Ultralytics YOLO-World |
| Voice Input | SpeechRecognition, PyAudio |
| Voice Output | pyttsx3 |
| Data Processing | NumPy |
| IDE | Visual Studio Code |
| Dashboard | Local OpenCV UI |

---

## Slide 10: System Block Diagram

Content:

```text
Webcam -> OpenCV -> YOLO-World Detection -> Detected Object List
                                                        |
Microphone -> Speech Recognition -> Query Parser -------|
                                                        |
                                                Matching Engine
                                                        |
                                      OpenCV Dashboard + Voice Response
```

Speaker note:

The webcam and microphone are the two inputs. The AI model detects objects, the speech system understands the query, and the matching engine generates the final response.

---

## Slide 11: System Flow Diagram

Content:

```text
Start
  |
Load model and open webcam
  |
Detect objects continuously
  |
Display output on dashboard
  |
Press V for voice query
  |
Recognize speech and extract object
  |
Match object with detection results
  |
Speak and display answer
  |
Continue or quit with Q
```

---

## Slide 12: Modules of System

Content:

| Module | Function |
|---|---|
| `main.py` | Main loop, dashboard, keyboard controls |
| `detector.py` | YOLO-World detection and bounding boxes |
| `voice.py` | Speech recognition and text-to-speech |
| `assistant.py` | Query parsing and response generation |
| `utils.py` | Matching, formatting, FPS tracking |
| `object_memory.py` | Detection memory buffer |
| `config.py` | Centralized settings |

---

## Slide 13: Hardware Block Diagram and Components

Content:

```text
Camera + Microphone -> Laptop / Edge Device -> Display + Speaker
```

Components:

- Laptop/Desktop PC.
- Webcam or built-in camera.
- Microphone.
- Speaker/headphones.
- Display monitor.

---

## Slide 14: Software Architecture

Content:

- Input layer: Webcam and microphone.
- Processing layer: YOLO-World detector, query parser, matching engine.
- State layer: Detection memory and configuration.
- Output layer: OpenCV dashboard and text-to-speech.

Speaker note:

The architecture separates input, processing, state management, and output. This makes the project easier to test and extend.

---

## Slide 15: Libraries and Specifications

Content:

| Library | Specification / Role |
|---|---|
| `ultralytics` | YOLO and YOLO-World model API |
| `opencv-python` | Camera capture and UI drawing |
| `SpeechRecognition` | Speech-to-text |
| `pyttsx3` | Offline text-to-speech |
| `pyaudio` | Audio input |
| `numpy` | Image data processing |

---

## Slide 16: Machine Learning Model

Content:

- Model type: YOLO-World object detection.
- Configured model: `yolov8s-worldv2.pt`.
- Detection mode: Prompted open-vocabulary detection.
- Input: Live webcam frame.
- Output: Object label, confidence score, bounding box.
- Model integration file: `detector.py`.

---

## Slide 17: IoT Cloud / App Specification

Content:

- The final execution uses a local edge dashboard.
- Dashboard is built with OpenCV.
- No cloud dashboard is required for final working.
- This improves privacy and reduces internet dependency.
- Future scope: Add web dashboard or cloud logging if required.

---

## Slide 18: Output of Project

Content to include:

- Screenshot of live camera feed.
- Screenshot of detected object with bounding box.
- Screenshot of voice query result.
- Short working video clip.
- Photograph of hardware setup.

Speaker note:

This slide should show the actual final execution screenshots from the `screenshots/` folder.

---

## Slide 19: Advantages of Project

Content:

- Runs locally on edge hardware.
- Reduces privacy risk.
- Works with common laptop hardware.
- Supports hands-free voice interaction.
- Useful for education and prototyping.
- Modular and easy to extend.

---

## Slide 20: Real-Life Applications

Content:

- Smart homes.
- Smart classrooms.
- Healthcare and elder care support.
- Laboratory and workshop item checking.
- Security and monitoring prototypes.
- Accessibility systems.

---

## Slide 21: Impact and SDGs

Content:

| SDG | Contribution |
|---|---|
| SDG 4: Quality Education | Practical AI/IoT learning project. |
| SDG 9: Industry, Innovation and Infrastructure | Demonstrates edge AI innovation. |
| SDG 10: Reduced Inequalities | Voice interaction supports accessibility. |
| SDG 11: Sustainable Cities and Communities | Can support smart indoor environments. |

---

## Slide 22: Roles and Responsibilities

Content:

- Requirement analysis.
- Project setup.
- AI model integration.
- Voice module implementation.
- Local dashboard design.
- Testing and debugging.
- Documentation and presentation preparation.

---

## Slide 23: Tasks Completed

Content:

- Webcam object detection implemented.
- YOLO-World prompt-based detection integrated.
- Voice query flow implemented.
- Text-to-speech response added.
- Detection memory added.
- Dashboard interface completed.
- Test files and documentation prepared.

---

## Slide 24: Internship Experience

Content:

- Learned practical AI model integration.
- Learned debugging of camera and audio systems.
- Understood edge computing constraints.
- Improved Python modular coding skills.
- Learned professional documentation and demo preparation.

---

## Slide 25: Scope of Improvement

Content:

- Deploy on Raspberry Pi or Jetson.
- Add multilingual voice support.
- Add web or mobile dashboard.
- Fine-tune model on custom dataset.
- Add object position and distance estimation.
- Store detection logs for analytics.

---

## Slide 26: Support and Co-operation

Content:

- Support from PRAGYATMIKA mentors.
- Guidance from faculty and department.
- Access to project guidelines and evaluation structure.
- Feedback during implementation and documentation.

---

## Slide 27: Conclusion

Content:

The project successfully demonstrates an edge-AI object identification assistant that uses live camera input, YOLO-World object detection, voice query processing, and speech response. It is a practical, low-cost, privacy-preserving solution and can be extended further for smart environments and assistive applications.

---

## Slide 28: Testimonial

Content:

I am thankful to my institution, department, PRAGYATMIKA, and mentors for providing this opportunity. The internship helped me gain practical experience in AI, IoT edge computing, computer vision, voice interaction, and technical project execution.

---

## Slide 29: Thank You

Content:

Thank You  
Questions and Answers


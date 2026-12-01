# Internship Project Experience Report

## Title Page

| Field | Details |
|---|---|
| Logo | PRAGYATMIKA logo to be placed here |
| Name of Student | Varkala Shashidhar<br>Aditya Dass<br>B. Jai Aditya |
| Roll No. | 160723735091<br>16072373576<br>160723735094 |
| Department and Section | ECE, B |
| Name of Internship Program | Industry Internship Program on IIoT / Edge AI |
| Organization Name | PRAGYATMIKA |
| Submitted At | Centre of Excellence - IIoT, Methodist College of Engineering and Technology, Abids, Hyderabad |
| Date of Internship | [Internship Dates] |
| Name of Mentor | Dr. R. Anil Kumar<br>Associate Professor, Dept. of ECE |

---

## Table of Contents

1. Acknowledgement
2. Information About the Company
3. Information About the Internship Position
4. Description of Internship Experience
5. Technologies Worked On
6. Problem Statement Received
7. Solution Approach
8. Responsibilities Covered
9. Challenges Faced
10. Test Results
11. Screenshots and Images of Project Working
12. Impact Created by the Solution
13. Sustainable Development Goals
14. Conclusion

---

## 1. Acknowledgement

I would like to express my sincere gratitude to PRAGYATMIKA and the Centre of Excellence - IIoT, Methodist College of Engineering and Technology, Hyderabad, for providing me the opportunity to complete this internship project. I am thankful to my mentors, faculty coordinators, and department for their continuous guidance, technical suggestions, and support during the project execution.

This internship helped me understand the practical process of converting an AI-based idea into a working prototype. I also thank my peers and evaluators for their feedback, which helped improve the project quality.

---

## 2. Information About the Company

PRAGYATMIKA is an internship and skill-development organization focused on practical learning in emerging technologies such as Industrial Internet of Things, embedded systems, artificial intelligence, automation, and edge computing. Through the Centre of Excellence - IIoT at MCET, the organization provides students with project-based exposure, mentorship, and opportunities to work on real-world problem statements.

---

## 3. Information About the Internship Position

During the internship, I worked as a student intern on an AI and IoT edge computing problem statement. My role involved requirement analysis, technology selection, software development, testing, documentation, and demonstration preparation. The internship position required both technical implementation and professional project reporting.

---

## 4. Description of Internship Experience

The internship experience was practical and application-oriented. I worked on a project titled "Vision Language Model for Object Identification on IoT EDGE Device." The project required me to build a system that can identify objects from a live camera feed and answer user questions through voice interaction.

The internship helped me connect multiple technical domains:

- Computer vision.
- Machine learning model integration.
- Voice input and text-to-speech output.
- Python application development.
- Edge computing concepts.
- User interface design using OpenCV.
- Testing and technical documentation.

---

## 5. Technologies Worked On

| Technology | Purpose in Project |
|---|---|
| Python 3.11 | Main programming language |
| OpenCV | Webcam capture, frame display, dashboard rendering |
| Ultralytics YOLO-World | Object detection and prompted object search |
| SpeechRecognition | Converting spoken query into text |
| PyAudio | Capturing microphone input |
| pyttsx3 | Local text-to-speech response |
| NumPy | Image and numerical data handling |
| VS Code | Development environment |
| Git | Source code management |

---

## 6. Problem Statement Received

The problem statement was to build a vision-language object identification system for an IoT edge device. The system should identify objects in the surrounding environment and allow a user to ask whether a specific object is present.

In simple terms, the system answers questions such as:

- "Is there a bottle?"
- "Can you see a laptop?"
- "Is a chair visible?"

The application should work locally and demonstrate the concept of AI execution on edge hardware.

---

## 7. Solution Approach

The solution was developed as a modular Python application named AI Object Assistant.

The approach followed was:

1. Capture live video using OpenCV.
2. Run object detection using YOLO-World.
3. Display detected objects with bounding boxes and confidence values.
4. Capture voice query when the user presses `V`.
5. Convert speech to text.
6. Extract the requested object from the query.
7. Match the requested object with detected objects.
8. Generate a natural response.
9. Speak the response and display it on the dashboard.

This approach keeps camera data and AI inference local to the device, which supports privacy and edge computing.

---

## 8. Responsibilities Covered

My responsibilities during the project included:

- Understanding the problem statement and preparing requirements.
- Selecting the technology stack.
- Setting up the Python development environment.
- Implementing webcam-based object detection.
- Integrating YOLO-World for open-vocabulary detection.
- Developing the voice query workflow.
- Implementing query matching and synonym handling.
- Designing the local dashboard using OpenCV.
- Testing hardware and software behavior.
- Preparing technical documentation, presentation content, and video script.

---

## 9. Challenges Faced

| Challenge | Explanation | Resolution |
|---|---|---|
| Model setup | YOLO model dependencies and first-time download needed correct setup. | Used `requirements.txt` and documented installation steps. |
| Detection variation | Object labels may vary from user wording. | Added synonym mapping and object prompt extraction. |
| Voice accuracy | Background noise can reduce speech recognition accuracy. | Added short query guidance and timeout handling. |
| Camera quality | Low light affects detection. | Added dashboard feedback and recommended good lighting. |
| Real-time performance | Continuous detection can use CPU resources. | Used configurable model and image size settings. |

---

## 10. Test Results

| Test Area | Test Performed | Result |
|---|---|---|
| Webcam | Camera feed opens and displays | Passed |
| Object Detection | Common objects detected in live frame | Passed |
| Voice Input | Query recorded after pressing `V` | Passed |
| Query Matching | Requested object matched with detection list | Passed |
| Voice Output | Response spoken through speaker | Passed |
| Dashboard | Detection labels and status displayed | Passed |
| Exit Flow | Application closes with `Q` | Passed |

The system performed successfully for common indoor objects such as laptop, bottle, chair, cup, phone, person, and book under normal lighting conditions.

---

## 11. Screenshots and Images of Project Working

Add the final screenshots and images in this section before submission:

| Screenshot / Image | Description |
|---|---|
| Hardware setup image | Laptop, camera, microphone, and speaker/headphones |
| Live dashboard screenshot | OpenCV window with detections |
| Voice query screenshot | System listening/responding to query |
| Model output screenshot | Bounding boxes with confidence values |

Recommended folder: `screenshots/`

---

## 12. Impact Created by the Solution

The project creates impact in the following ways:

- Demonstrates privacy-preserving AI because visual data stays on the local system.
- Supports accessibility through voice-based interaction.
- Provides a low-cost prototype using common hardware.
- Helps students understand the integration of AI, IoT, and human-computer interaction.
- Can be extended for smart homes, classrooms, laboratories, and workshops.

---

## 13. Sustainable Development Goals

| SDG | Goal Name | How the Project Supports It |
|---|---|---|
| SDG 4 | Quality Education | Provides a practical learning project in AI, computer vision, and IoT edge computing. |
| SDG 9 | Industry, Innovation and Infrastructure | Demonstrates innovation in local AI processing and smart edge systems. |
| SDG 10 | Reduced Inequalities | Voice-based interaction can support users with mobility limitations. |
| SDG 11 | Sustainable Cities and Communities | Can be extended to smart homes, smart classrooms, and assistive environments. |
| SDG 12 | Responsible Consumption and Production | Uses existing consumer hardware and avoids unnecessary cloud infrastructure. |

---

## 14. Conclusion

The internship gave me valuable hands-on experience in developing an AI-based IoT edge application. I learned how to integrate computer vision, voice processing, local dashboards, and modular Python code into a working solution. The final project successfully identifies objects from a live camera feed and responds to user voice queries.

This internship improved my technical confidence, problem-solving ability, debugging skills, and understanding of professional project documentation. It also showed me the importance of building solutions that are practical, user-friendly, and aligned with real-world constraints.


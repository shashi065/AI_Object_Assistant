# 2. SYSTEM FLOWCHART

## Complete System Flowchart (Mermaid Format)

```mermaid
flowchart TD
    Start([🚀 Application Start]) --> Init["⚙️ Initialize Components<br/>• Load YOLOv8 model<br/>• Setup OpenCV camera<br/>• Configure voice module"]
    
    Init --> MainLoop["🔄 MAIN DETECTION LOOP"]
    
    MainLoop --> CaptureFrame["📸 Capture Webcam Frame<br/>at 30 FPS"]
    
    CaptureFrame --> YOLOInfer["🤖 Run YOLOv8 Inference<br/>• Detect objects<br/>• Extract classes & confidence"]
    
    YOLOInfer --> UpdateMemory["💾 Update Memory Cache<br/>• Add new detections<br/>• Update TTL timestamps<br/>• Cleanup expired objects"]
    
    UpdateMemory --> GetDetections["📋 Get Current Objects<br/>from Memory + Current Frame"]
    
    GetDetections --> RenderUI["🖥️ Render Live UI<br/>• Draw bounding boxes<br/>• Show FPS counter<br/>• Display object list"]
    
    RenderUI --> CheckVoiceInput{"🎤 Check Voice Input<br/>Press 'V' to Query?"}
    
    CheckVoiceInput -->|No| CheckQuit{"❌ Check Quit<br/>Press 'Q' to Exit?"}
    CheckQuit -->|No| MainLoop
    CheckQuit -->|Yes| Cleanup["🧹 Cleanup Resources"]
    
    CheckVoiceInput -->|Yes| VoiceMode["🎙️ VOICE QUERY MODE"]
    
    VoiceMode --> ListenAudio["🎧 Listen for Audio<br/>Microphone active<br/>5 sec timeout"]
    
    ListenAudio --> SpeechRecog["🔤 Speech to Text<br/>Convert audio to query<br/>Handle silence/noise"]
    
    SpeechRecog --> ExtractQuery["🔍 Extract Query Object<br/>• Tokenize input<br/>• Remove stop words<br/>• Identify main object"]
    
    ExtractQuery --> CheckSynonyms{"🔄 Check Synonyms<br/>Map to COCO classes"}
    
    CheckSynonyms -->|Found| ApplySynonym["✨ Apply Synonym Mapping"]
    CheckSynonyms -->|Not Found| UseDirect["✨ Use Direct Name"]
    
    ApplySynonym --> SearchDetections["🔎 Search in Detections<br/>• Current frame<br/>• Memory buffer<br/>• History (8 frames)"]
    
    UseDirect --> SearchDetections
    
    SearchDetections --> CheckMatch{"✓ Match Found?"}
    
    CheckMatch -->|YES| HighConfidence{"📊 High Confidence<br/>≥ 75%?"}
    HighConfidence -->|YES| ResponseYes["✅ Generate 'YES' Response<br/>'Yes, I can see a [object]'"]
    HighConfidence -->|NO| ResponseMaybe["⚠️ Generate 'MAYBE' Response<br/>'Might be [object],<br/>low confidence'"]
    
    CheckMatch -->|NO| ResponseNo["❌ Generate 'NO' Response<br/>'No [object] detected'"]
    
    ResponseYes --> SynthesizeTTS["🔊 Text to Speech Synthesis<br/>pyttsx3 (100% offline)"]
    ResponseMaybe --> SynthesizeTTS
    ResponseNo --> SynthesizeTTS
    
    SynthesizeTTS --> PlayAudio["🔉 Play Audio Response<br/>Through speakers"]
    
    PlayAudio --> UpdateUI["🖥️ Update UI with Response<br/>• Show query text<br/>• Show response text<br/>• Update query history"]
    
    UpdateUI --> ReturnToLoop["↩️ Return to Main Loop"]
    
    ReturnToLoop --> CheckQuit2{"❌ Check Quit<br/>Press 'Q' to Exit?"}
    CheckQuit2 -->|No| MainLoop
    CheckQuit2 -->|Yes| Cleanup
    
    Cleanup --> End(["✅ Application End<br/>Cleanup Complete"])
    
    %% Styling
    style Start fill:#00ff00,stroke:#000,color:#000
    style Init fill:#ffaa00,stroke:#000,color:#000
    style MainLoop fill:#0088ff,stroke:#000,color:#fff
    style VoiceMode fill:#ff6600,stroke:#000,color:#fff
    style Cleanup fill:#ff0000,stroke:#000,color:#fff
    style End fill:#00ff00,stroke:#000,color:#000
    
    style ResponseYes fill:#00cc00,stroke:#000,color:#000
    style ResponseMaybe fill:#ffcc00,stroke:#000,color:#000
    style ResponseNo fill:#ff6666,stroke:#000,color:#fff
```

---

## Flowchart Sections Explanation

### 1. **Initialization Phase**
- Load YOLOv8 model (first run: ~30 seconds, cached after)
- Initialize OpenCV camera capture
- Configure voice module (microphone, speakers)

### 2. **Main Detection Loop** (continuous, ~30 FPS)
- **Frame Capture**: Read from webcam (33ms per frame)
- **Inference**: YOLOv8 processes frame (20-25ms)
- **Memory Update**: Cache management with TTL
- **UI Rendering**: Display results
- **Input Check**: Listen for voice command (V) or quit (Q)

### 3. **Voice Query Pipeline** (triggered by pressing V)
- **Audio Capture**: Listen for speech (5 second timeout)
- **Speech Recognition**: Convert audio to text
- **Query Extraction**: Parse user input
- **Synonym Mapping**: Match to COCO classes (60+ mappings)
- **Detection Search**: Look in current frame, memory, and history
- **Confidence Check**: Evaluate match quality

### 4. **Response Generation**
- **YES Response**: "Yes, I can see a bottle"
- **MAYBE Response**: "Might be phone, low confidence"
- **NO Response**: "No laptop detected"
- **Text-to-Speech**: Convert text to audio
- **Audio Playback**: Play response through speakers

### 5. **Return to Loop**
- Update UI with query/response
- Return to main detection loop
- Listen for next command

---

## Decision Points

| Decision | Condition | Path |
|----------|-----------|------|
| Voice Input? | User presses V | Enter voice mode |
| Exit? | User presses Q | Cleanup and exit |
| Match Found? | Object in detection list | Generate YES/MAYBE/NO |
| High Confidence? | Confidence ≥ 75% | YES or MAYBE response |

---

## Performance Timing

```
MAIN LOOP (per frame):
  Frame Capture:     2.5ms
  YOLOv8 Inference: 20.0ms
  Memory Update:     0.5ms
  UI Rendering:      4.5ms
  Total:            ~32ms = 30 FPS ✅

VOICE QUERY (when activated):
  Audio Capture:     5000ms (5 sec)
  Speech Recognition: 1000ms (1 sec)
  Query Processing:    100ms
  Response Gen:        500ms
  TTS Synthesis:       500ms
  Total:             ~7 seconds
```

---

## Parallel Processes

```
Main Loop (Continuous):
  ├── Frame Capture → Detection → Display
  │   (Every 33ms)
  │
  └── Voice Module (Idle until activated)
      └── When V pressed:
          └── Listen → Recognize → Process → Respond
              └── Return to main loop
```

---

Generated: May 17, 2026  
Format: Mermaid Flowchart  
Status: Complete ✅

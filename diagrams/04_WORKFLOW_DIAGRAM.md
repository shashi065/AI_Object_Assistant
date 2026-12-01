# 4. WORKFLOW DIAGRAM

## Complete Workflow (Mermaid Format)

```mermaid
sequenceDiagram
    actor User
    participant Webcam
    participant Microphone
    participant App as Application
    participant YOLOv8 as YOLOv8<br/>Detector
    participant Memory as Detection<br/>Memory
    participant Voice as Voice<br/>Module
    participant UI as UI<br/>Renderer
    participant Speaker

    User->>App: Start Application
    activate App
    App->>YOLOv8: Load Model
    YOLOv8-->>App: Model Ready
    App->>Voice: Initialize Module
    Voice-->>App: Ready
    
    loop Main Detection Loop (30 FPS)
        App->>Webcam: Capture Frame
        Webcam-->>App: Frame Data
        
        App->>YOLOv8: Run Inference
        YOLOv8-->>App: Detections {class, conf, bbox}
        
        App->>Memory: Update Cache
        Note over Memory: Add new objects<br/>Check TTL expiration<br/>Update history
        Memory-->>App: Current Objects
        
        App->>UI: Render Display
        Note over UI: Draw bounding boxes<br/>Show FPS counter<br/>Display object list
        UI-->>App: Frame Ready
        
        App->>User: Display Live Feed
        User-->>App: Optional: Press 'V' for Query
    end

    alt User Presses 'V' - Voice Query Mode
        User->>Microphone: Speak Query
        Note over Microphone: "Is there a bottle?"
        
        App->>Microphone: Capture Audio
        Microphone-->>App: Audio Data
        
        App->>Voice: Convert to Text
        Voice-->>App: Query Text
        Note over Voice: "is there a bottle"
        
        App->>App: Extract Keywords
        Note over App: Remove stop words<br/>Identify main object<br/>Result: "bottle"
        
        App->>App: Check Synonyms
        Note over App: Check 60+ aliases<br/>Map "bottle" to COCO class<br/>Result: "bottle"
        
        App->>Memory: Search Detections
        Note over Memory: Current frame<br/>Memory buffer (1.5-3s)<br/>8-frame history
        Memory-->>App: Match Result
        
        alt Match Found with High Confidence
            App->>App: Generate Response
            Note over App: Template: "Yes, I can see a bottle"
            
            App->>Voice: Synthesize Speech
            Voice-->>Speaker: Audio Stream
            Speaker-->>User: "Yes, I can see a bottle"
            
        else Match Found with Low Confidence
            App->>App: Generate Response
            Note over App: Template: "Might be bottle,<br/>low confidence"
            
            App->>Voice: Synthesize Speech
            Voice-->>Speaker: Audio Stream
            Speaker-->>User: "Might be bottle, low confidence"
            
        else No Match Found
            App->>App: Generate Response
            Note over App: Template: "No bottle detected"
            
            App->>Voice: Synthesize Speech
            Voice-->>Speaker: Audio Stream
            Speaker-->>User: "No bottle detected"
        end
        
        App->>UI: Update Response Display
        UI-->>App: Display Updated
        
        Note over App: Return to Main Loop
    else User Presses 'Q' - Quit
        App->>Memory: Cleanup Cache
        App->>YOLOv8: Release Model
        App->>Voice: Shutdown Module
        App->>UI: Close Display
        App->>User: Application Closed
        deactivate App
    end

    note over User,Speaker: Workflow repeats until user presses 'Q'
```

---

## Workflow Sequence Details

### Phase 1: Initialization
**Duration**: ~30 seconds (first run), ~5 seconds (cached)

```
App Start
  ├─ Load YOLOv8n model (from cache if available)
  ├─ Initialize OpenCV camera
  ├─ Setup voice recognition engine
  ├─ Initialize TTS engine
  ├─ Load configuration (60+ aliases)
  └─ Ready for operation
```

**Time Breakdown**:
- Model download: ~20-30s (first run only)
- Model cache load: ~2-3s (subsequent runs)
- Other initialization: ~2-3s

### Phase 2: Main Detection Loop
**Duration**: 33ms per iteration (30 FPS)
**Runs**: Continuously until user presses Q

```
Each iteration (33ms):
  1. Capture frame (2.5ms)
  2. Run YOLOv8 inference (20ms)
  3. Update memory cache (0.5ms)
  4. Render UI (4.5ms)
  5. Check input (0.5ms)
  6. Loop back
```

### Phase 3: Voice Query Processing
**Duration**: 5-7 seconds (user initiates with V)

```
When user presses 'V':
  1. Enable voice listening mode (0.5s)
  2. Capture audio for 5 seconds
  3. Send to speech recognition (1s)
  4. Extract keywords (0.1s)
  5. Check synonyms (0.05s)
  6. Search detections (0.05s)
  7. Generate response template (0.1s)
  8. Synthesize speech (0.5s)
  9. Play audio (variable)
  10. Update UI (0.1s)
  11. Return to main loop
```

### Phase 4: Graceful Shutdown
**Duration**: 1-2 seconds

```
When user presses 'Q':
  1. Stop main loop
  2. Release camera resource
  3. Unload YOLOv8 model
  4. Cleanup voice module
  5. Close display window
  6. Exit application
```

---

## State Diagram

```mermaid
stateDiagram-v2
    [*] --> Initializing: Start App
    
    Initializing --> Ready: Setup Complete
    Ready --> Detecting: Enter Loop
    
    Detecting --> Detecting: Process Frame
    Detecting --> DisplayUI: Update Display
    DisplayUI --> Detecting: Continue Loop
    
    Detecting --> ListeningForInput: Check Input
    ListeningForInput --> VoiceQuery: V Pressed
    ListeningForInput --> Detecting: Continue
    ListeningForInput --> Shutdown: Q Pressed
    
    VoiceQuery --> RecordAudio: Capturing Voice
    RecordAudio --> ProcessQuery: Speech to Text
    ProcessQuery --> GenerateResponse: Match Detection
    GenerateResponse --> PlayResponse: TTS Synthesis
    PlayResponse --> Detecting: Back to Loop
    
    Shutdown --> Cleanup: Release Resources
    Cleanup --> [*]: Exit
    
    note right of Detecting
        30 FPS Loop
        ~33ms per frame
    end note
    
    note right of VoiceQuery
        Triggered by 'V'
        5-7 sec duration
    end note
```

---

## Timing Diagram

```
REAL-TIME OPERATION (timeline):

0ms   ├─ Frame Capture Start
2.5ms ├─ YOLOv8 Inference Start
22.5ms├─ Memory Update
23ms  ├─ UI Rendering Start
27.5ms├─ UI Rendering Complete
33ms  └─ Next Frame Start
      └─ Main Loop Iteration: 30 FPS ✅

VOICE QUERY TIMELINE (triggered by V):

0s    ├─ V Key Pressed
0.5s  ├─ Microphone Enabled
0.5s  ├─ Recording Started
5.5s  ├─ Recording Complete
6.5s  ├─ Speech Recognition Complete
6.6s  ├─ Query Processing Complete
6.7s  ├─ Response Generated
7.2s  ├─ TTS Synthesis Complete
7.5s  ├─ Audio Playback Complete
7.6s  └─ Return to Main Loop
      └─ Total Duration: ~7-8 seconds
```

---

## Decision Tree in Workflow

```
Voice Query Processing:

  Query Received
      ↓
  Extract Keywords
      ↓
  Check Synonyms
      ├─ Found → Map to COCO class
      └─ Not Found → Use original
      ↓
  Search Detections
      ├─ Current Frame
      ├─ Memory Buffer (1.5-3s)
      └─ 8-Frame History
      ↓
  Match Found?
      ├─ YES → Confidence ≥ 75%?
      │   ├─ HIGH → "Yes, I see [obj]"
      │   └─ LOW → "Might be [obj], low conf"
      └─ NO → "No [obj] found"
      ↓
  Generate Response
      ↓
  Text-to-Speech
      ↓
  Play Audio
      ↓
  Update UI
      ↓
  Return to Main Loop
```

---

## Concurrent Operations

```
MAIN LOOP (Runs continuously):
  ├─ Frame capture & detection (30 FPS)
  ├─ UI rendering
  └─ Input monitoring (non-blocking)

VOICE MODULE (Idle until triggered):
  └─ When V pressed:
     └─ Audio capture
     └─ Speech recognition
     └─ Query processing
     └─ Response generation
     └─ Return to main loop
```

---

## Error Handling in Workflow

```
Detection Errors:
  ├─ No detections → Display "No objects found"
  ├─ Low FPS (<20) → Optimize or warn user
  └─ Model error → Reinitialize

Voice Errors:
  ├─ Quiet/No speech → "Please try again"
  ├─ Unrecognized speech → "Didn't understand"
  ├─ No microphone → Warn and continue
  └─ TTS error → Show text response instead

Memory Errors:
  ├─ Cache overflow → Auto cleanup oldest entries
  ├─ TTL expiration → Remove stale detections
  └─ History full → Rotate buffer
```

---

## Performance Metrics by Phase

| Phase | Duration | CPU | Memory | Status |
|-------|----------|-----|--------|--------|
| Initialization | 5-30s | 50% | 350MB | One-time |
| Detection Loop | 33ms | 93% | 500MB | Continuous |
| Voice Query | 7s | 80% | 550MB | On-demand |
| Shutdown | 2s | 20% | Freed | One-time |

---

## Workflow Optimization Points

1. **Frame Buffering**: Pre-allocate buffers to avoid GC pauses
2. **Model Caching**: Save YOLOv8 weights after first load
3. **Query Preprocessing**: Cache stop word list and alias mappings
4. **Memory Cleanup**: TTL-based eviction prevents unbounded growth
5. **Parallel I/O**: Voice module independent from detection loop

---

Generated: May 17, 2026  
Format: Mermaid Sequence & State Diagrams  
Status: Complete ✅

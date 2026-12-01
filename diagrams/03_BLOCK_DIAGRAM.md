# 3. BLOCK DIAGRAM

## System Block Diagram (Mermaid Format)

```mermaid
graph LR
    subgraph Hardware["HARDWARE"]
        WebcamH["📷 Webcam<br/>USB/Built-in"]
        MicH["🎤 Microphone<br/>USB/Built-in"]
        SpeakerH["🔊 Speaker<br/>Headphones"]
        MonitorH["🖥️ Monitor<br/>Display"]
    end

    subgraph InputLayer["INPUT LAYER"]
        direction TB
        FrameBuffer["Frame Buffer<br/>OpenCV"]
        AudioBuffer["Audio Buffer<br/>PyAudio"]
    end

    subgraph ProcessingLayer["PROCESSING LAYER"]
        direction TB
        
        subgraph VisionModule["Vision Module"]
            YOLO["YOLOv8 Model<br/>Object Detection"]
            BBox["BBox Manager<br/>Rendering"]
        end
        
        subgraph VoiceModule["Voice Module"]
            ASR["SpeechRecognition<br/>Audio→Text"]
            TTS["pyttsx3<br/>Text→Audio"]
        end
        
        subgraph QueryModule["Query Module"]
            Extractor["Keyword Extractor<br/>Stop Words"]
            Matcher["Object Matcher<br/>Synonym Map"]
            Scorer["Confidence Scorer<br/>Match Quality"]
        end
        
        subgraph MemoryModule["Memory Module"]
            TTLCache["TTL Cache<br/>1.5-3 seconds"]
            History["History Buffer<br/>8 frames"]
        end
        
        subgraph ResponseModule["Response Module"]
            TemplateGen["Template Generator<br/>Natural Language"]
            Logger["Query Logger<br/>History"]
        end
    end

    subgraph ConfigLayer["CONFIGURATION LAYER"]
        direction TB
        Aliases["Object Aliases<br/>60+ Mappings"]
        ColorScheme["Color Scheme<br/>UI Design"]
        Thresholds["Detection Thresholds<br/>Confidence"]
    end

    subgraph OutputLayer["OUTPUT LAYER"]
        direction TB
        UIRender["UI Renderer<br/>OpenCV Display"]
        AudioOut["Audio Output<br/>Speaker Control"]
    end

    subgraph Display["DISPLAY & AUDIO"]
        LiveFeed["🖥️ Live Webcam Feed<br/>1280x720 resolution"]
        StatusBar["📊 Status Bar<br/>FPS counter"]
        ObjList["📋 Object List<br/>Current detections"]
        Response["💬 Response Display<br/>Query and answer"]
        VoiceOut["🔊 Voice Output<br/>Spoken response"]
    end

    %% Hardware to Input
    WebcamH --> FrameBuffer
    MicH --> AudioBuffer

    %% Input to Processing
    FrameBuffer --> YOLO
    AudioBuffer --> ASR

    %% Vision Processing
    YOLO --> TTLCache
    YOLO --> BBox
    TTLCache --> Matcher
    
    %% Voice Processing
    ASR --> Extractor
    Extractor --> Matcher
    
    %% Query Processing
    Matcher --> Scorer
    Scorer --> TemplateGen
    
    %% Memory Management
    TTLCache --> History
    History --> Matcher
    
    %% Response Processing
    TemplateGen --> Logger
    TemplateGen --> TTS
    Logger --> Response
    
    %% Configuration Integration
    Aliases --> Matcher
    Thresholds --> Scorer
    ColorScheme --> BBox
    
    %% Output Rendering
    BBox --> UIRender
    UIRender --> LiveFeed
    UIRender --> StatusBar
    BBox --> ObjList
    Response --> Response
    
    TTS --> AudioOut
    AudioOut --> VoiceOut

    %% Display Output
    LiveFeed --> MonitorH
    StatusBar --> MonitorH
    ObjList --> MonitorH
    Response --> MonitorH
    VoiceOut --> SpeakerH

    style Hardware fill:#1a1a2e,stroke:#00bcd4,color:#fff
    style InputLayer fill:#0f3460,stroke:#00ff00,color:#fff
    style ProcessingLayer fill:#16213e,stroke:#ffa500,color:#fff
    style ConfigLayer fill:#1a1a2e,stroke:#00ff00,color:#fff
    style OutputLayer fill:#0f3460,stroke:#00ff00,color:#fff
    style Display fill:#16213e,stroke:#00bcd4,color:#fff
```

---

## Block Description

### **HARDWARE BLOCKS**

| Block | Function | Specification |
|-------|----------|---------------|
| **Webcam** | Video Input | 30 FPS, 1280x720 resolution |
| **Microphone** | Audio Input | 16kHz sample rate, 16-bit |
| **Speaker** | Audio Output | 44.1kHz playback |
| **Monitor** | Display Output | Full HD capable |

### **INPUT LAYER BLOCKS**

| Block | Purpose | Capacity |
|-------|---------|----------|
| **Frame Buffer** | Store video frames | 1-3 frame buffer |
| **Audio Buffer** | Store audio samples | 16KB buffer |

### **PROCESSING LAYER BLOCKS**

#### Vision Module
- **YOLOv8**: Detects objects in 20-25ms
- **BBox Manager**: Renders bounding boxes

#### Voice Module
- **SpeechRecognition**: Google API (online) or Sphinx (offline)
- **pyttsx3**: 100% offline text-to-speech

#### Query Module
- **Keyword Extractor**: Removes stop words
- **Object Matcher**: Maps to COCO classes with 60+ synonyms
- **Confidence Scorer**: Evaluates match quality (0-100%)

#### Memory Module
- **TTL Cache**: 1.5-3 second retention window
- **History Buffer**: 8-frame rolling history

#### Response Module
- **Template Generator**: Creates natural language responses
- **Query Logger**: Maintains query history

### **CONFIGURATION LAYER BLOCKS**

| Block | Contents | Count |
|-------|----------|-------|
| **Object Aliases** | Synonym mappings | 60+ aliases |
| **Color Scheme** | UI colors | 8 colors |
| **Thresholds** | Detection parameters | 5+ thresholds |

### **OUTPUT LAYER BLOCKS**

- **UI Renderer**: Combines all visual elements
- **Audio Output**: Controls speaker volume and playback

### **DISPLAY BLOCKS**

- **Live Webcam Feed**: Real-time video with boxes
- **Status Bar**: FPS counter (green if >25 FPS)
- **Object List**: Detected objects (current frame)
- **Response Display**: Query and answer text
- **Voice Output**: Spoken response

---

## Data Flow Through Blocks

```
DETECTION PIPELINE:
  Webcam
    ↓
  Frame Buffer
    ↓
  YOLOv8 (Inference)
    ↓
  TTL Cache (Memory)
    ↓
  BBox Manager
    ↓
  UI Renderer
    ↓
  Monitor Display

QUERY PIPELINE:
  Microphone
    ↓
  Audio Buffer
    ↓
  SpeechRecognition (ASR)
    ↓
  Keyword Extractor
    ↓
  Object Matcher (with Aliases)
    ↓
  Confidence Scorer
    ↓
  Template Generator
    ↓
  pyttsx3 (TTS)
    ↓
  Speaker Output
```

---

## Block Interconnections

```
Central Processing Hub:
  Configuration Layer
         ↓
  Processing Layer ←→ Memory Module
         ↓
  Output Layer ←→ Input Layer
         ↓
  Display & Audio Output
```

---

## Performance by Block

| Block | Latency | CPU | Memory |
|-------|---------|-----|--------|
| Frame Capture | 2.5ms | 8% | 10MB |
| YOLOv8 | 20ms | 62% | 300MB |
| Query Extract | 0.5ms | 1% | 1MB |
| UI Render | 4.5ms | 14% | 50MB |
| TTS Synthesis | 500ms | 10% | 20MB |

---

## Scalability

### Current Configuration
- Single YOLOv8 model (nano)
- Single webcam input
- Single microphone input
- Single speaker output

### Expandable To
- Multiple object detection models
- Multiple camera feeds
- Multiple microphone arrays
- Multiple language support

---

Generated: May 17, 2026  
Format: Mermaid Block Diagram  
Status: Complete ✅

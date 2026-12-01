# User Guide - Enhanced Object Detection System

## Quick Start

Run the application as usual:
```bash
python main.py
```

The system now automatically includes all intelligence improvements!

## 🎤 How to Use Voice Queries

### Example 1: Synonym Support
**You say**: "Is that a mobile?"
- Old system: Wouldn't find "cell phone" (mobile not in COCO labels)
- **New system**: Matches "mobile" → "cell phone" ✓

### Example 2: Partial Matching
**You say**: "Can you see a laptop charger?"
- Old system: Couldn't extract "laptop" from the full phrase
- **New system**: Extracts "laptop" (ignores "charger") ✓

### Example 3: Better Detection with Memory
**Scenario**: Camera briefly loses focus on an object
- Old system: Object immediately disappears from list
- **New system**: Object stays visible for 3 seconds ✓

### Example 4: Natural Responses
**Old system responses**:
- "Yes, bottle detected"
- "Bottle not found"

**New system responses** (more conversational):
- "Yes, I can see a bottle."
- "No bottle detected currently."

## 📋 Supported Synonyms

The system understands these equivalent terms:

| Canonical | Aliases |
|-----------|---------|
| cell phone | mobile, phone, smartphone, cellphone, cellular, mobile phone |
| laptop | computer, pc, machine, notebook computer |
| bottle | water bottle, flask, drink bottle, drinking bottle |
| tv | television, monitor, screen, display |
| couch | sofa, sofa bed, settee, lounger |
| book | notebook, journal, publication, reading material |
| glasses | spectacles, eyeglasses, shades, sunglasses |
| chair | seat, stool |
| person | human, man, woman, boy, girl, people, individual, someone |
| dining table | table, desk, furniture, surface |
| backpack | bag, school bag, rucksack, pack, knapsack |
| cup | mug, glass, drinking glass, beverage |
| keyboard | computer keyboard, typing pad |
| mouse | computer mouse, pointing device |
| potted plant | plant, flower, pot plant, houseplant, vegetation |
| bicycle | bike |
| car | automobile, vehicle |
| dog | doggo, puppy, canine, pet |
| cat | kitten, kitty, feline, pet |

## 🔧 Customization

### Adjust Detection Memory Duration
Edit `main.py` (where ObjectDetector is initialized):

```python
# Change from default 3 seconds to 5 seconds
detector = ObjectDetector(memory_ttl=5.0)
```

### Add More Synonyms
Edit `utils.py`, in the `OBJECT_ALIASES` dictionary:

```python
OBJECT_ALIASES = {
    # ... existing aliases ...
    "monitor": {"screen", "display", "my custom alias"},
}
```

### Customize Response Messages
Edit `utils.py`, in the `generate_response()` function:

```python
def generate_response(found: bool, object_name: str) -> str:
    if found:
        # Add your custom responses here
        responses = [
            f"Detected: {object_name}",
            f"Found: {object_name}",
        ]
    # ... rest of function
```

## 🧠 How the System Works

### 1. Query Understanding
```
User voice input: "Can you see a water bottle?"
    ↓
Text normalization & tokenization
    ↓
Longest candidate matching (checks longest possible terms first)
    ↓
Extracted object: "water bottle"
    ↓
Map to canonical name: "bottle"
    ↓
Check if detected: YES ✓
```

### 2. Detection Memory
```
Frame 1: Detects [bottle, laptop]
    ↓
Memory: {bottle: timestamp, laptop: timestamp}
    
Frame 2: Camera flickers, detects []
    ↓
Memory still contains bottle, laptop (not expired)
    ↓
get_all_detected_objects() returns [bottle, laptop]
    
Frame 3 (3.5 seconds later): Objects removed
    ↓
Memory entries expired (>3 second TTL)
    ↓
get_all_detected_objects() returns []
```

### 3. Response Generation
```
Requested: "bottle"
Found: YES
    ↓
Article selection: "a" (doesn't start with vowel)
    ↓
Template selection: Based on object name hash
    ↓
Response: "Yes, I can see a bottle."
    ↓
Spoken to user
```

## 📊 Real-time Display

The system shows on-screen:
- **Top left**: Application title and controls
- **Top right**: Current FPS
- **Bottom**: Detected objects, system status, current query
- **Video overlay**: Bounding boxes with confidence scores

Example display:
```
Vision Language Object Assistant
V: voice query   Q: quit                        FPS: 28.3

[Video feed with detection boxes and labels]

Detected: laptop, bottle, person
Status: Ready - press V to ask about an object
Query: can you see a water bottle
```

## ⚡ Performance Tips

1. **Faster Detection**: Lower `confidence_threshold` (more detections, less accurate)
2. **Smoother Results**: Increase `memory_ttl` (objects persist longer)
3. **Reduce Flicker**: Increase `stable_min_count` (require more confirmation frames)

## ❓ Troubleshooting

### Response is wrong
- Check synonyms list - may need to add your term
- Try asking differently (shorter, simpler query)

### Objects disappearing too quickly
- Increase `memory_ttl` in detector initialization
- Check YOLO confidence threshold (too high = missing objects)

### Voice recognition not working
- Press 'V' and speak clearly
- Ensure microphone is unmuted
- Check system volume isn't too high

### Performance issues (low FPS)
- Close other applications
- Check webcam resolution (system reduces if needed)
- Reduce display resolution

## 🎯 Best Practices

1. **Speak clearly** - Voice recognition works best with clear audio
2. **Ask simple questions** - "Is there a bottle?" works better than "Can you tell me if there's a water bottle and what else you see?"
3. **Use supported objects** - Stick to COCO dataset classes or their synonyms
4. **Good lighting** - YOLO detection works better with adequate lighting
5. **Keep distance** - Objects should be clearly visible, not too small

## 📚 COCO Object Classes

The system detects these base classes (plus synonyms):
person, bicycle, car, motorcycle, airplane, bus, train, truck, boat, traffic light, fire hydrant, stop sign, parking meter, bench, cat, dog, horse, sheep, cow, elephant, bear, zebra, giraffe, backpack, umbrella, handbag, tie, suitcase, frisbee, skis, snowboard, sports ball, kite, baseball bat, baseball glove, skateboard, surfboard, tennis racket, bottle, wine glass, cup, fork, knife, spoon, bowl, banana, apple, sandwich, orange, broccoli, carrot, hot dog, pizza, donut, cake, chair, couch, potted plant, bed, dining table, toilet, tv, laptop, mouse, remote, keyboard, microwave, oven, toaster, sink, refrigerator, book, clock, vase, scissors, teddy bear, hair drier, toothbrush

---

**Tip**: The system is designed to work intuitively - just speak naturally and it will understand!

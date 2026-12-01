"""
Configuration module for AI Object Assistant.
Centralized settings for detection, UI, voice, and performance tuning.
"""

from __future__ import annotations

# ============================================================================
# YOLO MODEL CONFIGURATION
# ============================================================================

# Choose model: "yolov8n.pt" (standard), "yolov8s-worldv2.pt" (open-vocabulary)
YOLO_MODEL = "yolov8s-worldv2.pt"  # Open-vocabulary YOLO-World model
YOLO_CONFIDENCE_THRESHOLD = 0.30  # Reduce weak YOLO-World false positives in live demos
YOLO_IMG_SIZE = 640
YOLO_VERBOSE = False

# YOLO-World settings
ENABLE_YOLO_WORLD = True  # Enable YOLO-World prompted detection
ENABLE_SYNONYM_MAPPING = True  # Use intelligent object name mapping (lightweight alternative to YOLO-World)
YOLO_WORLD_DEFAULT_PROMPTS = [
    # People & Animals
    "person", "people", "human",
    # Electronics & Devices
    "phone", "cell phone", "mobile", "laptop", "computer", "monitor", "screen",
    "keyboard", "mouse", "tv", "remote", "camera", "headphones", "speaker",
    # Household Items
    "cup", "bottle", "glass", "plate", "bowl", "fork", "knife", "spoon",
    "chair", "table", "desk", "bed", "couch", "sofa", "pillow", "blanket",
    "lamp", "light", "fan", "table fan", "standing fan", "ceiling fan",
    "clock", "watch", "book", "pen", "notebook",
    # Bags & Accessories
    "backpack", "bag", "purse", "wallet", "keys", "shoes", "hat", "glasses",
    # Other Common Objects
    "door", "window", "wall", "floor", "ceiling", "pot", "pan",
    "sign", "flower", "plant"
]  # Prompt bank for open-vocabulary detection; add project/demo objects here.
YOLO_WORLD_PROMPT_TIMEOUT = 10.0  # Seconds to keep custom prompt active
YOLO_WORLD_FALLBACK_TO_YOLOV8 = True  # Fallback to standard YOLOv8 if YOLO-World fails

# ============================================================================
# DETECTION SMOOTHING & MEMORY
# ============================================================================

DETECTION_HISTORY_SIZE = 8  # Frames to keep in history buffer
STABLE_OBJECT_MIN_COUNT = 2  # Min frames for object to be "stable"
DETECTION_MEMORY_TTL = 3.0  # Seconds to keep objects in memory

# ============================================================================
# WEBCAM CONFIGURATION
# ============================================================================

WEBCAM_INDEX = 0  # Default webcam device
WEBCAM_WIDTH = 1280  # Frame width
WEBCAM_HEIGHT = 720  # Frame height
WEBCAM_FPS = 30  # Target FPS

# ============================================================================
# VOICE CONFIGURATION
# ============================================================================

VOICE_TIMEOUT = 3  # Seconds to listen for speech (shorter = faster response)
VOICE_PHRASE_TIME_LIMIT = 3  # Max recording time (faster)
VOICE_RATE = 175  # Speech rate (words per minute)
VOICE_VOLUME = 1.0  # Volume (0-1)
ALLOW_ONLINE_STT = True  # Fallback to Google STT if offline not available

# ============================================================================
# QUERY MATCHING CONFIGURATION
# ============================================================================

# Stop words to ignore in queries
STOP_WORDS = {
    "a", "an", "any", "are", "can", "could", "do", "does",
    "have", "i", "in", "is", "me", "please", "present", "see",
    "show", "shown", "the", "there", "this", "visible", "you",
}

# Synonym mappings: canonical_name -> {aliases}
OBJECT_ALIASES = {
    "cell phone": {"cellphone", "mobile", "mobile phone", "phone", "smartphone"},
    "tv": {"television", "monitor", "screen", "display"},
    "laptop": {"computer", "notebook", "pc"},
    "bottle": {"water bottle", "flask"},
    "chair": {"seat"},
    "person": {"human", "man", "woman", "boy", "girl", "people"},
    "dining table": {"table", "desk"},
    "couch": {"sofa"},
    "potted plant": {"plant"},
    "backpack": {"bag", "school bag"},
    "cup": {"mug"},
    "fan": {"table fan", "standing fan", "ceiling fan", "electric fan"},
}

# ============================================================================
# UI COLORS (BGR format for OpenCV)
# ============================================================================

COLOR_TEXT_PRIMARY = (255, 255, 255)  # White
COLOR_TEXT_SECONDARY = (180, 220, 255)  # Light blue
COLOR_TEXT_STATUS = (110, 230, 255)  # Cyan
COLOR_TEXT_RESPONSE = (210, 210, 210)  # Light gray

COLOR_BACKGROUND_DARK = (24, 28, 35)  # Dark background
COLOR_BOX_BORDER = (58, 134, 255)  # Orange-blue
COLOR_FPS_GOOD = (60, 220, 130)  # Green
COLOR_FPS_WARNING = (0, 180, 216)  # Cyan
COLOR_FPS_BAD = (0, 0, 255)  # Red

# ============================================================================
# UI LAYOUT CONFIGURATION
# ============================================================================

WINDOW_NAME = "AI Object Assistant - Edge Demo"
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

# Top panel height
UI_TOP_PANEL_HEIGHT = 82

# Bottom panel height
UI_BOTTOM_PANEL_HEIGHT = 112

# Text sizes and positions
TEXT_FONT = "Courier New"  # Font name (OpenCV uses system fonts on Windows)
TEXT_FONT_FAMILY = 1  # cv2.FONT_HERSHEY_SIMPLEX

# Text scales
TEXT_SCALE_TITLE = 0.8
TEXT_SCALE_SUBTITLE = 0.58
TEXT_SCALE_INFO = 0.62
TEXT_SCALE_LABEL = 0.55

# Text thickness
TEXT_THICKNESS_TITLE = 2
TEXT_THICKNESS_SUBTITLE = 1
TEXT_THICKNESS_INFO = 2
TEXT_THICKNESS_LABEL = 2

# Panel transparency
UI_OVERLAY_ALPHA = 0.82

# ============================================================================
# PERFORMANCE OPTIMIZATION
# ============================================================================

# Frame skip settings
FRAME_SKIP_COUNT = 1  # Skip every N frames (1 = no skip, 2 = every other)

# Detection box line thickness
BOX_LINE_THICKNESS = 2
BOX_CORNER_RADIUS = 4

# Label background padding
LABEL_PADDING_X = 6
LABEL_PADDING_Y = 4

# ============================================================================
# DETECTION DISPLAY SETTINGS
# ============================================================================

MAX_OBJECTS_TO_DISPLAY = 8  # Max objects shown in summary
CONFIDENCE_DECIMAL_PLACES = 2  # Decimal places for confidence

# ============================================================================
# KEYBOARD SHORTCUTS
# ============================================================================

KEY_VOICE_QUERY = ord("v")  # V key for voice query
KEY_QUIT = ord("q")  # Q key for quit

# ============================================================================
# RESPONSE STATUS TIMING
# ============================================================================

STATUS_DISPLAY_DURATION = 5  # Seconds to show response on screen
LISTENING_STATUS_DURATION = 4  # Seconds to show "Listening..." status

# ============================================================================
# ERROR HANDLING & TIMEOUTS
# ============================================================================

WEBCAM_OPEN_TIMEOUT = 5  # Seconds to wait for webcam to open
YOLO_LOAD_TIMEOUT = 30  # Seconds to wait for YOLO model to load
MICROPHONE_ERROR_RETRY = 3  # Attempts to recover from microphone errors

# ============================================================================
# LOGGING & DEBUG
# ============================================================================

DEBUG_MODE = False  # Set to True for verbose debug output
LOG_PERFORMANCE_METRICS = True  # Log FPS and detection time
PRINT_QUERY_DETAILS = False  # Print query matching details

# ============================================================================
# FEATURE FLAGS
# ============================================================================

ENABLE_DETECTION_MEMORY = True  # Use memory buffer for detections
ENABLE_VOICE_FEEDBACK = True  # Speak responses
ENABLE_TEXT_FEEDBACK = True  # Display responses on screen
ENABLE_FPS_COUNTER = True  # Show FPS on screen
ENABLE_CONFIDENCE_DISPLAY = True  # Show confidence scores on boxes
ENABLE_OBJECT_LIST = True  # Show detected object list on screen

# ============================================================================
# COCO DATASET CLASSES (from YOLOv8n)
# ============================================================================

COCO_CLASSES = [
    "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train",
    "truck", "boat", "traffic light", "fire hydrant", "stop sign",
    "parking meter", "bench", "cat", "dog", "horse", "sheep", "cow",
    "elephant", "bear", "zebra", "giraffe", "backpack", "umbrella",
    "handbag", "tie", "suitcase", "frisbee", "skis", "snowboard",
    "sports ball", "kite", "baseball bat", "baseball glove", "skateboard",
    "surfboard", "tennis racket", "bottle", "wine glass", "cup", "fork",
    "knife", "spoon", "bowl", "banana", "apple", "sandwich", "orange",
    "broccoli", "carrot", "hot dog", "pizza", "donut", "cake", "chair",
    "couch", "potted plant", "bed", "dining table", "toilet", "tv",
    "laptop", "mouse", "remote", "keyboard", "microwave", "oven",
    "toaster", "sink", "refrigerator", "book", "clock", "vase", "scissors",
    "teddy bear", "hair drier", "toothbrush",
]

# ============================================================================
# HELP TEXT
# ============================================================================

HELP_TEXT = """
CONTROLS:
  V - Activate voice query
  Q - Quit application

TIPS:
  • Ask simple questions like "Is there a bottle?"
  • Speak clearly and at normal volume
  • The system will respond with voice and text
  • Detection updates in real-time from webcam
"""

# ============================================================================
# VERSION & METADATA
# ============================================================================

PROJECT_VERSION = "1.0.0"
PROJECT_AUTHOR = "AI Object Assistant Team"
PROJECT_DESCRIPTION = "Lightweight edge AI object detection with voice interaction"

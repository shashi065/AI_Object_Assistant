"""Download and verify the supported YOLO-World model for this project."""

from __future__ import annotations

from pathlib import Path

from console_encoding import configure_utf8_output
from ultralytics import YOLOWorld


configure_utf8_output()

MODEL_NAME = "yolov8s-worldv2.pt"
TEST_CLASSES = ["person", "bottle", "laptop", "phone", "key", "pen", "shoe"]


def main() -> int:
    print("[INFO] Preparing YOLO-World open-vocabulary model...")
    print(f"[INFO] Model: {MODEL_NAME}")
    print("[INFO] Ultralytics will download official weights if they are missing.")
    print("[INFO] First setup may also install/load the CLIP dependency used by YOLO-World.")

    model = YOLOWorld(MODEL_NAME)
    model.set_classes(TEST_CLASSES)

    model_path = Path(MODEL_NAME)
    if model_path.exists():
        size_mb = model_path.stat().st_size / (1024 * 1024)
        print(f"[SUCCESS] {MODEL_NAME} is ready ({size_mb:.1f} MB).")
    else:
        print("[SUCCESS] Model loaded through Ultralytics cache.")

    print("[SUCCESS] Prompt test classes applied:")
    print("  " + ", ".join(TEST_CLASSES))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

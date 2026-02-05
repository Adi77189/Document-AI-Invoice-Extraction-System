# src/vision/detect_stamp_signature.py

from ultralytics import YOLO

import os
from ultralytics import YOLO

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

MODEL_PATH = os.path.join(
    PROJECT_ROOT,
    "models",
    "yolo_stamp_signature",
    "best.pt"
)

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"YOLO model not found at {MODEL_PATH}")

model = YOLO(MODEL_PATH)

def detect_stamp_and_signature(image_path):
    result = {
        "stamp": {"present": False, "bbox": []},
        "signature": {"present": False, "bbox": []}
    }

    preds = model(image_path)[0]

    for box in preds.boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])

        if conf < 0.5:
            continue

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        #  IMPORTANT FIX STARTS HERE
        if cls == 0 and not result["signature"]["present"]:
            result["signature"] = {
                "present": True,
                "bbox": [x1, y1, x2, y2]
            }

        elif cls == 1 and not result["stamp"]["present"]:
            result["stamp"] = {
                "present": True,
                "bbox": [x1, y1, x2, y2]
            }
        #  IMPORTANT FIX ENDS HERE

    return result

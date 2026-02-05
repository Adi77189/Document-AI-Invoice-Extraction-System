import os
import sys
import json
import time


# -------- FORCE PROJECT ROOT IN PATH --------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from src.ocr.ocr_engine import run_ocr
from src.extractors.dealer_name import extract_dealer_name
from src.extractors.model_name import extract_model_name
from src.extractors.horse_power import extract_horse_power
from src.extractors.asset_cost import extract_asset_cost
from src.utils.confidence import calculate_confidence
from src.utils.pdf_utils import pdf_to_images

# -------- YOLO SAFE IMPORT --------
try:
    from src.vision.detect_stamp_signature import detect_stamp_and_signature
    YOLO_AVAILABLE = True
except Exception:
    YOLO_AVAILABLE = False

OUTPUT_JSON = os.path.join(PROJECT_ROOT, "sample_output", "result.json")
MASTERS_DIR = os.path.join(PROJECT_ROOT, "src", "masters")


def load_master_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def process_images(image_files):
    dealer_master = load_master_txt(
        os.path.join(MASTERS_DIR, "dealer_master.txt")
    )
    model_master = load_master_txt(
        os.path.join(MASTERS_DIR, "model_master.txt")
    )

    results = []

    for img_path in image_files:
        start = time.time()

        text, _ = run_ocr(img_path)

        dealer = extract_dealer_name(text, dealer_master)
        model = extract_model_name(text, model_master)

        hp, hp_from_model = extract_horse_power(
            text, model_name=model, return_source=True
        )

        cost = extract_asset_cost(text)

        if YOLO_AVAILABLE:
            vision = detect_stamp_and_signature(img_path)
        else:
            vision = {
                "stamp": {"present": False, "bbox": []},
                "signature": {"present": False, "bbox": []}
            }

        fields = {
            "dealer_name": dealer,
            "model_name": model,
            "horse_power": hp,
            "asset_cost": cost,
            "signature": vision["signature"],
            "stamp": vision["stamp"],
        }

        confidence = calculate_confidence(fields, hp_from_model=hp_from_model)

        results.append({
            "doc_id": os.path.basename(img_path),
            "fields": fields,
            "confidence": confidence,
            "processing_time_sec": round(time.time() - start, 2),
            "cost_estimate_usd": 0.002
        })

    return results


def run_single(input_path):
    if input_path.lower().endswith(".pdf"):
        temp_dir = os.path.join(PROJECT_ROOT, "temp_pdf_pages")
        image_files = pdf_to_images(input_path, temp_dir)
    else:
        image_files = [input_path]

    return process_images(image_files)


def run_batch(folder_path):
    image_files = [
        os.path.join(folder_path, f)
        for f in os.listdir(folder_path)
        if f.lower().endswith((".png", ".jpg", ".jpeg"))
    ]

    if not image_files:
        raise ValueError("No images found in batch folder")

    return process_images(image_files)


if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUTPUT_JSON), exist_ok=True)

    # -------- BATCH MODE --------
    if "--batch" in sys.argv:
        idx = sys.argv.index("--batch")
        if len(sys.argv) <= idx + 1:
            raise ValueError("Batch folder path missing")

        folder = sys.argv[idx + 1]
        results = run_batch(folder)

    # -------- SINGLE FILE MODE --------
    else:
        if len(sys.argv) < 2:
            raise ValueError(
                "Usage:\n"
                "  python src/executable.py file.png\n"
                "  python src/executable.py --batch data/train"
            )
        results = run_single(sys.argv[1])

    # -------- WRITE OUTPUT --------
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"Extraction completed at {OUTPUT_JSON}")


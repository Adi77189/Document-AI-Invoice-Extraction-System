#  src/ocr/ocr_engine.py
import cv2
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

import re

LANGS = "eng+hin+mar+guj"


def preprocess(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.bilateralFilter(gray, 9, 75, 75)
    gray = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        2
    )
    return gray


def run_ocr(image_path):
    # ---------- READ IMAGE ----------
    img = cv2.imread(image_path)

    #  CRASH GUARD (VERY IMPORTANT)
    if img is None:
        raise ValueError(f"OCR ERROR: OpenCV could not read image -> {image_path}")

    # ---------- PREPROCESS ----------
    img = preprocess(img)

    # ---------- OCR ----------
    config = "--oem 3 --psm 4"   # table-friendly
    text = pytesseract.image_to_string(
        img,
        lang=LANGS,
        config=config
    )

    # ---------- CLEAN ----------
    text = re.sub(r"[^\w₹.,/-]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.lower(), []

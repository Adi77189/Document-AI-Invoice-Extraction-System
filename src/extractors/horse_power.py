# # src/extractors/horse_power.py

import re
from masters.model_hp_map import MODEL_HP_MAP

DIGIT_MAP = str.maketrans("०१२३४५६७८९", "0123456789")


def extract_horse_power(text, model_name=None, return_source=False):
    """
    Returns:
    - hp value
    - hp_from_model (True/False) if return_source=True
    """

    # ---------- 1. MODEL BASED HP ----------
    if model_name:
        model_key = model_name.lower().strip()
        for k, hp in MODEL_HP_MAP.items():
            if k in model_key:
                if return_source:
                    return hp, True
                return hp

    # ---------- 2. OCR BASED HP ----------
    if not text:
        if return_source:
            return None, False
        return None

    text = text.translate(DIGIT_MAP).upper()
    text = text.replace("H P", "HP").replace("H  P", "HP")

    candidates = []

    patterns = [
        r"(\d{2})\s*HP",
        r"HP\s*[:\-]?\s*(\d{2})",
        r"(\d{2})\s*-\s*(\d{2})\s*HP",
    ]

    for p in patterns:
        matches = re.findall(p, text)
        for m in matches:
            if isinstance(m, tuple):
                for x in m:
                    if x.isdigit():
                        candidates.append(int(x))
            elif m.isdigit():
                candidates.append(int(m))

    candidates = [hp for hp in candidates if 20 <= hp <= 80]

    if candidates:
        hp = max(set(candidates), key=candidates.count)
        if return_source:
            return hp, False
        return hp

    if return_source:
        return None, False
    return None

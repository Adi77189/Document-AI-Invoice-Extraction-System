# # src/extractors/model_name.py

import re
from rapidfuzz import fuzz

BRAND_ALIASES = {
    "mf": "massey ferguson",
    "tfe": "tafe",
    "jd": "john deere",
    "pt": "powertrac",
}

def normalize_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9 ]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def normalize_brand(text):
    for short, full in BRAND_ALIASES.items():
        text = re.sub(rf"\b{short}\b", full, text)
    return text

def extract_model_name(text, model_master):
    if not text:
        return None

    text = normalize_text(text)
    text = normalize_brand(text)

    words = text.split()

    best_match = None
    best_score = 0

    for model in model_master:
        model_norm = normalize_text(model)
        model_words = model_norm.split()

        # sliding window 2 to 6 words (important change)
        for size in range(2, 7):
            for i in range(len(words) - size + 1):
                chunk = " ".join(words[i:i+size])

                score = fuzz.partial_ratio(chunk, model_norm)

                if score > best_score:
                    best_score = score
                    best_match = model_norm

    # Threshold tuned via EDA
    if best_score >= 82:
        return best_match

    return None

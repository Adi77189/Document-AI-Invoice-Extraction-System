import re
from rapidfuzz import fuzz

def clean(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", " ", text.lower())

def extract_dealer_name(text: str, dealer_master: list):
    if not text:
        return None

    text_clean = clean(text)

    best_score = 0
    best_match = None

    for dealer in dealer_master:
        dealer_clean = clean(dealer)
        score = fuzz.partial_ratio(dealer_clean, text_clean)

        if score > best_score:
            best_score = score
            best_match = dealer

    if best_score >= 90:
        return best_match

    return None

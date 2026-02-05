
# src/extractors/asset_cost.py

import re

def extract_asset_cost(text):
    if not text:
        return None

    # normalize
    text = text.replace(",", "")
    text = text.replace("₹", " ")
    text = text.replace("rs.", " ")
    text = text.replace("rs", " ")

    # capture large numbers (OCR may add extra zeros)
    nums = re.findall(r"\b\d{5,8}\b", text)

    candidates = []

    for n in nums:
        try:
            val = int(n)

            # OCR sometimes adds 00 at end
            if val > 2000000 and val % 100 == 0:
                val = val // 100

            # realistic tractor price range
            if 150000 <= val <= 2500000:
                candidates.append(val)
        except:
            pass

    if not candidates:
        return None

    # heuristic: asset cost is usually the highest valid amount
    return max(candidates)

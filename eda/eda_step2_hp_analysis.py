"""
EDA Step-2 : Shows that the largest failure bucket corresponds to documents where the model is missing, causing HP inference to fail. A secondary bucket contains cases where the model is present but HP text is missed due to OCR fragmentation.

"""
import json
from collections import Counter

with open("sample_output/result.json", "r", encoding="utf-8") as f:
    data = json.load(f)

buckets = Counter()

for r in data:
    flds = r["fields"]
    model = flds["model_name"]
    hp = flds["horse_power"]

    if model is not None and hp is None:
        buckets["A_model_present_hp_missing"] += 1
    elif model is None and hp is None:
        buckets["B_model_missing_hp_missing"] += 1
    elif model is None and hp is not None:
        buckets["C_model_missing_hp_present"] += 1
    elif model is not None and hp is not None:
        buckets["D_model_present_hp_present"] += 1

print("EDA STEP-2 | HP Analysis Buckets")
for k, v in buckets.items():
    print(f"{k}: {v}")

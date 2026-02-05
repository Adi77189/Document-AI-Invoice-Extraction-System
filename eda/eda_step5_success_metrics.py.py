import json
from collections import Counter

# Load result JSON
with open("sample_output/result.json", "r", encoding="utf-8") as f:
    data = json.load(f)

total_docs = len(data)

field_coverage = Counter()
confidence_buckets = Counter()

for r in data:
    flds = r["fields"]
    conf = r.get("confidence", 0)

    # -------- Field Coverage --------
    if flds.get("dealer_name"):
        field_coverage["dealer_name"] += 1

    if flds.get("model_name"):
        field_coverage["model_name"] += 1

    if flds.get("horse_power"):
        field_coverage["horse_power"] += 1

    if flds.get("asset_cost"):
        field_coverage["asset_cost"] += 1

    if flds.get("stamp", {}).get("present"):
        field_coverage["stamp"] += 1

    if flds.get("signature", {}).get("present"):
        field_coverage["signature"] += 1

    # -------- Confidence Buckets --------
    if conf >= 0.75:
        confidence_buckets["high_confidence"] += 1
    elif conf >= 0.45:
        confidence_buckets["medium_confidence"] += 1
    else:
        confidence_buckets["low_confidence"] += 1

# -------- Print Results --------
print("\nEDA STEP 5 – SUCCESS METRICS\n")

print("Total Documents:", total_docs)
print("\nField Coverage (%):")

for field, count in field_coverage.items():
    percent = round((count / total_docs) * 100, 2)
    print(f"{field}: {percent}%")

print("\nConfidence Distribution:")
for bucket, count in confidence_buckets.items():
    percent = round((count / total_docs) * 100, 2)
    print(f"{bucket}: {percent}%")

print("\nSystem Readiness Summary:")
print("High confidence documents → Auto processing")
print("Medium confidence documents → Human review")
print("Low confidence documents → Reprocessing required")

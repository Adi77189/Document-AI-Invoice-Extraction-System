def calculate_confidence(fields, hp_from_model=False):
    """
    EDA STEP-4: Weighted confidence recalibration
    """

    score = 0.0

    # --------- Weights (EDA driven) ----------
    WEIGHTS = {
        "dealer_name": 0.20,
        "model_name": 0.20,
        "horse_power": 0.15,
        "asset_cost": 0.30,
        "stamp": 0.10,
        "signature": 0.05,
    }

    # --------- Dealer ----------
    if fields.get("dealer_name"):
        score += WEIGHTS["dealer_name"]

    # --------- Model ----------
    if fields.get("model_name"):
        score += WEIGHTS["model_name"]

    # --------- Horse Power ----------
    if fields.get("horse_power"):
        score += WEIGHTS["horse_power"]

    # --------- Asset Cost ----------
    if fields.get("asset_cost"):
        score += WEIGHTS["asset_cost"]

    # --------- Stamp ----------
    if fields.get("stamp", {}).get("present"):
        score += WEIGHTS["stamp"]

    # --------- Signature ----------
    if fields.get("signature", {}).get("present"):
        score += WEIGHTS["signature"]

    # --------- Model–HP Consistency Bonus ----------
    if hp_from_model and fields.get("model_name") and fields.get("horse_power"):
        score += 0.05

    # --------- Cap at 1.0 ----------
    return round(min(score, 1.0), 2)

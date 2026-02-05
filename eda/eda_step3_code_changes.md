EDA STEP 3 – Code Changes Based on EDA Insights

Objective:
Apply minimal and targeted code changes based on failure patterns identified in EDA Step 2.

Key Findings from EDA Step 2:
1. Most horse power failures occurred when model name extraction failed.
2. Secondary failures occurred due to OCR fragmentation of HP text.
3. Numeric HP values were sometimes detected even when model names were missing.

Code Changes Applied:

1. Executable Pipeline Change
Horse power extraction now receives model name as input so that model-based HP inference can be applied before OCR fallback.

2. Horse Power Extraction Logic
Priority order implemented:
- Model name to HP mapping using domain master data
- OCR-based HP extraction using normalized patterns
- Return null if both fail

3. Model Name Extraction Improvement
Model matching logic relaxed using partial matching and lower fuzzy threshold to reduce cascading failures.

Design Decision Justification:
No retraining or OCR engine changes were performed, as EDA showed failures were rule-based and layout-driven rather than model capacity issues.

Outcome:
These changes directly address the dominant failure buckets observed in EDA Step 2 and reduce null values in horse power and model name fields.

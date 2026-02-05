EDA STEP 2 – Output Explanation

This analysis classifies horse power extraction results into four categories
based on the presence of model name and horse power values.

A_model_present_hp_missing:
These records have a detected model name but missing horse power.
This indicates OCR noise or fragmentation in horse power text even when
the model is correctly identified.

B_model_missing_hp_missing:
These records are missing both model name and horse power.
This is the largest failure group and shows that model extraction failure
is the primary root cause, which then cascades into horse power failure.

C_model_missing_hp_present:
These records have horse power detected but model name missing.
This shows that numeric OCR performs better than semantic model extraction
in some documents.

D_model_present_hp_present:
These records have both model name and horse power correctly extracted.
They represent the best performing cases and define the upper bound
for a rule based system.

Conclusion:
EDA Step 2 shows that most horse power failures originate from model
extraction issues, followed by OCR noise in HP text. This justifies
model based HP inference with OCR fallback instead of retraining models.

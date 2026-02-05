EDA STEP 4: Confidence Recalibration

Objective:
To redesign confidence scoring based on actual field reliability observed during EDA.

Observations:
Asset cost showed highest extraction stability.
Dealer and model name were moderately reliable.
Horse power had frequent OCR failures.
Stamp detection was more reliable than signature.

Implementation:
A weighted confidence approach was introduced.
Each field contributes based on its reliability.
An additional bonus is applied when horse power is inferred using model metadata.

Outcome:
Confidence now reflects extraction trustworthiness instead of raw field count.
This reduces overconfidence in noisy documents and improves decision quality.

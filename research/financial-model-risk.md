# Financial AI and Model Risk

**Role:** complementary empirical research foundation.

**Research question:** How do regime assumptions, temporal drift and model
sensitivity affect the reliability of HMM-based financial decision support?

## What is implemented

- Gold/silver weekly HMM analysis with no-lookahead walk-forward controls.
- Baseline comparisons, transaction-cost assumptions and negative findings.
- SHAP surrogate explanation of inferred HMM states.
- Frozen MSc evidence, clean replay and provenance reconciliation.
- Isolated post-MSc runner that cannot overwrite the submitted work.

## Verified evidence

- Frozen dataset contains 857 weekly observations with a verified hash.
- Clean replay reproduced principal baseline, HMM decision and SHAP outputs.
- The SHAP model explains a Random Forest surrogate of HMM states, not the HMM
  directly.
- A later 102-byte snapshot mismatch is recorded as an artefact-mapping issue;
  it does not invalidate the frozen MSc or clean replay evidence.

## Scientific boundary

This work does not claim profitability, causal market explanation, predictive
superiority or live-trading readiness. A new lawful dataset and locked
post-MSc evaluation are required for further empirical claims.

## Proposed contribution

A model-risk study of regime stability, temporal drift and explanation
reliability under controlled financial time-series evaluation.

## Supervisor decision required

Confirm the distinct post-MSc contribution, evaluation period, stability
measures and whether this should remain a publishable complementary study
rather than a principal doctoral direction.

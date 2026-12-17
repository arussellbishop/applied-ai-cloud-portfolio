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

## Post-MSc update and validation checklist

17 December 2026 · [Dashboard](master-register.md). Local recovery reported 880 weekly rows through 11 December. The 23 additions are a research extension. No independent performance result is claimed.

- Verify the original digest and the weekly sequence from 10 July to 11 December. Check for partial weeks, duplicates and revised prices.
- Rebuild an overlapping period independently with sufficient warm-up. Compare basket membership, adjustments, volatility, drawdown and RSI. Copying the original rows cannot establish calculation parity.
- Compare the two SHAP snapshots by columns, ordered keys and values. Record the cause of the 102-byte difference.
- Review settlement warnings, price conventions, holiday gaps, permitted uses and whether the added weeks influenced design. Freeze features, baseline, seeds, costs and scoring before comparison. Use exploratory language if the period has already informed choices.
- Preserve the next timer receipts and an independent replay report before changing validation status.

## Scientific boundary

This work does not claim profitability, causal market explanation, predictive
superiority or live-trading readiness. Confirmed data rights and a locked
post-MSc evaluation are required for further empirical claims.

## Proposed contribution

A model-risk study of regime stability, temporal drift and explanation
reliability under controlled financial time-series evaluation.

## Supervisor decision required

Confirm the distinct post-MSc contribution, evaluation period, stability
measures and whether this should remain a publishable complementary study
rather than a principal doctoral direction.

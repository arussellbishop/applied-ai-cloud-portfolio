# Doctoral candidate proposal: financial HMM model-risk reliability

[Doctoral research designs for supervision](doctoral-design.md) · [Recent literature and first comparisons](resources/review-method.md)

[Supervisor brief and proposed experiment](supervisor-review.md#financial-ai-and-model-risk) · [All six proposals](index.md#supervisors)

**Status:** potential empirical doctoral candidate; strongest completed MSc
research foundation; supervisor selection required.

## Proposed title

**Reliability, regime stability and model-risk sensitivity in walk-forward
financial Hidden Markov Models**

## Research question

How sensitive are financial HMM regime classifications and decision-support
outputs to temporal drift, feature assumptions, state specification and
evaluation choices under locked out-of-sample testing?

## Existing work

- Awarded MSc gold and silver HMM research.
- 857 weekly observations with frozen data provenance.
- No-lookahead walk-forward evaluation.
- Baseline comparisons and negative findings.
- Clean replay of principal metrics and SHAP surrogate outputs.
- Isolated post-MSc runner that protects the submitted MSc evidence.

The MSc work is concluded and preserved. It does not claim profitability or
doctoral originality. The SHAP explanation is a surrogate explanation of HMM
state assignments, not direct HMM interpretability.

## Potential contribution

A locked model-risk reliability protocol showing when apparent regime-model
performance is unstable under reasonable changes in data, features, state
count, costs and temporal evaluation. The contribution would be empirical and
methodological, not a claim of profitable trading.

## Proposed method

Freeze a post-MSc dataset snapshot, feature set, state counts, seeds, costs and
decision rules. Run rolling-origin evaluation against simple statistical and
machine-learning baselines. Report calibration, stability, regime persistence,
drawdown, turnover, cost drag and sensitivity. Keep all new outputs separate
from the assessed MSc submission.

## Supervision and boundaries

This project could use technical supervision in quantitative finance,
statistics and machine learning. No human participants or ethics approval is
required for the planned historical-data analysis, subject to lawful data and
licensing.

## Main gap-closure work

- Resolve the later SHAP snapshot schema mismatch without altering MSc files.
- Run the isolated post-MSc replication on a lawful updated data snapshot.
- Freeze the new evaluation before fitting.
- Compare stability and sensitivity against competing models.
- Establish whether the result is sufficiently distinct and original beyond the
  submitted MSc research.

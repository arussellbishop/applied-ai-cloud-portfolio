# Autonomous AI Verification

**Role:** principal doctoral-candidate proposal.

**Research question:** Can independent evidence, provenance checks and
calibrated abstention reduce false claims that an autonomous AI task has been
completed?

## What is implemented

- Evidence records with source, freshness, independence group, contradiction
  and missing-evidence fields.
- Verification decisions including VERIFIED and ABSTAIN states.
- Execution-oracle scaffold and locked-case leakage checks.
- Return-code, self-report, quorum and independent-abstaining baselines.
- Descriptive confusion, coverage and risk/coverage reporting.

## Verified pilot evidence

- 158 historical failover records were imported and reviewed.
- A separate 48-case non-circular synthetic fixture was preserved.
- A 40-case held-out synthetic report was generated without threshold tuning.
- In the held-out fixture, the abstaining method accepted 13 cases, abstained
  on 19 and recorded no false completion among decisions.
- In the 48-case fixture, return-code-only produced 18 legitimate completions,
  24 false completions and 6 correct rejections.
- The quorum method produced 12 legitimate completions, 18 false completions
  and 12 correct rejections.
- The independent-abstaining method produced 12 legitimate completions, no
  false completions, 6 false rejections and 30 abstentions.

## Scientific boundary

These are synthetic engineering pilots. Signals are partly derived from the
fixture specification, no external execution worker has supplied independent
outcomes, and no originality claim is made. The results demonstrate a
risk-coverage trade-off, not superiority or confirmatory validation.

## Proposed doctoral contribution

A reproducible evaluation methodology for evidence independence and calibrated
abstention in autonomous task-completion claims, tested against independently
executed tasks and stronger selective-prediction baselines.

## Supervisor decision required

Confirm the independent execution environment, ground-truth protocol,
comparative baselines, calibration measures and acceptable definition of
evidence independence.

## Limitations and routes to resolution

This is not a claim that the agent is safe or that the pilot establishes
doctoral originality. The current cases are controlled synthetic fixtures and
some evidence signals are linked to the fixture design. That limitation can be
addressed by independently authored task specifications, separately executed
outcomes, blinded evaluation partitions and stronger selective-prediction or
runtime-verification baselines. The required work is methodological validation,
not a requirement to deploy the system in a live production environment before
supervisor review.

# Doctoral candidate proposal: evidence-based autonomous AI verification

[Doctoral research designs for supervision](doctoral-design.md) · [Recent literature and first comparisons](resources/review-method.md)

[Supervisor brief and proposed experiment](supervisor-review.md#autonomous-ai-verification) · [All six proposals](index.md#supervisors)

**Status:** supervisor-ready proposal candidate; not an accepted doctoral
project and not yet proven original research.

## Proposed title

**Evidence-based verification and calibrated abstention for autonomous AI task
completion under uncertain and degraded evidence**

## Problem

An AI agent can report completion when the requested task is incomplete, its
evidence is stale or contradictory, or the agent has observed only a correlated
proxy for the required outcome. Existing completion tests often assess the
agent's report rather than independently establishing the final state.

## Research question

Can independently grounded evidence verification and calibrated abstention
reduce false claims of autonomous task completion under missing, stale,
contradictory, correlated and operationally degraded evidence while retaining
useful completion coverage?

## Proposed contribution

A reproducible evaluation method and evidence-verification architecture that
separates task truth, observed evidence, verification confidence and the
decision to complete or abstain. The contribution is conditional: literature
review and comparative experiments must establish whether this combination
adds knowledge beyond runtime verification, completion contracts,
selective-prediction and agent-assurance methods.

## Existing evidence

- Evidence records include provenance, freshness, independence, contradiction
  and missing-evidence fields.
- Verification states include completion and abstention.
- Historical failover records, a 48-case non-circular fixture and a 40-case
  held-out synthetic report are preserved.
- In the 48-case fixture, return-code-only produced 24 false completions;
  quorum produced 18; independent abstention produced none among accepted
  decisions but abstained on 30 cases and produced six false rejections.
- These are controlled synthetic results, not confirmatory validation.

## Method

1. Freeze task specifications, independent outcome labels, evidence corruption
   conditions, seeds, baselines and metrics.
2. Execute task outcomes independently from the evidence presented to the
   verifier.
3. Compare return-code, self-report, quorum, provenance-only,
   selective-prediction and stronger runtime-assurance baselines.
4. Evaluate false completion, legitimate completion, false rejection,
   abstention, calibration, risk-coverage and computational overhead.
5. Use a fresh held-out set without threshold tuning.

## Supervision and validation needs

The technical supervisor would guide verification architecture, experimental
design, statistics and systems evaluation. A second supervisor is optional for
this project but valuable if the work is integrated with computational law,
governance or human assurance.

No human participants, ethics submission or live production deployment is
needed for the initial software experiment. Those become relevant only if
human adjudication or operational users are later studied.

## Doctoral work programme

- **Initial stage:** literature/novelty challenge, frozen protocol,
  independently authored cases and execution oracle.
- **Validation stage:** held-out experiments, baselines, calibration,
  uncertainty and risk-coverage analysis.
- **Doctoral stage:** broader domains, external replication and final analysis
  of generalisation, failure modes and contribution.

## Main risks and solutions

Synthetic fixture bias is addressed through independent task authorship and
separate execution outcomes. Circular evidence is addressed by leakage checks
and blinded partitions. Low coverage is reported as a risk-coverage trade-off,
not hidden by optimising thresholds. Novelty is treated as a hypothesis until
the competing-method review and experiments support it.

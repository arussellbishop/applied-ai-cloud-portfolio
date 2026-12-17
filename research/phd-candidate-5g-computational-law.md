# Doctoral candidate proposal: 5G computational law and regulatory assurance

[Doctoral research designs for supervision](doctoral-design.md) · [Recent literature and first comparisons](resources/review-method.md)

[Current 5G research plan](assurance-resources/plan.md) · Use the Kaggle derivative for exploration. Prioritise independent investigation evidence. Official replication remains a separate objective.

[Supervisor brief and proposed experiment](supervisor-review.md#5g-security-and-computational-law) · [All six proposals](index.md#supervisors)

**Status:** supervisor-ready interdisciplinary proposal candidate; active
research direction, not legal advice, provider certification or an accepted
doctoral project.

## Proposed title

**Uncertainty-aware computational legal reasoning and independent evidence
verification for 5G telecommunications security assurance**

## Problem

Security analytics can identify anomalous network activity, but a classifier
output is not itself a legal conclusion. A useful assurance system must retain
the source of each observation, represent uncertainty and applicability, map
evidence to bounded statutory requirements, expose missing or contradictory
records and escalate interpretation to a professional.

## Research question

Can a provenance-aware computational-law interface improve the reliability and
auditability of mapping 5G security observations to bounded regulatory review
states without treating attack probabilities as probabilities of statutory
non-compliance?

## Proposed contribution

A reproducible end-to-end method connecting network-flow analysis, uncertainty
assessment, evidence integrity and formal statutory rule representation. The
system would produce traceable states such as `REQUIREMENT_SUPPORTED`,
`INSUFFICIENT_EVIDENCE`, `APPLICABILITY_UNDETERMINED` and
`PROFESSIONAL_REVIEW_REQUIRED` rather than automated legal conclusions.

The contribution remains conditional on comparison with existing computational-
law, assurance-case, formal-reasoning and telecommunications-security methods.

## End-to-end research demonstrator

1. Dataset or PBX/security observation.
2. Intrusion or anomalous-activity classifier.
3. Calibration and uncertainty assessment.
4. Provenance, freshness, integrity and contradiction checks.
5. Formal representation of the relevant statutory provision.
6. Evidence-to-obligation mapping.
7. Explainable regulatory review report and professional escalation.

The current legal focus is the Electronic Communications (Security Measures)
Regulations 2022 (SI 2022/933), Regulation 6. Other statutes, such as the
Computer Misuse Act 1990, would be separate modules with separate applicability
and intent conditions rather than being merged into Regulation 6.

## Existing evidence

- Kaggle-derived 5G-NIDD `Combined.csv` preliminary evaluation.
- Locked RF reference: 72.97% accuracy and 69.58% balanced accuracy.
- Controlled RF: 73.4553% accuracy; Decision Tree: 76.5046%.
- Signature-group stress test: 51.0688% accuracy and 50.6784% balanced
  accuracy; grouping limitations are recorded.
- Python/OPA scenarios: 5/5 passed.
- Formal Regulation 6 checks: 4/4 passed.
- Synthetic integration suite: 8/8 passed.
- RuleScan upstream reproduction: 35/35 passed.
- PBX and secure-communications laboratory evidence provides a controlled
  technical testbed, not provider-level compliance evidence.

## Method and evaluation

- Preserve the derivative dataset as preliminary evidence and do not claim
  equivalence to the official fields-preserved archive.
- Compare deterministic Python rules, OPA/formal rules and the shared
  verification layer using identical controlled cases.
- Test sufficient, missing, stale, contradictory, invalid and uncertain
  evidence.
- Keep technical classification, evidence sufficiency, applicability and
  legal interpretation as separate outputs.
- Use official statutory source versions and record researcher-created formal
  interpretations separately from statutory wording.
- Evaluate traceability, consistency, abstention, explanation quality,
  maintenance cost and computational overhead.

## Supervision structure

Two supervisors are a reasonable expectation:

- **Technical supervisor:** machine learning, network security, formal methods,
  systems architecture and experimental evaluation.
- **Legal/computational-law supervisor:** statutory interpretation, legal
  informatics, regulatory reasoning and legal validity.

The final supervisory arrangement is a USW decision based on expertise and
capacity.

## Ethics and external evidence boundary

The current work uses public law, controlled synthetic scenarios, a derivative
research dataset and a private laboratory. It does not involve human
participants or a real provider. Ethics review is only required if later work
uses human adjudicators, identifiable operational data or user studies.

Provider-level evidence is not required for the proposal stage. If the project
later claims real-world regulatory effectiveness, authorised provider or
partner evidence would be required. Until then, the correct output is a
bounded research assessment, not a compliance determination.

## Doctoral work programme

- **Initial stage:** complete literature/novelty challenge, clause-level
  traceability, formal assumptions and frozen comparative protocol.
- **Validation stage:** execute controlled end-to-end cases and compare the
  rule/ML/verification variants.
- **Doctoral stage:** evaluate transfer across validated datasets or authorised
  testbeds, obtain professional review and assess generalisation and limits.

## Main risks and solutions

Dataset provenance is handled by explicit derivative-data labelling and a
separate official-archive objective. Legal overclaiming is prevented by
professional-review states and source-linked reasoning. Synthetic-case bias is
handled through independently authored scenarios. Provider-scope uncertainty
is represented explicitly rather than silently assumed.

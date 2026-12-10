# Doctoral candidate proposal: 5G computational law and regulatory assurance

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


## 2026-12-10 — CL-01 proposed clause-level assurance pilot

Source check: official indexed text of [SI 2022/933 regulation 6](https://www.legislation.gov.uk/uksi/2022/933/regulation/6?timeline=false), corroborated by the [official explanatory memorandum](https://www.legislation.gov.uk/uksi/2022/933/pdfs/uksiem_20220933_en.pdf). Direct page retrieval failed; indexed statutory text was available. This is a source check, not legal validation or a complete amendment audit.

| Clause | Proposed evidence target (research interpretation) |
|---|---|
| 6(1) | Access monitoring and anomaly-risk analysis; network-provider scope |
| 6(2)(a) | Operational monitoring, compromise detection and automation feasibility |
| 6(2)(b) | Investigation records for anomalies |
| 6(3)(a–b) | Access identity records and permission-exceedance records |
| 6(3)(c–d) | Manual-change alert records and timely activity analysis |
| 6(3)(e) | Secure retention evidence, minimum 13 months for specified data |
| 6(3)(f) | Evidence of protection against monitoring interference |
| 6(4) | Equipment inventory; explicit out-of-scope extension for this pilot |

Regulation 6(4) must not disappear from a full Regulation 6 assessment. CL-01 covers only paragraphs (1)–(3); no whole-regulation verdict. Provider status, public-network/service scope, security-critical functions, proportionality and applicable exemptions require separate evidence and professional interpretation. An absence of detected attacks is not evidence that monitoring duties are satisfied.

**Competing methods and novelty challenge.** [LegalRuleML Core 1.0, Palmirani et al. (eds.), OASIS, 2021](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.html) is an established normative representation standard, not a novel contribution of this project. Compare Boolean Python, OPA with explicit unknown handling, three-valued formal reasoning, and the same formal reasoning with provenance/freshness/independence gates. The final pair isolates the incremental value of evidence gating. Existing Python/OPA/Z3 and seven-case reports are historical reported execution, not independently reproduced here. Novelty remains conditional on broader assurance-case and computational-law literature comparison.

**Design (proposed).** Eight independent synthetic scenario families, each with six variants (clean, missing, stale, contradictory, untrusted provenance, unknown applicability), yielding 48 paired cases across four methods. Include all in-scope clause targets, both supported and unsupported clean cases, and separate synthetic network/service roles. Freeze a manifest, rule version, evidence hashes, synthetic clock, freshness policy and independent expected outcomes before running. Hold out four entire families; use remaining four for debugging only. An independent author must seal the answer key before implementation changes; no reuse of the seven historical scenarios as held-out cases.

For each obligation let applicability A and evidence predicate E take values T/F/U. Use strong Kleene conjunction for required facts; conflicting or invalid evidence is flagged separately and cannot be promoted to T. If A is U, return applicability undetermined; if A is F, return out of scope; if A is T, report supported only when all required predicates and provenance gates pass, otherwise report gap or insufficient evidence with escalation. The classifier posterior P(attack|observations) is a separate technical field, never P(statutory breach). Record clause ID, evidence IDs, source version, rule version and reason for every output.

Primary metric: false support = count of unsupported/unknown oracle cases labelled supported divided by all unsupported/unknown oracle cases. Also report supported-case recall, abstention rate, trace completeness, per-family paired differences and runtime. Report raw denominators and family-level results; the small pilot is descriptive, not powered confirmatory evidence. Proposed safety gates: zero false support on held-out cases, 100% clause/evidence trace completeness, no support on unknown applicability or untrusted required evidence, and at least 80% recall on oracle-supported held-out cases (if denominator zero, gate not evaluable). Report failures without retuning on held-out data.

**Bounded local handoff (not authorised for execution here).** First confirm existing reliability acceptance and explicit workspace binding. Audit current Python/OPA/Z3 interfaces and reuse them; no new framework. Use synthetic JSON only, no live traffic, personal data, paid calls or downloads. Freeze fixture and answer-key hashes; run existing regression tests then four arms in an isolated workspace with a 30-minute wall-clock cap, one attempt, no automatic retries. Save manifest, versions, stdout/stderr, per-case decisions, metrics and hashes; independent reviewer checks oracle and receipts. Stop on missing dependency, failed regression or timeout and preserve evidence. Do not modify frozen historical results. Official fields-preserved 5G-NIDD, temporal HMM/CBN validation, legal review and broader literature remain dependencies; this pilot does not require the dataset. No experiment executed in this pass.

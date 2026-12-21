# Doctoral candidate proposal: 5G computational law and regulatory assurance

**21 December 2026 — Interpretation-aware extension (proposed, not executed).** [Design and source review](interpretation-aware-regulatory-assurance.md). Regulation 6(2)(b) remains the primary experiment; broader transfer is conditional on source/adjudication admission. Distinguish technical error, factual uncertainty and competing legally defensible arguments about appropriate/proportionate investigative measures; maintain the 10/10 negative comparator result and current source exclusions. No whole-regulation verdict or legal compliance determination.

[Doctoral research designs for supervision](doctoral-design.md) · [Recent literature and first comparisons](resources/review-method.md)

[Current 5G research plan](assurance-resources/plan.md) · Use the Kaggle derivative for exploration. Prioritise independent investigation evidence. Official replication remains a separate objective.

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


## 2026-12-10 — CL-01 second-stage novelty and independent evidence controls

Source records checked: [Siriwardhana et al., IEEE Data Descriptions 2025](https://doi.org/10.1109/IEEEDATA.2025.3592888), peer-reviewed status confirmed by [OuluCRIS](https://oulu.cris.fi/en/publications/35f446b5-a691-4666-92bd-66321e66e1f5); [ARCCS technical report, 2026](https://geofila.github.io/ARCCS/ARCCS_Report.pdf), peer-review status unconfirmed. ARCCS already decomposes regulatory text into traceable requirements and evaluates documentary evidence with confidence and explanations. Thus evidence-linked regulatory checking alone is not an originality claim. Compare a documentary retrieval-and-requirement-matching baseline inspired by ARCCS, explicitly not a reproduction, against the existing formal arms. The candidate distinction is independently verified telemetry-to-obligation mapping under uncertain applicability and correlated evidence, not automatic legal interpretation. The dataset descriptor identifies public data DOI [10.23729/e80ac9df-d9fb-47e7-8d0d-01384a415361](https://doi.org/10.23729/e80ac9df-d9fb-47e7-8d0d-01384a415361) and describes time-series data from a functional test network; this does not establish that the local derivative preserves sequence fields or that the official archive has been acquired.

**Proposed independent development controls (not held-out evidence).** For each pair below keep the technical classifier output fixed and change only the legal/evidence context. Independent authors should define the expected review state and cite the relevant clause; the implementation author must not supply the sealed held-out key.

| Mutation | Matched valid control | Required distinction |
|---|---|---|
| Evidence refers to a different network function | Correct function and scope | No support from wrong subject |
| Two receipts derive from one underlying observation | Separately acquired corroboration | Do not count correlated receipts as independent |
| Evidence timestamp outside frozen freshness policy | In-policy timestamp | Stale evidence cannot establish current support |
| Provider applicability unknown | Explicit synthetic applicable role | Unknown is not false or supported |
| Attack posterior changes while monitoring evidence is unchanged | Same monitoring evidence with low posterior | No automatic change in statutory support solely from posterior |

For evidence records define a provenance equivalence relation by common originating observation ID; count distinct origin classes rather than receipt count. Missing origin IDs are unknown, not independent. Distinct IDs are necessary but not sufficient for independence; shared acquisition or transformation dependencies must be disclosed. For paired cases measure mutation detection and valid-control acceptance separately, with raw counts; require all development controls to behave as specified before freezing the held-out manifest. The fifth pair tests invariance, not rejection. Do not tune on the existing held-out families. For the documentary baseline provide the same source clauses and evidence records, fixed retrieval budget and identical output labels; report unsupported support and supported recall at comparable coverage, plus trace completeness. If no lawful local model is available, use deterministic lexical retrieval and label it as such. No claim of reproducing ARCCS.

**Archive admission gate (proposed).** Before HMM/CBN experiments, obtain authorised archive metadata and licence, hash downloaded files, record capture/base-station/session and timestamp semantics from documentation, check monotonicity within documented sequences, duplicate signatures across partitions and label leakage. Do not infer sequence from CSV row order. Freeze group-disjoint train/calibration/test partitions before feature fitting; if capture grouping or chronology cannot be established, stop temporal evaluation and retain the derivative-only classification boundary. Causal interpretation additionally requires an explicit DAG, assumptions and sensitivity analysis; predictive association is not causal identification.

No experiment executed, no legal interpretation independently validated, no archive downloaded. Existing reliability acceptance precedes the bounded CL-01 local handoff. Legal reviewer must confirm clause mapping, amendment/version applicability and the institution's ethics requirements before human or provider validation. Research-watch and email outputs were not inspected; this is a targeted protocol refinement rather than duplicate ongoing monitoring.


## 2026-12-15 — CL-01 official archive acquisition and leakage admission

The [Fairdata catalogue](https://etsin.fairdata.fi/dataset/9d13ef28-2ca7-44b0-9950-225359afac65/data) was rechecked on 2026-12-15: CC BY 4.0, download service reported unavailable. The peer-reviewed [2025 IEEE descriptor](https://doi.org/10.1109/IEEEDATA.2025.3592888), pp. 358–369, is corroborated by the [University of Oulu published-version record](https://oulurepo.oulu.fi/items/2ad3397d-7fd5-4f76-a44c-c623bb551bef). Its records-and-storage section describes separate session captures and derived flow files. This supports an acquisition plan, not a claim of verified chronology.

Prioritise BTS1_BTS2_fields_preserved.zip (44.37 MB), BS1_each_attack_csv.zip (23.47 MB), BS2_each_attack_csv.zip (17.26 MB), approximately 85.10 MB total, plus README.pdf, rather than the 7.44 GB collection. Record catalogue version, attribution, acquisition date, archive/member hashes and schema. Do not substitute a third-party mirror without independent provenance review. No archive acquired here.

Proposed leakage admission: derive session membership from documented capture provenance, not from labels or an inferred timestamp column. Quarantine identifiers, absolute times and fields that encode capture membership from predictor inputs; retain them separately for partitioning and audit. Compare a metadata-only diagnostic with the locked RF feature baseline on the same group-disjoint folds; high metadata-only performance is a confounding warning, not evidence of deployable detection. Check exact feature-signature intersection between train and test, report counts and class support per fold, and exclude or separately report overlapping signatures under a predeclared policy. If a class has no independent test session, report its generalisation metric as not evaluable rather than splitting the session. Fit transformations and calibration only on their respective training/calibration groups. HMM requires documented within-session ordering; reset state at boundaries and use filtering rather than future-conditioned smoothing for online predictions. No temporal claim until independent review of the manifest and split receipts. Keep the existing CL-01 synthetic legal pilot separate and unchanged.

Bounded handoff after reliability acceptance and separate authorisation: one 30-minute metadata/acquisition attempt when the official service is available; stop on access failure, licence uncertainty or missing session documentation. No paid access, live traffic, or new framework. Proposed only; no new execution or legal validation.


## 2026-12-21 — Telecommunications controls: evidence boundary

The [resource review](resources/README.md#2026-12-21--iso27011-access-and-edition-verification) establishes edition equivalence and lawful online access for ISO27011, not a local acquisition or independent clause adjudication. For a blinded investigation packet, use logging retention rationale and chronology as context, with the underlying ISO/IEC 27002 controls subject to authorised clause review. A log entry, a retention policy or an asserted quality flag is not evidence that an investigation was sufficient. Preserve the existing 10/10 same-information simple-gate negative result; compare real origin/chronology verification against declared quality at matched coverage, using independently established outcomes. No newly executed cases, regulatory labels or maturity promotion.

# Doctoral candidate proposal: AI governance assurance effectiveness

**Status:** potential doctoral candidate and strong regulated-industry
demonstrator; supervisor and ethics route required before human validation.

## Proposed title

**Does evidence-led AI assurance improve the detection of missing,
contradictory and unreliable governance evidence?**

## Research question

Can structured evidence provenance, uncertainty states and corrective-action
traceability improve the reliability and efficiency of AI governance assurance
compared with document-only review?

## Existing work

- ISO/IEC 42001-aligned assurance demonstrator.
- Synthetic AI inventory, risk, impact, data, supplier, audit and CAPA records.
- 60-case synthetic evaluation with unique identifiers.
- Evidence rendering and consistency validation.
- Private governance workstation and AUT evidence operations.

The current result establishes a reproducible representation and engineering
demonstrator. It does not establish certification, legal conformity or human
review effectiveness.

## Potential contribution

A measurable assurance-effectiveness protocol that evaluates whether
evidence-linked governance workflows identify important gaps more reliably than
document-only review, while preserving uncertainty and escalation.

The contribution is conditional on comparison with existing AI governance,
assurance-case, audit and human-review research. A control crosswalk alone is
not a doctoral contribution.

## Proposed method

Create blinded synthetic cases with controlled missing, stale, contradictory
and misleading evidence. Compare document-only review, structured evidence
review and evidence-plus-verification review. Measure critical-gap detection,
false assurance, missed findings, remediation quality, time and confidence.

If human adjudication is later used, obtain the appropriate ethics approval,
consent, secure storage and inter-rater protocol before recruitment.

## Supervision and boundaries

This project is well suited to joint supervision in AI governance/assurance,
applied machine learning, audit and law/regulation. The current software work
does not require participants or ethics approval.

## Main gap-closure work

- Complete the competing-method literature comparison.
- Freeze synthetic-case generation and independent answer keys.
- Define adjudication and inter-rater metrics before any recruitment.
- Compare the three review modes using blinded cases.
- Establish whether evidence-led assurance produces a measurable benefit.


## 2026-12-10 — GA-01 blinded synthetic assurance effectiveness pilot

Targeted contemporary source-record review (not systematic or reproduced):

| Source | Established approach and implication |
|---|---|
| Stettinger et al., IEEE Access 2024, https://doi.org/10.1109/ACCESS.2024.3364387 | High-risk AI trustworthiness assessment; control assessment is established. |
| MITRE, 2024 technical report, https://www.mitre.org/news-insights/publication/repeatable-process-assuring-ai-enabled-systems-executive-summary | Lifecycle risk and assurance planning; not a peer-reviewed trial. |
| Frontier AI developers need an internal audit function, Risk Analysis, first published 2024, https://doi.org/10.1111/risa.17665 | Organisational independence is a substantive assurance requirement. |
| Risk-Based AI Assurance Framework, Information 2026, https://doi.org/10.3390/info17030263 | Quantitative evidence adequacy and risk gating already proposed and demonstrated on scenarios. |
| Audit-as-code: a policy-as-code framework for continuous AI assurance, 2026 journal article, https://pmc.ncbi.nlm.nih.gov/articles/PMC12979488/ | Executable controls, evidence bundles and deterministic deployment gates are direct competing methods. |
| Artificial Intelligence (AI) assurance: challenges, gaps, and the path forward, 2026 journal review, https://doi.org/10.1007/s10462-026-11719-y | Testable claims, lifecycle validity and evidence obligations are established research priorities. |

Candidate gap (unconfirmed): quantify the incremental effect of independent evidence checks on detection of deliberately seeded critical defects, relative to equally informative document and structured reviews. Neither a control crosswalk, a readiness score nor policy-as-code is novel alone. Compare against the 2026 executable-control approach explicitly; do not claim superiority without implementation and matched evaluation.

### Protocol (proposed, not executed)

Retain the existing 60-case synthetic suite as development evidence; its reported 60/60 representation checks are not independent detection accuracy. Create a separate 72-case fixture set: 12 governance families (inventory, ownership, risk, impact, data lineage, model version, validation, supplier, monitoring, incident, audit, corrective action) crossed with six conditions (supported, missing, stale, contradictory, misleading provenance, failed independent check). Six entire families are development and six held out. Each fixture has a frozen synthetic policy, evidence IDs, timestamps, criticality and expected finding/decision. Include benign discrepancies and noncritical gaps to test over-escalation. Independent author seals answer key and severity before tuning; exclude answer labels from inputs. Randomise case IDs and order. No real company records.

Three paired arms: document-only review, structured evidence review, structured evidence plus executable independent verification (audit-as-code comparator). Same underlying facts, policy, model/version if used, time and tool budget; verification arm receives no privileged answer key. Provide equivalent raw receipts to all arms, with executable checking as the intervention. Freeze deterministic rules and report any stochastic repetitions separately. 216 planned evaluations, 108 held out. An optional fourth arm with explicit uncertainty and provenance gates may follow only after preregistration, to distinguish those gates from generic executable checking.

Primary outcomes: critical-gap recall = detected critical oracle findings / all critical oracle findings; false assurance = unsupported cases declared adequate / all unsupported cases. Report finding precision, supported-case recall, abstention, trace completeness, remediation validity (fixed rubric: correct control, evidence request, owner role and verification step), runtime and resource use. Separate case-level and finding-level denominators; report paired family-level differences and descriptive uncertainty, not independent-case significance. Missing denominator means not evaluable. Proposed gates for verification arm: zero false assurance on critical unsupported cases, at least 90% critical-gap recall, at least 80% supported-case recall, 100% required trace fields. Compare against structured-only arm and retain null or adverse differences; zero observed errors does not establish zero population risk.

For later human review, obtain institutional ethics determination before recruitment; independent reviewers blinded to oracle and study hypothesis where feasible, counterbalanced assignment without repeat exposure to the same case, no employment evaluation, consent and de-identification. Measure agreement before consensus using Cohen's kappa for two raters (report raw agreement and prevalence too); adjudicate disagreements with a third reviewer and preserve original labels. Determine sample size from pilot variability and reviewer/case clustering, not the software fixture count. Human effectiveness cannot be inferred from software results.

### Bounded handoff

After existing AiOS/AUT reliability acceptance and explicit workspace binding, audit current governance renderer, validator and adjudication evaluator; reuse them, do not duplicate. Freeze synthetic fixtures, oracle hashes, policy version and arm definitions; run existing regressions then three arms, one attempt, 30-minute total cap, no paid calls or live changes. Stop on missing dependency or timeout and preserve partial receipts. Save per-case findings, decision, evidence IDs, runtime, versions, fixture hashes and independent scoring report. No certification, statutory conformity or human-effectiveness claim. Thresholds, family split and optional fourth arm are provisional design decisions for supervisor review. No experiments or human recruitment in this pass.


## 2026-12-10 — GA-01 second-stage criterion audit and matched-coverage adjudication

Two additional contemporary peer-reviewed sources checked against official proceedings/publisher records: Lam et al., FAccT 2024, https://doi.org/10.1145/3630106.3658957 (https://facctconference.org/static/papers24/facct24-72.pdf), establishes criterion-based external assurance auditing, including a practical bias-audit application. Schiff, Kelley and Camacho Ibáñez, Big Data & Society 2024, https://doi.org/10.1177/20539517241299732, reports interviews with 34 audit ecosystem participants across seven countries and identifies weaknesses in success measurement and stakeholder involvement. Supporting consensus report (not a peer-reviewed experiment): IPIE 2024, https://www.ipie.info/research/sr2024-3, DOI 10.61452/ZWED1485, emphasises independent auditors and evidence access. These sources challenge novelty of criterion mapping and independence alone; none is reproduced here. The candidate contribution is a controlled estimate of incremental executable evidence checking under fixed audit criteria, not a substitute for external audit or stakeholder participation.

### Locked adjudication extension (proposed)

Use the existing 72-case design and three arms without changing the held-out split. Before sealing, assign each case a criterion ID, applicability (yes/no/unknown), evidence adequacy (supported/unsupported/indeterminate), severity and expected disposition. Keep criterion interpretation separate from evidence validity. A non-applicable criterion requires affirmative scope evidence; unknown applicability cannot become a pass. The independent author records a minimal counterexample and expected finding for each seeded defect. A second checker validates the oracle against the synthetic policy before arm outputs are revealed; disagreements remain indeterminate and are reported separately. Do not claim organisational independence from two software processes sharing an author.

Development-only admission controls: paired valid and invalid cases for duplicated receipts sharing one source, wrong system/version attribution, unsupported non-applicability, and a signed but stale receipt. All eight must be correctly classified before held-out access. These are additional development controls, not additional held-out observations. Store source-root identifiers separately from receipt IDs; a hash authenticates bytes, not the underlying assertion. All arms receive equivalent facts; no oracle leakage. The criterion-audit comparator uses the same explicit criteria and a documented manual-style checklist; the structured arm uses the same checklist and structured records. The executable arm adds independent checks. Do not represent this adaptation as a reproduction of Lam et al.

### Estimands and decision gate

For arm a, define coverage C_a = (number of definitive adequate or deficient decisions)/N, false assurance F_a = (unsupported cases declared adequate)/(all unsupported cases), and selective error R_a = (incorrect definitive decisions)/(all definitive decisions). Report the three jointly with supported-case recall and critical finding recall; abstention is neither correct assurance nor an automatic error. Unknown oracle cases are excluded from binary accuracy but counted in coverage and reported separately. If a confidence ordering is available, lock it on development families and compare selective error at common attainable coverage; otherwise report unmatched operating points and explicitly decline matched-coverage claims. No threshold selection on held-out labels. Report paired differences by family and raw counts, including ties; six held-out families are too few for strong population inference. A zero observed critical false-assurance count is a pilot gate, not a guarantee. Retain existing thresholds and report any failure or adverse comparison.

For later human evaluation, include stakeholder-relevant harms and an explicit escalation channel; technical fixtures alone cannot measure social impact. Obtain ethics determination before recruitment and independent review of the rubric. No actual organisation, certification or legal compliance inference.

### Handoff and evidence status

Within the existing 30-minute GA-01 cap after reliability acceptance, first inspect existing renderer and scoring interfaces, then run the eight development controls only if fixtures and independent oracle are available. Stop on missing oracle, workspace mismatch or failed regression; preserve receipts and do not open held-out cases. No local execution, human study, or independent outcome verification in this documentation pass. Source records checked; experimental extension proposed. Thresholds and comparator adaptation require supervisor approval.


## 2026-12-15 — GA-01 independence stress and evidence reliance

Contemporary source records checked 2026-12-15: Ghanem, *Who Audits Whom, on What Substrate, with What Evidence?*, September 2026 preprint (peer review unconfirmed), https://arxiv.org/abs/2609.18272 and https://zenodo.org/records/22780929, proposes grading principal, substrate and evidence independence. This directly challenges novelty based on independent checks alone. Amironesei et al., NIST ARIA pilot evaluation report (2025), https://doi.org/10.6028/NIST.AI.700-2, is an official technical report, not a peer-reviewed trial; its layered evaluation and measurement trees motivate separating technical detection from real-world impact. Neither study is reproduced here.

Proposed development diagnostic, within existing GA-01 controls: annotate each evidence check with three categorical independence attributes (principal, substrate, evidence), each documented as shared, distinct or unknown. Do not infer independence from distinct process IDs. For the duplicated-receipt and wrong-version controls, compare the original evidence chain with a matched chain containing a separately authored reference observation. Keep the criterion, severity and underlying facts fixed; record whether the disposition changes and whether that change agrees with the sealed oracle. Unknown independence cannot be promoted to verified independence. This is a diagnostic of the existing executable arm, not a fourth held-out arm or additional independent observations.

Report the number of incorrect adequate decisions per unsupported case within each observed independence category, together with definitive-decision coverage and raw denominators. Sparse or empty categories are descriptive or undefined; do not estimate a causal effect from this diagnostic. The conditional contribution is incremental defect detection under controlled evidence dependence and fixed criteria, not a new independence taxonomy. A null improvement over the structured checklist is a valid negative result.

Admission requires independent author and reviewer to agree on source-root attribution and expected dispositions before opening held-out cases. Within the existing 30-minute cap, after reliability acceptance and separate authorisation, inspect these annotations on existing development controls only; stop on unknown oracle provenance or failed controls. No real organisational records, participant recruitment, new dependencies or model calls. Institutional ethics determination remains required before human research. Proposed only; no new experiments, imported benchmark material or independent validation.


## 2026-12-16 — GA-01 evidence mapping versus rule conformance

The publisher record and sections 7–8 of [Machine-Checkable Compliance for AGI Governance](https://www.mdpi.com/3042-9692/1/2/7) (2026 journal article) were checked on 16 December. Its executable norms, blinded model-generated conformance cases and three-coder mapping of public documentation challenge novelty based on executable rules or independent coding alone. Auditor-confirmed real evidence validation remains deferred. Its structured-field conformance and evidence-mapping evaluations are distinct; neither proves normative correctness. No external artifacts imported or reproduced.

Proposed diagnostic within the existing GA-01 development families: for each existing misleading-provenance control, freeze a canonical structured record and a semantically equivalent narrative rendering. Independently annotate each required field as directly supported, proxy-derived or unavailable; preserve the source span and rationale privately. Compare strict direct-evidence mapping with a predeclared proxy policy on identical facts, then run the same frozen rule checker. Count mapping disagreements separately from rule-evaluation disagreements, and report the fraction of unsupported cases incorrectly promoted to adequate by proxy admission. Denominators are the existing eligible controls, not individual fields treated as independent cases. A missing field must not default to a favourable value; malformed values must produce a scoped indeterminate finding rather than abort unrelated controls. Record raw pre-consensus labels and unresolved disagreements. No new held-out arm, threshold or sample size. The conditional contribution is incremental detection of unreliable evidence under matched criteria and budgets, not formalisation or mapping alone.

After existing reliability acceptance and separate authorisation, inspect the existing renderer and evaluator within the established 30-minute cap; use only existing development controls and stop if independent reference mapping is unavailable. No new framework, human recruitment, paid calls or real records. Institutional ethics determination remains necessary before participant research. Proposed only; no execution or independent validation. Source artifact licence and full comparator implementation review remain pending.

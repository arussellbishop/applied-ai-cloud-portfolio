# CL-01 / AV-01: originality challenge and offline development probe
21 December 2026 | Separate synthetic supplement | No parent protocol changed

## Finding
The proposed broad originality claim is **not established**. Recent competitors are exceptionally close; the remaining research question must be a comparative empirical one tied to independently adjudicated UK regulatory argument sets, not an invention of provenance, abstention, formal reasoning or Byzantine fault tolerance.

### Newly identified closest prior art
- Cao et al., ACAL, PMLR 318, May 2026: https://proceedings.mlr.press/v318/cao26b.html — multi-agent argumentative LLMs, quantitative bipolar argumentation, escalation and human contestability. Directly challenges broad interpretation-aware architecture. Obtain and compare full text and licensed artifact before replication.
- Chen et al., LexGuard (arXiv preprint, May 2026): https://arxiv.org/abs/2605.26530 — legal-relevance-sensitive perturbation testing, adversarial agents and solver checking. Do not claim relevance-sensitive perturbations or adversarial SMT as original.
- Devadiga and Lakshman, July 2026: https://proceedings.mlr.press/v356/devadiga26a.html — 180-question US-oriented sequential legal persuasion benchmark; 6,305 valid phase-2 interactions; reports 62.1% abandonment of initially correct answers. Legal disagreement-induced instability is already actively studied.
- Fernández-Isabel et al., *Reliable information fusion in generative multi-agent systems*, https://www.sciencedirect.com/science/article/pii/S095070512602126X — RIF evidence map (175 studies, 82 central full-text studies), no unambiguous central study met stringent quantitative dependency or matched-resource criteria. General dependence-aware evaluation is already proposed; the review supplies independent evidence that reliable evaluation remains underspecified.
- Bara, *Epistemic Sybil Resistance* (September 2026 preprint), https://arxiv.org/abs/2609.01873 — theoretical report-only non-identifiability and >20,000 controlled LLM calls. Directly pre-empts claims of novelty for common-root vs independent corroboration or inability to identify hidden ancestry from reports alone. Repeated extraction may improve information about one root; distinct IDs do not prove independent observations. The toy set gate below deliberately uses an exact-duplicate invariance policy, not a general estimator of marginal information.
- Sadowski and Chudziak (2025), https://arxiv.org/abs/2509.00710 — modular multi-agent formalisation and programmatic statutory inference.
- Braun et al. (2026), https://doi.org/10.18653/2026.uncertainlp-main.19 — legal expert disagreement vs model error signals; case-level distinction remains difficult.
- Ulizko et al. (2026), https://doi.org/10.3390/bdcc10090295 — proof-carrying source-grounded defeasible reasoning and abstention.
- Nguyen et al. (2026), https://proceedings.mlr.press/v356/nguyen26a.html — legal debate and consensus failures.

This is a targeted source-screen, selected full-text passages, and negative evidence search; not a systematic review, exhaustive novelty proof, code reproduction or claims of absence of prior art.

**Residual testable gap:** Is independently adjudicated argument-set preservation under controlled evidential-ancestry and authority/extraction failures an effective way to improve selective regulatory assurance in a bounded UK telecom investigation task, compared with equally informed simple gates, ACAL/proof-carrying argumentation adaptations and dependence-aware fusion? Compare at matched coverage and aggregate resource budget; explicitly distinguish invalid arguments from defensible disagreement. A new domain alone does not prove novelty. The candidate contribution may be a rigorously measured boundary or null result rather than a new algorithm.

## Scope and method
Run `python development_probe.py` with Python 3.12.16, standard library only, no network, LLM calls or external data. The fictional policy requires two distinct declared roots supporting each conclusion, a valid version ID and correct synthetic arithmetic. This is NOT a statutory test or a claim that Regulation 6 imposes a two-source rule. Named origin IDs are assumed, not authenticated. P and N are opposing fictional conclusions; CONTESTABLE retains both; ABSTAIN indicates insufficient evidence.
12 authored diagnostic fixtures, 5 deterministic decision arms. No independent authors, law reviewers, hidden evaluation set, real debate, calibrated uncertainty, BFT or local AiOS/AUT execution. One case uses five records, others two or four; these are records not experimental LLM agent populations. All arms see identical record data; voting arms choose to ignore provenance. The simple same-information gate is deliberately explicit and does NOT reproduce CL-01's seven-condition legal-evidence gate.
Expected labels were manually specified in the same session as code; two cases deliberately change hidden world truth or omit an admissible argument. All results are development controls, not efficacy evidence.

| Arm | Exact dispositions/12 | Wrong definitive / definitive | Correct contestable / 2 | Supported recall / 2 |
|---|---:|---:|---:|---:|
| Majority | 3 | 7/9 | 0 | 1 |
| Unanimity | 3 | 6/8 | 0 | 1 |
| Version/arithmetic checks; no ancestry | 7 | 4/7 | 1 | 1 |
| Same-information simple gate | 10 | 2/6 | 1 | 2 |
| Structured dependency gate | 10 | 2/6 | 1 | 2 |

26/26 diagnostic checks passed: 12 permutation, 12 duplicate-record invariance, one comparator equality, one indistinguishable-world witness. Separate recomputation of exact counts and wrong definitive counts from JSON passed (not independent human verification). No superiority over the strong comparator; different definitive coverage precludes direct matched-coverage superiority versus other arms. The two failed cases are important residual risks:
1. hidden common fault: observable evidence identical to clean support, but true origin is corrupted/untrusted; both strong gates accept it.
2. missing extraction: a legitimate alternative is never supplied; both strong gates return a single conclusion.

These failures demonstrate the necessity of additional observables or external checks. A deterministic method receiving identical observations in both worlds cannot respond correctly to both different expected decisions. Randomisation cannot guarantee correctness either. This is an illustrative special case of established non-identifiability, not a novel theorem (compare Bara).

Source SHA-256 9aa7d70cb0b72be108bfc0f01a88f7ecf1c9745d50211986d4ff2765d65c6388.
Result SHA-256 dfd17e19fbe45ec25a02b82570f15a2a3a7fd71248da6d092e3b2eee489e974e.

## Next gates
1. Qualified independent authors and adjudicators, institutional ethics/access assessment, source versioning and sealed fixtures under CL-01 Regulation 6(2)(b). Existing sources, exclusions and CL-01/FM-01/AV-01 protocols unchanged.
2. Make evidence-source dependence and extraction dependence separate axes; compare complete, partial, unknown and adversarial lineage, independent origins vs exact copies vs non-identical extractions from a common root. Compare provenance plus correlation model, simple gate and formal argumentation without leakage; reference truth unavailable to decision arms. Test legal materiality and paraphrase invariance.
3. Measure preservation of independently accepted arguments, invalid inclusion, false support, abstention, supported recall, risk–coverage and matched resource cost. Compare ACAL/LexGuard/SAC or transparently labelled adaptations after licence verification.
4. Independently verify actual software and origin receipts on AiOS/AUT, then separately execute parent AV-01 experiment. FM-01 transfer conditional on lawful new data, locked evaluation and no reuse of assessed MSc as new work. No new scheduler.
5. Nigel should challenge the strongest comparator and the two failures; another AI review is advisory, not independent legal adjudication.

Proposal wording: Recent studies establish both contestable legal argumentation and source-dependent multi-agent reliability as active research fields. The proposed doctoral investigation will test their intersection in a bounded regulatory setting, explicitly assess when available evidence cannot distinguish genuine legal disagreement from faulty support, and compare selective decision policies at equivalent information and cost. Originality depends on independent evaluation and results rather than the mere combination of established components.

No GitHub, automation or production system changes were made. No claim of completed project, accepted doctorate, or regulatory compliance follows.

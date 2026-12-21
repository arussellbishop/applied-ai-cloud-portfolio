# Doctoral supervision discussion • 17 December 2026

**21 December 2026 — Interpretation-aware assurance extension.** [Research design, contemporary literature and requirements](interpretation-aware-regulatory-assurance.md). Investigate whether dependency-aware verification and computational legal argumentation can distinguish defensible disagreement over statutory meaning from hallucinated sources, faulty calculations and adversarial false agreement. CL-01 provides the principal legal experiment, AV-01 the verification mechanism, and FM-01 conditional transfer. Preserve the existing three distinct empirical objectives and application deadline; no fourth project, protocol substitution, novelty assertion or maturity change.

**21 December 2026 — Owner's working selection: PhD by Portfolio.** CL-01 and FM-01 are selected for substantive project completion; AV-01 is the third project to develop substantially. This supersedes the earlier alternative-thesis framing of this discussion document, without changing the scientific protocols below. The [USW portfolio route](https://www.southwales.ac.uk/gradschool/postgraduate-research-degrees/phd-by-portfolio/accordion-1/) permits up to three related projects and a critical overview; the working application objective is two completed outputs and a third substantially underway. Institutional assessment, eligible outputs, originality and the final selection remain pending. The intended outcome is actual research, not three standalone proposals.

**Provisional synthesis:** trustworthy, uncertainty-aware AI decision-making and independent verification in regulated environments. CL-01 investigates evidence sufficiency for investigation referrals; FM-01 tests whether data reconstruction and regime-model specification change risk classifications; AV-01 tests whether independent end-state checks reduce false completion under interruption. The connecting methodological question is when a decision can be trusted at comparable coverage given uncertainty, provenance and an independently defined outcome. The three distinct empirical questions must stand on their own; use the critical overview to compare their boundaries, not to claim common novelty prematurely.

### Selected portfolio evidence assembly

| Project | Existing inspectable foundation | Evidence needed for substantive closure |
|---|---|---|
| CL-01 | [Candidate](phd-candidate-5g-computational-law.md), [assurance resources](assurance-resources/README.md), [independent review](assurance-resources/independent-review.md) | Reconcile derivative receipt and split; authenticate actual provenance rather than trust declared quality; compare against the seven-condition gate at matched coverage with sealed independent labels, qualified adjudication and uncertainty. Preserve the 10/10 negative comparator finding. |
| FM-01 | [Candidate](phd-candidate-financial-model-risk.md), [financial evidence](financial-model-risk.md) | Preserve frozen MSc evidence and separate new personal contribution; independently reconstruct overlap, resolve SHAP discrepancy, establish lawful inputs, freeze untouched evaluation and compare with strongest representation/resolution and risk baselines. Report uncertainty and null findings. |
| AV-01 | [Candidate](phd-candidate-autonomous-verification.md), [Nigel review](examiner-review.md) | Distinguish regression/recovery evidence from experimental evidence; reconcile attempts and verify durable end states against sealed independent expectations. Compare matched coverage, compute and task budget, failures and duplicates. |

For each selected project assemble into the existing candidate record: (1) problem and falsifiable contribution; (2) closest competing methods and limitations; (3) dated source, code and data receipts with lawful access; (4) a frozen protocol with independent outcome reference, baseline, uncertainty and negative findings; (5) results and reproducible instructions; (6) personal contribution, AI assistance, ethics and limitations; (7) a concise decision packet for the prospective supervisor. Reference shared [resource records](resources/README.md) and avoid duplicating local archives or publishing private material. The third project's status and any substitution require materially better evidence, not a score change.

**Maturity acceptance:** use the existing [Nigel rubric](examiner-review.md), aiming for at least 9/10 per selected project over time. Current recorded scores remain CL-01 5.5, FM-01 5, AV-01 4.5. Do not treat these as completion percentages or increase them on documentation alone. Prioritise experimental evidence and preparation of a coherent application packet ahead of the 1 January 2027 deadline; no promise that scientific closure or academic acceptance can be achieved by that date. No additional resource acquisition, local run, independent verification, or maturity promotion is claimed by this selection decision.

| Direction | What a supervisor can inspect | Decision at the first meeting |
|---|---|---|
| [5G computational law](phd-candidate-5g-computational-law.md) | [Rule crosswalk](assurance-resources/crosswalk.csv), [paired examples](assurance-resources/cases.csv), [review plan](assurance-resources/independent-review.md) | Can independent reviewers establish a defensible reference decision? |
| [Financial model risk](phd-candidate-financial-model-risk.md) | [MSc evidence and replication limits](financial-model-risk.md) | Which change in regime stability would alter a model-risk decision? |
| [Autonomous verification](phd-candidate-autonomous-verification.md) | Synthetic comparisons and a proposed recovery experiment | Can an external verifier distinguish completion from a plausible report? |

[Recent paper candidates](resources/literature.csv) · [Search and appraisal](resources/review-method.md) · [Acquisition status](resources/README.md) · [Six studies](master-register.md)

## Lead 1 • 5G computational law

**Working contribution.** A test of whether the chain of evidence changes the quality of investigation referrals when the network alert is held constant. The research object is the referral and its justification. A network label cannot establish a provider's compliance.

**Why this matters.** The reported Kaggle pilot achieved 69.58% balanced accuracy under the reference split and 50.678% under signature grouping. That difference motivates an evaluation resistant to repeated signatures. It does not measure the quality of a legal decision. The derivative lacks the session and time information needed for temporal claims.

**Design.** Combine doctrinal analysis, design science and a paired blinded evaluation. Start with the [Regulation 6 investigation workflow](assurance-resources/plan.md). Record instrument, provision, effective version, interpretation, exception, required fact and supporting passage. Keep guidance distinct from statutory text. Have a legal reviewer challenge the interpretation before freezing it. Test agreement between Python and Rego on identical inputs and use Z3 to seek counterexamples to stated invariants. Agreement can detect implementation drift but cannot settle interpretation.

**Question and prediction.** At comparable decision coverage, will provenance checks reduce referrals unsupported by the reference panel compared with a document-only rule? The proposed mechanism is that an alert plus an untraceable record should trigger a request for evidence. A rival explanation is that the system merely declines more difficult cases.

1. Ask an independent author to prepare de-identified or constructed investigation families. Within a family keep the alert fixed and change one feature of the packet, such as missing disposition, expired record or conflicting origin. Keep all variants together across development and test partitions. Record whether each family is constructed or drawn from practice.
2. Before system scoring, two blinded reviewers assign a route, cite evidence and record uncertainty. Preserve original labels, raw agreement, a disagreement matrix and the adjudicated label. Retain unresolved cases for a separate bounds analysis. Reviewers must not derive labels from the executable rule.
3. Compare alert-only, document-only and provenance-aware methods on the same packets. Remove provenance checking alone in an ablation. Fix thresholds on development families. A referral is a recommendation for professional review. A request for further evidence is an abstention for the binary referral analysis.
4. Estimate unsupported referrals divided by all referrals and decisive routes divided by all eligible packets. Compare absolute paired rate differences at a prespecified common coverage, resampling whole families for 95% intervals. Report missed required referrals, incorrect closure, reviewer burden and unresolved cases. A zero denominator is undefined. With no common coverage, publish the curves and withhold a ranking.
5. Vary the treatment of unresolved labels and remove each family in turn. A gain confined to constructed examples or obtained by missing necessary reviews would weaken the proposed contribution.

**Feasibility gate.** First obtain reviewer access and an ethics determination. Use a small development set to estimate disagreement and within-family correlation. Simulate independent family counts for a supervisor-agreed minimum improvement and missed-referral limit before sealing the test set. If real packets remain unavailable, limit the thesis claim to controlled routing behaviour. The original 5G archive is optional for this question.

## Lead 2 • Financial HMM model risk

**Working contribution.** Separate instability caused by data reconstruction from instability caused by statistical specification. The main outcome is the reproducibility of a risk classification. Forecast accuracy is a secondary test of whether that classification adds information.

**Prior evidence.** The original 857 weeks remain frozen. A separate research copy reportedly added 23 weeks through 11 December 2026. Those weeks have already been inspected operationally and are a bridge for checking reconstruction. Reserve a genuinely unseen period for confirmation. The earlier negative results make a null finding informative.

**Question and prediction.** Does changing training history produce more disagreement in high-risk flags than refitting the same specification with different seeds? An alternative explanation is that revised inputs or different market calendars create the apparent change.

1. Rebuild overlapping features from source observations without copying the stored prefix. Compare dates, adjusted prices, basket membership, missing sessions and weekly cutoffs. Log settlement warnings and distinguish holidays from missing bars. Check exact keys and documented numeric tolerances. Explain the 102-byte SHAP difference by comparing hashes, ordered schemas, row keys and values. SHAP describes the surrogate. Exclude explanation claims until reconciled.
2. Lock the original model definition and feature transformations. Proposed primary contrast after a common burn-in is expanding history versus a trailing 260-week window. At each Friday origin use only data then available. Fit scaling inside the window. Use filtered probabilities and record non-convergence. No full-series smoothing. Test gold and silver separately.
3. Order states by training-period conditional return variance. Define a flag when posterior mass on the highest-variance state exceeds 0.5. Report ties and near-indistinguishable states. Compare identical seed sets across windows. Keep state count fixed for the primary test. Vary state count, inputs and holiday policy separately as sensitivity analyses.
4. For each origin calculate mean disagreement across windows with matched seeds minus mean disagreement across distinct seeds within the reference window. Average over origins. The sampling unit is the week, with both metals retained together. Use a moving-block bootstrap and report sensitivity to 4, 8 and 13-week blocks. Report effective sample limitations. Seeds do not create extra independent weeks.
5. Compare next-week variance forecasts against rolling historical variance and EWMA, using the same forecast dates and positive variance floor. Score with log(v) + r²/v for variance forecast v and realised weekly return r. Keep forecast comparisons secondary. Use vintage-correct macro covariates only in a separate extension.
6. If excess disagreement is negligible relative to the agreed tolerance, reject the instability prediction for that setting. If disagreement rises without a forecast penalty, investigate whether state labels are economically interchangeable. Do not infer profitability.

**Feasibility gate.** Resolve feature parity before attributing effects to modelling. Set a materiality threshold with the supervisor and use historical development blocks to estimate the prospective horizon needed for precision. An independent analyst should regenerate a sample of features and scores from the dated inputs. A second machine running identical code checks portability only.

## Development study • Autonomous verification

**Question.** Does independent end-state checking reduce false completions at comparable coverage after interruption? The unit is a distinct task with a predeclared expected effect. Treat retries as attempts within that task.

Compare worker self-report, deterministic checks and an independently written oracle on the same sealed tasks. Include clean runs, interrupted writes, lost acknowledgement after a successful write and duplicate delivery. Use disposable workspaces. Compare final state, effect count and recovery time against the external expectation. Hold tool permissions, elapsed time and compute budgets constant. Record model version, tokens, CPU seconds, retries and human interventions.

Report false accepts per accepted task, false rejects, coverage, duplicates and latency by failure family. Pair outcomes by task and resample families. A lower error rate bought solely through abstention does not establish improvement. A duplicate committed effect fails the recovery criterion even when the final file looks correct.

**Promotion gate.** Reconcile the repeated watchdog package, demonstrate two distinct successive accepted assignments on each machine and audit interruption recovery independently. Until then use offline replay and retain the synthetic-study label.

## Programme decisions before confirmation

- **Weeks 1–4** — independently screen the closest studies, extract conflicting findings and identify a comparator that could defeat each proposed contribution. Narrow the novelty claim if prior work already answers the question.
- **Weeks 5–8** — confirm lawful access and retention, agree ethics and conflicts, pilot development data only, estimate precision, freeze thresholds and publish a dated protocol with exclusions and deviations policy.
- **Weeks 9–12** — reproduce the pilot independently, report negative findings and decide whether to proceed, narrow or stop. Reserve the sealed test for the agreed design.

The remaining studies stay exploratory. Governance needs blinded document-audit comparisons on the 60 cases. FourC needs consented call and interruption measurements against an uninterrupted baseline. Cross-domain discovery needs unrelated source and target problems with equal-budget no-transfer controls. See the [study register](master-register.csv) for dependencies.

# PhD supervision brief

**Adrian Peter Russell-Bishop** · Applied AI, computational law and trustworthy systems

When does a model output justify a decision, and when should a reviewer ask for better evidence? Three studies examine that question at different levels. The first tests the connection between network evidence and a statutory question. The second examines whether financial regimes persist under changed assumptions. The third tests whether an agent actually completed a task.

I am seeking guidance on selecting **one** doctoral question, establishing its originality and agreeing an achievable first experiment. The existing results below come from the linked portfolio records. The hypotheses and comparisons are proposals for prospective evaluation.

## 5G security and computational law

[Current 5G research plan](assurance-resources/plan.md) · Use the Kaggle derivative for exploration. Prioritise independent investigation evidence. Official replication remains a separate objective.

[5G research proposal](assurance-resources/proposal.md) · [Synthetic experiment and results](assurance-resources/study.md) · [Run the demonstrator](assurance-resources/README.md)

[Statutory framework and worked example](assurance-resources/legal-framework.md) · [Regulation 6 and Code measures](assurance-resources/crosswalk.csv)

**Uncertainty-aware computational legal reasoning and independent evidence verification for 5G telecommunications security assurance**

*Interdisciplinary case study · preliminary real-data pilot and synthetic legal reasoning*

**Research question.** Does recording origin, freshness and applicability improve agreement with independent reviewers about whether a 5G alert warrants investigation or needs more evidence?

**Existing result.** The [5G pilot](hybrid-legal-ai-5g.md) reports 72.97% accuracy for the locked random forest and 51.07% in a separate signature-group stress test. The grouping used labels. This difference motivates a controlled replication and cannot isolate the effect of capture overlap. Neither result measures the accuracy of legal conclusions.

**Example.** Two alerts have the same model score. One includes an investigation record and disposition. The other contains only the alert. For Regulation 6(2)(b), the [synthetic cases](assurance-resources/cases.csv) route the first to human review and request more evidence for the second. The [worksheet](assurance-resources/evidence.csv) documents the proposed evidence behind that distinction.

**Proposed test.** Compare score-only, document-only and provenance-aware review on the same unseen scenarios. Independently vary missing, stale and contradictory evidence. Two reviewers with relevant legal and technical expertise would label cases blind to system outputs, record disagreements and adjudicate before scoring. Test whether unsupported referrals fall at comparable coverage. Report paired differences, uncertainty and disagreement by scenario family. Keep the separate capture-disjoint ML evaluation conditional on admission of the official archive.

**Supervision needed.** Telecommunications security and computational law. Can the first study focus on investigation evidence under 6(2)(b), with provider scope fixed by the scenario? Agree the legal interpretation, review date and ethics route before involving reviewers. Use synthetic records until access to sanitised operational evidence is authorised.

[Full proposal](phd-candidate-5g-computational-law.md) · [Standards and sources](assurance-resources/sources.csv) · [Replication protocol](assurance-resources/protocol.md)

## Financial AI and model risk

**Reliability, regime stability and model-risk sensitivity in walk-forward financial Hidden Markov Models**

*Established empirical foundation · completed MSc research, prospective doctoral extension*

**Research question.** How stable are gold and silver market regimes inferred by a Hidden Markov Model when the training window, state count and feature assumptions change?

**Existing result.** The [MSc evidence summary](financial-model-risk.md) records 857 weekly observations, baseline comparisons, negative findings and a clean replay of principal outputs. A later 102-byte snapshot discrepancy still needs reconciliation. SHAP explains a surrogate classifier trained on inferred states. It cannot establish why the underlying HMM changed state.

**Proposed test.** Freeze a separate, lawfully sourced post-MSc sample and specify a simple rolling-volatility baseline. At each walk-forward origin fit on past observations only. Compare a locked reference HMM with one change at a time to the training window, features or number of states. Use filtered state estimates available at the decision date. Repeat across seeds.

**Hypothesis and analysis.** If specification choices materially change inferred regimes, agreement between specifications should fall below agreement across seeds within the same specification. Use adjusted Rand agreement on common held-out weeks to avoid arbitrary state labels. Report uncertainty using contiguous time blocks and sensitivity to block length. Compare decision turnover and cost sensitivity separately. Retain null findings and preserve the MSc archive unchanged.

**Supervision needed.** Time-series statistics and model risk. Agree what constitutes material instability, how many independent periods the available history supports and how the new comparison extends existing regime-stability research.

[Full proposal](phd-candidate-financial-model-risk.md) · [Quantitative case study](../case-studies/quantitative-intelligence.md)

## Autonomous AI verification

**Evidence-based verification and calibrated abstention for autonomous AI task completion under uncertain and degraded evidence**

*Emerging study · controlled fixtures and partial engineering evidence*

**Research question.** Can independently checking task outcomes reduce false completion claims while retaining enough decisions to be useful?

**Existing result.** In the [48-case synthetic comparison](phd-candidate-autonomous-verification.md), return-code checks produced 24 false completions and quorum checks produced 18. Independent verification with abstention recorded zero false completions, 30 abstentions and six false rejections. The abstentions explain why the error count alone is inadequate. The separate 40-case report is a different evaluation.

**Proposed test.** Have an independent author seal task outcomes before execution. Replay the same tasks under process exit, stale evidence, interrupted writes and restart. Compare return-code, quorum and independent verification under equal budgets. Check the final artefact separately from the worker report. Keep recovery experiments isolated from operational services.

**Hypothesis and analysis.** At matched decision coverage, independent checks should reduce false completions. Report false completions per accepted completion, false rejections, abstentions and decisions per task. Mark undefined rates explicitly. Compare paired outcomes by task family and record recovery time, duplicate effects and compute cost. If methods cannot reach comparable coverage, show the trade-off without claiming superiority.

**Supervision needed.** Software verification and dependable distributed systems. Agree a minimum useful coverage before opening the test cases. Sustained two-machine recovery still requires independent acceptance. Restrict the first experiment to offline replay if that dependency remains open.

[Full proposal](phd-candidate-autonomous-verification.md) · [Engineering evidence](../case-studies/ai-operating-system.md)

## First twelve weeks proposed for the selected study

| Period | Output for review |
|---|---|
| Weeks 1–4 | Review the closest published methods, record inclusion criteria and identify a result that would rule out the proposed contribution. |
| Weeks 5–8 | Confirm data rights, ethics and independent review capacity. Freeze the comparator, unit of analysis, exclusion rules and primary outcome. |
| Weeks 9–12 | Run a small feasibility study using development cases only. Deliver a versioned protocol, reproducibility log and a decision to proceed, narrow or stop. |

[All six proposals and supporting laboratories](index.md#supervisors) · [Portfolio homepage](../README.md)

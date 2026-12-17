# Research proposal for supervision

**Uncertainty-aware computational legal reasoning and independent evidence verification for 5G telecommunications security assurance**

Adrian Peter Russell-Bishop · Proposed doctoral study · UK telecommunications security

## Problem and contribution to investigate

A network classifier estimates something about observed traffic. A regulator asking whether the provider investigated an anomaly needs a different kind of evidence. The [methods note](study.md) shows why the first answer cannot determine the second. The candidate contribution is a reproducible method for separating signal uncertainty, evidential sufficiency and legal applicability while preserving the reason a reviewer withheld a finding. Its originality remains to be tested against existing work.

## Questions and hypotheses

1. At comparable referral coverage, does explicit provenance and scope checking reduce unsupported referrals relative to a document checklist? The primary hypothesis predicts a lower proportion among referrals. Poorer coverage or no difference would weaken the case for adoption.
2. Which errors recur when source age, conflicting records and provider context change independently? Remove each check separately and count changes in incorrect referrals and unnecessary deferrals.
3. How sensitive is the upstream anomaly score to capture overlap? Compare the locked classifier on random and capture-disjoint partitions only if the [official data](https://etsin.fairdata.fi/dataset/9d13ef28-2ca7-44b0-9950-225359afac65/data) support those partitions. This is a separate endpoint.

## Protocol to agree before collecting outcomes

**Review.** Search IEEE Xplore, ACM Digital Library, OpenAlex and specialist legal databases using combinations of “evidence provenance”, “rules as code”, “telecommunications security”, “selective prediction” and “regulatory assurance”. Record queries, dates, screening decisions and duplicate identifiers. Include studies with explicit decision targets or evaluated legal representations. Extract baselines, jurisdiction, reference standard, abstention, replication access and limitations. Follow citations in both directions. Use the [starting references](study.md) as seeds. No systematic search is claimed yet.

**Sampling.** Begin with 6(2)(b). Have a separate author construct scenario families covering scope, exemptions, date boundaries, source quality and contradictions. Match packets within each family on alert features. Split by family before tuning. Reserve all current examples for development. Use a feasibility pilot to estimate discordant-pair frequency and within-family dependence, then set sample size against an agreed minimum useful risk reduction before opening the held-out set.

**Reference decisions.** Obtain institutional ethics determination before recruiting participants. Two appropriately qualified reviewers independently label readiness, reasons and ambiguity without system outputs. Record agreement and unresolved disagreements. Adjudicate with a third reviewer using the dated source text. Report indeterminate cases separately and run a sensitivity analysis counting them both ways.

**Comparison.** Freeze inputs, rule versions, comparators and code hashes. Apply score-only, document-only and contextual checks to the same packets. Select thresholds on development data. Compare unsupported referrals per referral, coverage and missed ready packets. Use paired bootstrap intervals resampling whole families. Where denominators vanish, report undefined. Where coverage does not overlap, report the trade-off and refrain from a matched claim. Record reviewer effort and errors by provider scope. Preserve adverse results.

**Governance.** Start with invented records. Keep restricted standards and identifiable data off GitHub. Before any provider work, document access rights, purpose, minimisation, lawful basis, retention, deletion, withdrawal conditions and institutional approval. Keep raw evidence in approved restricted storage. Publish sanitised protocols and derived summaries only after review. Separate urgent operational escalation from research decisions.

## Three-year plan

| Period | Deliverable | Decision to continue |
|---|---|---|
| Months 1–3 | Closest-work matrix, legal review and feasibility check | Narrow or stop if the contribution is already established |
| Months 4–12 | Independently authored pilot, ethics decision, locked design | Proceed when reviewers and outcomes are defined |
| Months 13–24 | Paired study, sensitivity analysis and methods paper | Restrict ML claims if capture provenance remains unresolved |
| Months 25–36 | External replication, thesis and limitations paper | Report disagreement and failed replication alongside positive findings |

## Supervision requested

I seek joint supervision in computational law and security ML. The first decision is whether investigation evidence alone provides a sufficient thesis boundary. The second is whether an independent legal panel and a suitable dataset are feasible. Without provider data the study can evaluate controlled decision behaviour, with external validity left open.

[Execution register](progress.md) · [Earlier proposal and research context](../phd-candidate-5g-computational-law.md)

# 5G computational law • research decisions and work order

17 December 2026 · This plan governs the next study. Earlier results remain historical evidence. The question is whether a reviewer has enough evidence to assess an investigation under Regulation 6(2)(b).

**Decision 1 — proceed with the existing Kaggle Combined.csv.** Use it for exploratory flow classification, feature sensitivity and reproducibility checks. Retain its derivative label. The original authors list a combined export in [Table XIII](https://doi.org/10.1109/IEEEDATA.2025.3592888). The same filename and similar aggregate counts cannot establish identical columns, ordering or capture provenance. Do not spend another cycle searching for the original unless a proposed claim requires it.

**Decision 2 — obtain a reference independent of the current rules.** Start with a single question. Given a dated evidence packet, could a qualified reviewer assess the investigation, what is missing and why? This is distinct from deciding compliance. A flow label cannot supply that answer. Keep the two workstreams separate until both have evidence.

## Work in order

| Order | Action and evidence needed to move on | State |
|---|---|---|
| 1 | Reuse the existing derivative. Recover its prior manifest, split IDs, preprocessing configuration, class counts and hash from the original experiment. Compare with the current local file before calling any run a reproduction. | Accepted for exploration. Local identity check pending. |
| 2 | Screen external sources for the exact provision, date, facts available at decision time and a reasoned, independently assigned outcome. Keep excluded sources with reasons in the [screening record](screening.md). | Two Ofcom publications screened. Neither supplies the target answer. |
| 3 | Obtain supervisor agreement on the [independent review protocol](independent-review.md), ethics route and qualified reviewers. Ask a separate author to build new packet families. | Protocol and blank form ready. No independent labels received. |
| 4 | Freeze the question, packet versions, exclusions, comparators, denominators, thresholds and analysis before releasing held-out outcomes. Register hashes and access boundaries. | Pending feasibility and reviewer agreement. |
| 5 | Run paired evaluation and independent replay. Report raw disagreements and unknowns alongside uncertainty. | Blocked on independent evidence. |
| 6 | Seek the fields-preserved release for documented chronology, capture-disjoint testing or official replication only. Verify those fields actually exist. | Conditional. No dependency for steps 1–4. |

## First local run

Use the existing experiment directory on AIOS. Search existing receipts first. Run the following read-only inventory from this directory with the path to the existing CSV. Keep the output private and compare with the historical receipt. AUT can separately repeat the inventory on an authorised copy. Matching receipts demonstrate file identity only.

```sh
python3 inventory.py /path/to/Combined.csv
```

If the source receipt cannot be recovered, preserve the current digest as a new baseline and explicitly label it. If the file differs, keep both versions separate. Never substitute a fresh download for the historical input. Retain Seq and Offset outside the primary feature set. Check for target-derived columns, repeated signatures and preprocessing leakage before fitting. Record overlap by split. Use no labels in the grouping key. Do not infer time from row order.

## Stop rules

- Do not increase case counts with examples written to fit the current program. Keep existing fixtures as regression tests.
- Do not count another machine running the same assertions as independent adjudication.
- If direct decisions are unavailable, document that gap and proceed with blinded independent packet review after approval. Do not substitute unrelated enforcement findings.
- Defer additional model families, broad regulatory expansion and further dashboards until tied to a specific research decision. Preserve negative results.
- Update this record only when a source, decision, blocker or measured result changes. Report the exact evidence and next dependency.

[Screened sources](screening.md) · [Reviewer instructions](independent-review.md) · [Existing experimental protocol](protocol.md)

## 21 December 2026 — Conditional regulatory transfer scope (owner decision)

The research object is a reusable, uncertainty-aware computational regulatory assurance method, not an endpoint limited to Regulation 6(2)(b). Retain 6(2)(b) as the primary experiment and the existing exclusions (including Regulation 6(4) from the current pilot). Do not dilute the primary inference or treat preparation of a wider rule catalogue as validation. The [official instrument contents](https://www.legislation.gov.uk/uksi/2022/933/contents) and [Regulation 6](https://www.legislation.gov.uk/uksi/2022/933/regulation/6) were checked 21 December; resource SI933 is already in the [acquisition register](../resources/register.csv). No new retained copy, acquisition tick, independent legal interpretation, or experiment is claimed.

| Conditional priority | Provision and application | Evidence and evaluation required |
|---|---|---|
| Core | 6(1), 6(2)(a), 6(2)(b), 6(3): monitoring, analysis, investigation and associated records | Existing primary protocol; independent investigation-sufficiency labels, verifiable provenance, matched-coverage same-information comparator. Extend other paragraphs only with their own applicability and evidence definitions. |
| Transfer test 1 | [9: preparing for remediation and recovery](https://www.legislation.gov.uk/uksi/2022/933/regulation/9) | Link existing AV-01/AUT recovery outputs to a separately scoped evidence question; tests of software recovery are not statutory compliance evidence. Require versioned recovery obligations, applicable provider facts, independently adjudicated expected outcomes and realistic failure/abstention analysis. |
| Transfer test 2 | [10: governance](https://www.legislation.gov.uk/uksi/2022/933/regulation/10) and 11: reviews | Reuse GA-01/AV-01 evidence methods, not author-provided labels; independently review governance and risk-review evidence against exact provision and version with a transparent baseline. |
| Further conditional opportunities | 3–5: architecture, data/functions and monitoring tools; 7: supply chain; 8: unauthorised access; 12: patches/updates; 13: competency; 14: testing; 15: assistance | Screen only when a concrete transfer question, adequate lawful evidence and qualified review are available. Keep provider applicability, Regulation 2 definitions and Regulation 16 exemption explicit. |

**Transfer hypothesis (not outcome):** a common evidence/provenance, uncertainty and human-review interface can be reused across materially different obligations while preserving independent reference-outcome validity. Freeze the core method, specify a new legal mapping rather than relabel original cases, compare with a transparent provision-specific rule on equal information and matched useful coverage, and report adaptation effort, errors, abstentions, uncertainty and negative transfer. Reject a generalisability claim if any gain depends on extra information, definition drift, circular labels or unjustified cross-provision pooling. Qualified legal review and any ethics/access determination must precede independent validation. Link to [doctoral design](../doctoral-design.md); the selected AV-01 research contributes verification methods but does not certify telecom compliance. Do not start additional projects or local jobs, expand this experimental scope before the primary gate is addressed, or treat the possible extensions as completed research.

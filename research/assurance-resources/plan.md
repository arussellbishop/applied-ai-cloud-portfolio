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

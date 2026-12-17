# Execution register • 17 December 2026

[Current 5G research plan](plan.md) · Use the Kaggle derivative for exploration. Prioritise independent investigation evidence. Official replication remains a separate objective.

| Stage | Evidence or acceptance criterion | State |
|---|---|---|
| 1. Legal scope | [Index](regulations.csv), [review questions](review-prompts.csv) and [selected Code links](crosswalk.csv) | All 16 regulations and Schedule have prompts. Only Regulation 6 has a detailed worksheet. |
| 2. Reproducible example | [Ten packets](reference.json) and one-command replay | Run locally on synthetic inputs |
| 3. Verification | [Tests](test_experiment.py), [scope checks](test_legal_review.py) and [Z3 comparison](formal.py) | Local run passed including the deliberate mutation |
| 4. Supervisor materials | [Proposal](proposal.md) and [draft methods note](study.md) | Ready for review |
| 5. Independent reproduction | Second environment records commit, versions, digests and actual outputs | Pending. No AIOS or AUT run claimed |
| 6. Research validation | Dated legal review, independent cases, ethics determination and adjudication | Pending external input |
| 7. Real-data replication | [Admission protocol](protocol.md) and capture identifiers | Official files and rights to be checked |

## Replication record

Use a clean checkout at a recorded commit. Record the OS, Python and Z3 versions. Run the command in the [README](README.md) with the formal option. Save stdout, stderr, exit status and the digest of reference.json separately. Reject mismatched inputs. Compare independently obtained outputs with the reference before any update. Report discrepancies without overwriting the original.

A second computer repeating the same fixtures tests portability. Independent adjudication needs separately authored cases and reviewers. Neither result is a substitute for the other.

## Remaining engineering

Reconcile the existing private OPA rules with the public schema before claiming equivalence. Verify ISO mappings with authorised access. Refresh dated legal sources before extending the snapshot. Record any new case authority with its court, date, pinpoint paragraphs and applicability analysis. Keep other regulations at worksheet level until their exceptions and scenarios have been reviewed.

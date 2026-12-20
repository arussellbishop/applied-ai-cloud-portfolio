# Research publication CI handover — 20 December 2026

## Incident

On branch `portfolio-audit-staging`, the 19 December CI run rejected `research/next-project-requirements.csv` as `unreviewed-data-or-debug-artifact`. The CSV had been added by the research update without a matching entry in `scripts/reviewed_research.json`; publication validation correctly failed. The quality workflow then failed at its explicit IaC aggregate gate, while documentation and security validation were also prevented from reaching their later steps.

## Correction

- Verified the CSV header and strict-row shape.
- Recorded SHA-256: `19af4ea91000fabf6b3ba4ded7f7a58bde0e409cde78d9623844086a1cf1753f`.
- Added a controlled manifest checker and explicit reviewer-gated recorder.
- Added regression tests for missing, stale, unsafe and orphan manifest entries.
- Added the checker to the quality workflow before publication validation.
- No AWS account, cloud credentials, publication safeguards or research records were changed.

## Branch state

The staging branch is 91 commits ahead and 16 commits behind `main`. No merge, force update or overwrite was performed. This corrective commit is based directly on the current staging head.

## Verification

The commit is accepted only after the four existing workflow paths report success: documentation, quality/IaC, security and the workflow-invoked Terraform validation. AIOS/AUT persistent automation is unaffected; changes are repository validation scripts, manifest metadata, workflow checks and this handover only.

# Replication and review protocol

[Current 5G research plan](plan.md) · Use the Kaggle derivative for exploration. Prioritise independent investigation evidence. Official replication remains a separate objective.

## Current input

Use the existing Kaggle copy for exploratory work. A historical replay requires the matching receipt. Do not hold up the independent evidence study for an archive download.

## Official replication only

Start with the [Fairdata file listing](https://etsin.fairdata.fi/dataset/9d13ef28-2ca7-44b0-9950-225359afac65/data) and [dataset DOI](https://doi.org/10.23729/e80ac9df-d9fb-47e7-8d0d-01384a415361). Compare the record with the [data paper](https://doi.org/10.1109/IEEEDATA.2025.3592888). Record the release identifier, licence, attribution, retrieval time in UTC, filenames, bytes and SHA-256 per file. Verify any publisher checksums separately. A local digest identifies a copy but cannot establish origin alone.

| Input | Evidence available | Gate before use |
|---|---|---|
| Kaggle Combined.csv | Earlier derivative pilot with 1,215,890 rows and 52 columns | Match the frozen manifest and header before rerunning. Restrict to derivative claims. |
| Official 5G-NIDD | Catalogue record only in this pack | Obtain authorised files, confirm schema, capture boundaries, time semantics, labels and rights. |
| Synthetic cases | Included in this directory | Limit conclusions to deterministic routing behaviour. |

Compare feature names, units, missingness, label counts, duplicates and transformations. Keep both inputs separate. Stop temporal evaluation if chronology cannot be established. Stop session claims if sessions cannot be independently separated.

## Two proposed experiments

**H1.** Removing capture overlap reduces apparent generalisation. Compare the locked random-forest pipeline under random and disjoint capture splits on the same eligible population. Freeze seeds, features and split identifiers before scoring. Exclude Seq and Offset, fit preprocessing on training only, calibrate on a separate partition and report overlap counts. Report balanced accuracy, class recall, Brier score and uncertainty from resampling independent captures where sufficient captures exist. The earlier label-informed grouping remains exploratory.

**H2.** Requiring contextual evidence reduces unsupported referrals at a cost in coverage. Use independently authored synthetic cases including matched pairs with identical scores and different evidence. Two reviewers label readiness blind to model output and resolve disagreements before unsealing predictions. Compare score-only referral against context-gated referral at predeclared thresholds. Report unsupported referrals per referral, referrals per case, missed reviewable cases and raw denominators. Mark zero denominators undefined. Report adverse and null results. The included fixtures are development examples and must stay out of this evaluation.

## Work for the six programmes

| Programme | Independent check | Deliverable |
|---|---|---|
| Autonomous verification | Remove one required artefact and repeat | False completion count and coverage |
| Cross-domain discovery | Transfer the evidence rule to a second domain and document failed assumptions | Paired cases with independent labels |
| Hybrid legal AI | Review each row against dated law and provider context | Versioned adjudication log |
| FourC voice | Replay a synthetic interruption and check duplicate handling | Recovery timeline with physical acceptance separate |
| AI governance | Trace one drift finding through remediation and retest | Linked audit record |
| Financial model risk | Freeze a lawful post-MSc time window and compare with a naive baseline | Walk-forward scores with no changes to MSc evidence |

Suggested division of labour. AIOS prepares manifests and runs experiments. AUT independently recomputes digests and checks outputs against frozen expectations. Record commit, environment, input hashes, command, exit status and reviewer. These assignments await local scheduling.

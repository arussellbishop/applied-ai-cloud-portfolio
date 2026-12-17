# When can a 5G alert support a regulatory assessment?

[Current 5G research plan](plan.md) · Use the Kaggle derivative for exploration. Prioritise independent investigation evidence. Official replication remains a separate objective.

[Draft paper and results](study.md) · [PhD proposal](proposal.md) · [Work completed and remaining](progress.md) · [Review prompts for the whole instrument](review-prompts.csv)

## Reproduce the experiment

From the repository root, run `sh research/assurance-resources/run.sh` with Python 3.10+ and a POSIX shell. Add `--formal` for the Z3 comparison on Linux with libz3 installed. No data download is needed. Use a clean checkout with LF line endings for byte-level verification.

Try changing just the evidence or the event context. These examples all use invented inputs.

```sh
python3 research/assurance-resources/demo.py --alert-only
python3 research/assurance-resources/demo.py
python3 research/assurance-resources/demo.py --quality conflict
python3 research/assurance-resources/demo.py --low-score --tier 3
```

A flow classifier flags an anomaly. The reviewer still needs to know which function was involved, whether the provider falls within scope and what happened after the alert. For 6(2)(b), an investigation record and its disposition help answer that last question. A probability alone cannot.

## Legal framework and scope checks

[Trace the legal reasoning](legal-framework.md) · [16 regulations and Schedule](regulations.csv) · [Regulation 6 to Code v1.1](crosswalk.csv) · [Example review records](review-record.csv)

Run from the repository root with Python 3.10 or later.

```sh
cd research/assurance-resources
python3 check.py
python3 legal_review.py
python3 -m unittest -v test_legal_review
```

The original worksheet checks field presence. The second script adds event-date, provider, micro-entity and Code tier checks. It accepts synthetic scope and quality labels as inputs. It cannot verify the underlying facts. The two outputs keep evidence readiness separate from Code context. Dates outside the research snapshot require a new legal review.

## Materials for review • 16 December 2026

1. Open the [source register](sources.csv) for legislation, guidance, standards metadata and research references. Record the version in force on the event date before using a rule.
2. Use the [Regulation 6 worksheet](evidence.csv) to identify evidence and challenge each inference with a counterexample. The ten rows are original research prompts. Paragraph 4 is a proposed equipment check beyond the existing paragraphs 1–3 demonstrator.
3. Run `python3 research/assurance-resources/check.py` from the repository root. The [synthetic examples](cases.csv) distinguish missing, stale, conflicting and untrusted material. No network or additional packages are required.
4. Follow the [replication protocol](protocol.md) before comparing the derivative and official data.

Scope “either” means network or service provider. Reviewers must separately establish public network or service status, function or supplied-equipment scope, dates and any exceptions. For paragraphs 1 and 2 document appropriateness and proportionality. Fields represent proposed evidence types. Presence alone establishes neither quality nor legal sufficiency.

## How the governance evidence connects

For a model-generated alert record the model version, source digest, threshold and reviewer. Link the alert to an investigation and retain the decision rationale. If a threshold change obscures cases, record a finding, assign an owner and retest. Reuse the structure of the [ISO 42001 evidence graph](../../projects/iso42001-aims/evidence/evidence-register.csv) and [risk register](../../projects/iso42001-aims/risk/ai-risk-register.csv). The education example remains synthetic and supplies no telecom facts.

The comparison column proposes topics for review. It makes no clause equivalence or certification claim. Check editions, amendments and licensed text through the [existing verification register](../../projects/iso42001-aims/references/licensed-standard-verification-register.csv) before making clause-level mappings. Keep restricted text, identifiable logs and raw datasets outside Git. Use the [5G pilot](../hybrid-legal-ai-5g.md) for reported results and the [research index](../index.md) for programme status.

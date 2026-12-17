# Hybrid Legal AI - 5G Cybersecurity and Computational Law

[Current 5G research plan](assurance-resources/plan.md) · Use the Kaggle derivative for exploration. Prioritise independent investigation evidence. Official replication remains a separate objective.

[5G research proposal](assurance-resources/proposal.md) · [Synthetic experiment and results](assurance-resources/study.md) · [Run the demonstrator](assurance-resources/README.md)

[Statutory framework and worked example](assurance-resources/legal-framework.md) · [Regulation 6 and Code measures](assurance-resources/crosswalk.csv)

[Regulation 6 evidence worksheet, ISO references and offline tests](assurance-resources/README.md) · [Replication protocol for six research programmes](assurance-resources/protocol.md)

**Status:** PRELIMINARY REAL-DATA DERIVATIVE PILOT EVALUATED WITH LIMITATIONS;
OFFICIAL
FIELDS-PRESERVED REPLICATION PENDING. **Evidence:** RF/Bayesian/formal-legal
prototype, eight local synthetic tests executed and passed, 5G-NIDD metadata
and checksums, Phase 4 controlled ablations, five Regulation 6 evidence
scenarios and RuleScan's reproduced 35/35 upstream test result. **Limit:** the available Kaggle copy is not
proven equivalent to the official fields-preserved archive; no provider
compliance, temporal, session-independent or real-time result is claimed.

The Electronic Communications (Security Measures) Regulations 2022 (SI
2022/933), Regulation 6 demonstrator now preserves traceable source references,
applicability uncertainty, evidence freshness, contradiction handling and
professional escalation across seven passing local cases. Outputs are
technical evidence assessments, not automated legal conclusions.

The selected real-data source is 5G-NIDD, Siriwardhana et al., *IEEE Data
Descriptions* (2025), DOI `10.1109/IEEEDATA.2025.3592888`, CC BY 4.0. Acquisition
of the official fields-preserved archive remains pending through the Fairdata/
Etsin route; the Kaggle derivative is retained separately.

A provenance-labelled Kaggle `Combined.csv` derivative was integrity checked
and used for bounded real-data experiments. Historical RF accuracy was 0.997533
under a stratified random split and 0.985827 under a row-order split; these
results included `Seq` and are retained as method-limited historical evidence.
The current locked preliminary RF reference is 0.7297 accuracy and 0.6958
balanced accuracy, excluding `Seq` and `Offset` with training-only
preprocessing. It is not independently validated real-world performance.

A subsequent controlled CPU experiment used fixed train/calibration/evaluation
partitions. Base RF accuracy was 0.734553; Decision Tree accuracy was 0.765046.
Adding `Seq` raised RF accuracy to 0.997738 and adding `Offset` raised it to
0.947692. A signature-group stress split produced 0.510688 accuracy and
0.506784 balanced accuracy; the grouping included labels and is not session
independence. Raw/isotonic Brier scores were 0.179269/0.148052. Calibration
and abstention remain exploratory and distribution-specific.

The bounded formal layer uses explicit true/false/unknown facts, contradiction
and staleness handling, deontic labels, RDF provenance, a LegalRuleML-shaped
fragment and Z3 consistency checks. It agrees with the existing Python rules
demonstrator across seven controlled scenarios: sufficient evidence, missing
evidence, contradiction, stale evidence, uncertain applicability, inadequate
monitoring and anomalous activity. For the real dataset, provider identity,
public-network scope and security-critical-function applicability are unknown,
so the formal result is `UNCERTAIN_APPLICABILITY`; classifier output remains
technical evidence for investigation only. No legal validation, provider-level
validation or established doctoral originality is claimed. The proposed
research direction is: how can uncertainty-aware computational legal reasoning
and independent evidence verification improve the reliability of regulatory
assurance for 5G telecommunications security?

Third-party attribution: RuleScan is referenced as an unmodified GPLv3
research dependency; no upstream source or policy files are redistributed in
this page. The 5G-NIDD paper and metadata are cited by DOI under CC BY 4.0;
raw dataset files are not published.

## What this project is, and what it is not

This is a computational-law and security-assurance research demonstrator. It
does not apply the Regulations to a real telecommunications provider, issue a
legal opinion, certify compliance, report a statutory breach or claim that a
PBX laboratory is equivalent to a national 5G network. The legislation is
real, but the regulatory scenarios are controlled research cases and the
available 5G observations are from a provenance-labelled derivative dataset.
The PBX and communications laboratory provide an additional controlled
technical test environment for secure communications and evidence handling.

## Limitations and practical routes to overcome them

| Limitation or objection | Why it matters | Practical research solution |
|---|---|---|
| Kaggle derivative is not proven equivalent to the official fields-preserved archive | Results cannot be described as official-dataset replication | Retain the current pilot as derivative-data evidence; later obtain the official archive or document a reproducible equivalence comparison if access becomes available |
| No validated timestamps, sessions or capture identifiers | Temporal, session-independent and carrier-scale claims would be unsupported | Restrict current claims to row/duplicate-aware experiments; use a validated sequence-bearing dataset in a later study |
| Provider applicability and security-critical-function scope are unknown | A flow label cannot establish that Regulation 6 applies to a particular entity or function | Keep the output `UNCERTAIN_APPLICABILITY`; add a provider/equipment inventory fixture when a supervisor or partner can supply an authorised scenario |
| Synthetic regulatory cases are not legal validation | Passing rules tests shows implementation consistency, not that the interpretation is legally correct | Preserve source citations, formalise assumptions, and obtain qualified legal/telecommunications review at the proposal or ethics-approved validation stage |
| PBX evidence is controlled laboratory evidence | It demonstrates mechanisms and evidence handling, not public-network regulatory conformity | Use it as a reproducible testbed and explicitly label the boundary between lab evidence and provider evidence |
| ML attack classification is not regulatory compliance | A detected attack does not prove a statutory breach, and a missed attack does not prove compliance | Maintain separate technical, evidence-sufficiency and regulatory-review states with professional escalation |
| Calibration and abstention are distribution-specific | Confidence values may not transfer to another network or attack distribution | Report calibration only on locked evaluation data and test transfer under separately defined distributions |
| Regulation 6 formalisation is researcher-created | The encoding is an interpretation, not the statute itself | Preserve the exact statutory source, version, assumptions, exceptions and review status beside every formal rule |
| Doctoral originality is not yet established | A working demonstrator and passing tests do not prove new knowledge | Complete the literature challenge and compare the proposed method against credible assurance and computational-law baselines |

These are bounded validity conditions, not reasons to abandon the project. They
define the claims that are currently supported and the experiments or review
needed to extend them.

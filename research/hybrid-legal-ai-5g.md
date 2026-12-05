# Hybrid Legal AI - 5G Cybersecurity and Computational Law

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

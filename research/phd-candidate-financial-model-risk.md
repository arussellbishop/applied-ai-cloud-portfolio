# Doctoral candidate proposal: financial HMM model-risk reliability

**21 December 2026 — Conditional interpretation-aware assurance transfer.** [Cross-project design](interpretation-aware-regulatory-assurance.md). Investigate whether an independently verified numerical HMM output, statistical model risk, evidence uncertainty and defensible regulatory disagreement can be distinguished in financial assurance. Do not change frozen MSc evidence, existing FM-01 fresh-data requirement or priorities; any Guernsey regulatory study requires independently admitted legal sources, qualified review and a separate protocol.

[Doctoral research designs for supervision](doctoral-design.md) · [Recent literature and first comparisons](resources/review-method.md)

**Status:** potential empirical doctoral candidate; strongest completed MSc
research foundation; supervisor selection required.

## Proposed title

**Reliability, regime stability and model-risk sensitivity in walk-forward
financial Hidden Markov Models**

## Research question

How sensitive are financial HMM regime classifications and decision-support
outputs to temporal drift, feature assumptions, state specification and
evaluation choices under locked out-of-sample testing?

## Existing work

- Awarded MSc gold and silver HMM research.
- 857 weekly observations with frozen data provenance.
- No-lookahead walk-forward evaluation.
- Baseline comparisons and negative findings.
- Clean replay of principal metrics and SHAP surrogate outputs.
- Isolated post-MSc runner that protects the submitted MSc evidence.

The MSc work is concluded and preserved. It does not claim profitability or
doctoral originality. The SHAP explanation is a surrogate explanation of HMM
state assignments, not direct HMM interpretability.

## Potential contribution

A locked model-risk reliability protocol showing when apparent regime-model
performance is unstable under reasonable changes in data, features, state
count, costs and temporal evaluation. The contribution would be empirical and
methodological, not a claim of profitable trading.

## Proposed method

Freeze a post-MSc dataset snapshot, feature set, state counts, seeds, costs and
decision rules. Run rolling-origin evaluation against simple statistical and
machine-learning baselines. Report calibration, stability, regime persistence,
drawdown, turnover, cost drag and sensitivity. Keep all new outputs separate
from the assessed MSc submission.

## Supervision and boundaries

This project could use technical supervision in quantitative finance,
statistics and machine learning. No human participants or ethics approval is
required for the planned historical-data analysis, subject to lawful data and
licensing.

## Main gap-closure work

- Resolve the later SHAP snapshot schema mismatch without altering MSc files.
- Run the isolated post-MSc replication on a lawful updated data snapshot.
- Freeze the new evaluation before fitting.
- Compare stability and sensitivity against competing models.
- Establish whether the result is sufficiently distinct and original beyond the
  submitted MSc research.


## 2026-12-10 — FM-01: locked post-MSc model-risk sensitivity protocol (proposed)

### Contemporary competing research (source records checked 2026-12-10)

- Guo and Ma (2024), gold futures volatility, MS-MIDAS and jump variants, rolling forecasts: https://doi.org/10.16381/j.cnki.issn1003-207x.2021.0213 (journal).
- Shu, Yu and Mulvey (2024), statistical jump models versus HMM and passive exposure under costs and delays: https://doi.org/10.1057/s41260-024-00376-x (journal citation in author manuscript; publisher full text not checked).
- Ding, Kambouroudis and McMillan (2025), AR/HAR volatility forecasts versus smooth and Markov transitions: https://doi.org/10.1016/j.iref.2025.104171 (journal, university repository).
- Data Driven Investment Strategies Using Bayesian Inference in Regime-Switching Models (2025), Gaussian HMM, smoothing and false-switch/cost tradeoffs: https://doi.org/10.1002/asmb.70058 (journal).
- Grube Martín-Lunas, Lazcano and Sandubete (2026), weekly walk-forward HMM and CVaR allocation with turnover constraints: https://doi.org/10.3390/economies14070268 (journal).
- Financial Resilience Under a Major Gold-Price Regime Shift (2026), chronological gold futures benchmark comparison and negative incremental return-prediction findings: https://www.mdpi.com/2227-7390/14/20/3708 (journal).

These records establish that walk-forward regime estimation, cost sensitivity and benchmark comparisons are already studied. FM-01 tests a narrower candidate contribution: whether a prespecified perturbation audit detects unstable risk forecasts and decision outputs across plausible specifications, including negative results, with independent leakage and reproducibility checks. Originality is unresolved; this is not a systematic review or a reproduction of the cited papers.

### Data and locked evaluation

Keep the 857-observation MSc archive read-only; its reported replay is historical evidence, not new independent validation. Acquire lawful weekly gold and silver price histories with source, licence, retrieval date, currency, instrument, timezone, missing dates and SHA-256 manifest. Freeze a chronological cutoff strictly after the last MSc observation for the genuinely new test segment; historical overlap may train models but must not count as fresh test evidence. Require at least 104 fresh weekly observations for the primary inferential analysis; if unavailable, report a feasibility pilot only, without changing frequency or claiming independence. Freeze all choices before opening test outcomes. No redistribution without permission. Use no live trading or personal data; seek institutional ethics determination rather than assuming exemption.

At each origin t fit on observations available by t, with training-only transformations, causal trailing features and a minimum 260-week training window. Predict next-week log return and variance; execute hypothetical exposure only after the signal is available, with one-week lag as a stress condition. Never use smoothed state probabilities or full-series Viterbi labels as real-time signals. Record failed fits and do not select seeds by test performance.

### Models and mathematics

Let r_t = log(P_t/P_(t-1)), A_ij = P(S_t=j | S_(t-1)=i), and b_j(x_t) be the Gaussian emission density. Filter alpha_t(j) proportional to b_j(x_t) sum_i alpha_(t-1)(i) A_ij; normalise at every step. Predict state weights w = alpha_t A. For return emissions with means mu_j and variances v_j, predictive mean m = sum_j w_j mu_j and variance V = sum_j w_j (v_j + mu_j^2) - m^2. Use a positive variance floor fixed in training. Compare against zero-return/rolling variance, EWMA variance (lambda 0.94), and a causal rolling-volatility threshold regime baseline; add a statistical jump model and GARCH only after dependency and method validation, with identical data and forecast origins. Baselines must not receive less information than the HMM.

Primary loss QLIKE = log(V) + r_(t+1)^2/V (variance forecast for zero-mean return second moment; if using nonzero means use forecast second moment V+m^2 consistently). Secondary metrics: predictive negative log density, interval coverage and width, state switching frequency, turnover, maximum drawdown and hypothetical net return after costs. Real market latent states have no ground-truth labels; do not report state classification accuracy. For same-K comparisons align labels using training-only emission summaries; report adjusted Rand index on common test dates as a label-invariant stability diagnostic. For different K report forecast disagreement and switch frequency rather than forced label equivalence.

### Bounded sensitivity grid and inference

Reference: K=2, expanding window, return-only emissions, seed 11, refit every four weeks. One-factor perturbations: K=3/4; rolling 260/520 weeks where available; return plus causal 13-week volatility; seeds 23/47; weekly refit. This is nine configurations including reference, per asset; unavailable configurations are logged, not silently replaced. Evaluate cost scenarios 0/10/25 basis points per unit turnover and execution lag 0/1 additional weeks without refitting. Hypothetical exposure rule fixed before test: long or cash according to whether predicted mean is positive, no leverage; apply same rule to eligible mean forecasts, with passive exposure as decision benchmark. Report net return as diagnostic, not advice.

Primary comparison is paired weekly QLIKE difference between reference HMM and EWMA, separately by asset; use moving-block bootstrap (block length 8 weeks, 2000 resamples, seed 101), report intervals and Holm-adjusted tests across two assets. Sensitivity comparisons are descriptive, with block lengths 4 and 13 as robustness checks. Report median and worst perturbation loss relative to reference, forecast disagreement and failures; do not select the best test configuration. A synthetic two-state series with known transitions is a separate implementation check, not market evidence.

### Acceptance and local handoff

Provisional engineering gates: zero future-data accesses (prefix invariance test), zero writes to frozen MSc archive (hash before/after), complete manifest and forecast-origin ledger, independent recomputation of losses and costs within 1e-8 absolute tolerance, and explicit convergence/failure accounting. Scientific gate: report uncertainty and negative findings; no superiority claim unless prespecified paired comparisons support it. Flag instability when any feasible perturbation increases mean QLIKE by more than 10% of reference mean absolute per-origin QLIKE (descriptive threshold, not a validated standard). Report inadequate sample size and correlated assets as limitations.

After existing AiOS/AUT reliability acceptance and separate authorisation, inspect the existing isolated runner and SHAP schema mapping; never modify the MSc archive. First run only synthetic prefix-invariance, schema and scoring checks, with one CPU worker, 30-minute wall limit, no network, no new paid dependencies. Stop on failure; retain logs, configuration, input/output hashes and independent score-check output. Only after lawful fresh data and a locked manifest are available, schedule bounded per-asset batches using the same runner. SHAP remains a surrogate explanation of state assignments; validate feature order and schema independently before any interpretation. No experiments were executed in this pass.

Indicative work programme: months 1–6 literature/data and preregistration; 7–15 implementation and replication; 16–24 sensitivity and external validation; 25–36 synthesis and thesis. Supervisor expertise: econometrics, time-series ML and model risk. All dates, thresholds and design choices are proposals for review.


## 2026-12-10 — FM-01: independent leakage and scoring admission (proposed)

The existing 2024 statistical jump-model and 2025 AR/HAR comparisons above challenge the novelty of regime stability alone. Retain these as competing methods, not reproduced results. The narrower question is whether a locked perturbation audit exposes failures missed by ordinary walk-forward evaluation. No additional literature verification is claimed in this supplement.

### Independent development controls

Use a synthetic dated series and a separate reference scorer, not the production runner's own feature or scoring functions. Freeze the expected outcomes before running. Pair each defect with a clean control: (1) centered rolling feature versus trailing feature; (2) full-series scaling versus training-only scaling; (3) smoothed posterior versus filtered posterior; (4) same-close execution versus next eligible execution; (5) shuffled feature order versus explicit schema mapping; (6) missing forecast silently dropped versus recorded failure. Require all six defects detected and all six clean controls admitted. Prefix invariance compares forecasts at the same origin with and without an appended future suffix, using identical seed and training data. Include a future suffix with extreme values; a passing test is necessary but not sufficient to establish absence of leakage.

For independent scoring, use hand-computable fixtures: second moment q=2 and realised squared return y=1 gives QLIKE log(2)+0.5; q=1 and y=1 gives 1. Compare paired loss differences, not percentage changes in signed QLIKE, which depend on return units. The earlier 10% instability flag is exploratory only; additionally report absolute paired loss differences and their block-bootstrap intervals. For nonzero mean forecasts consistently use q=V+m^2 for the primary second-moment score. For a hypothetical exposure changing from zero to one, a 10 bp one-way turnover cost is 0.001 of pre-cost wealth; verify timing and units separately. Missing forecasts must be counted by method and origin; report common-origin comparisons and failure coverage separately, never silently impute success.

For same-K stability use training-only alignment where labels are needed; adjusted Rand index itself requires no alignment. Include a pure label-permutation control (ARI=1), and distinguish unstable state assignments from stable predictive distributions. Do not interpret latent states as observed market truth. Fresh-data cutoff and lawful licence remain hard gates for confirmatory replication.

### Bounded handoff and status

After existing reliability acceptance and separate authorisation, reuse the isolated FM-01 runner, one CPU worker, 30 minutes total, no network or new dependencies. First check read-only MSc archive hashes and workspace binding; then validate the independent scorer and six paired controls. Stop on first failed gate, retain receipts, schema and fixture hashes, and do not open fresh held-out data. Independent fixture authorship, scorer review and data availability remain outstanding. This is a proposed design, not executed or independently verified evidence; thresholds require supervisor review.

## 2026-12-15 — FM-01 sequential change detection comparator (proposed)

Trapani and Wang (2025), *Sequential Monitoring for Changes in GARCH(1,1) Models Without Assuming Stationarity*, peer-reviewed Journal of Time Series Analysis, first published 23 February 2025, https://doi.org/10.1111/jtsa.12824 (publisher abstract checked). Their sequential quasi-score CUSUM detectors explicitly address change detection delay without assuming historical stationarity. This challenges any novelty claim based simply on detecting drift. The existing Ding et al. and Bayesian HMM references remain relevant; no reproduction is claimed.

Separate predictive risk from detection performance. On existing synthetic development fixtures, add a known variance break at a sealed index tau and a matched no-break control. Compare a causal rolling variance threshold with a sequential GARCH score detector only if the latter can be implemented and independently checked against the published specification; otherwise mark unavailable. A generic CUSUM is not a reproduction. Freeze thresholds on development-only no-break simulations at matched false-alarm probability, and report first alarm T, false alarm before tau, detection delay T-tau conditional on detection after tau, and missed detections by the fixed horizon. Report raw counts and censoring, not zero delay for misses. Real market breaks are not known labels; report alarm frequency and forecast losses there, not detection accuracy. Preserve the existing primary QLIKE comparison and nine-configuration grid; this is a development diagnostic, not a new confirmatory endpoint. The conditional contribution is independently audited sensitivity and failure detection, not a new change detector.

Within the existing 30-minute offline handoff after reliability acceptance and separate authorisation, inspect the existing synthetic fixture and scorer for alarm timing and censoring; stop if independent expected outcomes or dependencies are absent. No new data acquisition, paid dependencies, or MSc archive changes. No experiment executed; publisher abstract only, full method and licence review pending before implementation.


## 2026-12-16 — FM-01 adaptive forecasting novelty challenge and refit-cost audit

Ghanduri (2026), [Variance-aware regime detection and adaptive forecasting in financial time series](https://doi.org/10.5525/gla.thesis.86426), University of Glasgow doctoral thesis, deposited 11 December 2026 ([official repository](https://theses.gla.ac.uk/86426/), abstract checked 16 December). This is an awarded doctoral thesis, not a journal peer-review claim. Its ViFi-HMM combines fuzzy memberships and latent-state estimation; APMS monitors distinct forms of drift and gates adaptation; HMM-DFC addresses distributed updating. The abstract reports paired ablations and walk-forward tests. Consequently adaptive refitting, uncertainty-aware regimes and distributed HMMs are not sufficient novelty claims. Full methodology and implementation/licence assessment remain pending; no material imported.

FM-01 retains the locked nine-configuration grid and primary QLIKE comparison. Use its already specified weekly and four-week refit schedules as a paired development diagnostic of operational model risk, rather than introducing another held-out arm. At common forecast origins record paired loss difference d_t = L_weekly,t - L_fourweek,t, number of attempted and successful refits, cumulative CPU seconds and failed forecast coverage. Record refit cost even when fitting fails. Compare total cost and mean paired loss separately; do not declare a winner from an arbitrary cost weight. If neither schedule dominates, report the tradeoff. A later adaptive comparator requires a separately frozen trigger, development-only threshold calibration and identical information availability; it must not be described as APMS without validated implementation. No adaptive superiority claim follows from this diagnostic.

Admission control: a synthetic refit failure must produce an explicit failure receipt and must not silently substitute a future-fitted model. A scheduled no-refit origin must retain the last eligible fitted parameters while updating the causal filter. Independently check parameter-fit cutoff, observation cutoff and refit count against the sealed schedule. Require complete receipts and no future access; report missing forecasts separately. No change to MSc archive or fresh-data minimum. The narrower candidate contribution remains independently audited sensitivity and reproducibility of negative findings, not a new forecasting architecture. Institutional ethics determination and lawful data admission remain required.

Bounded handoff: after existing reliability acceptance and separate authorisation, use the existing offline FM-01 development runner within its 30-minute cap; inspect schedule receipts and synthetic failure control before any fresh-data work. Stop if independent expected outcomes are missing. Proposed only; no experiment, independent validation or thesis reproduction performed.

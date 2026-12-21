# Doctoral candidate proposal: evidence-based autonomous AI verification

**21 December 2026 — Interpretation-aware fault-tolerance extension (registered design).** [Research design and requirements](interpretation-aware-regulatory-assurance.md). Extend the existing verification question later to shared hallucinations, computational/numerical errors, Byzantine equivocation and legitimate interpretive disagreement, without confusing quorum agreement with independent truth. Preserve the already specified 24-task and four-arm Nigel pilot, current authorisation and independent verifier gates; no new scheduler, local activation or demonstrated BFT.

[Doctoral research designs for supervision](doctoral-design.md) · [Recent literature and first comparisons](resources/review-method.md)

**Status:** supervisor-ready proposal candidate; not an accepted doctoral
project and not yet proven original research.

## Proposed title

**Evidence-based verification and calibrated abstention for autonomous AI task
completion under uncertain and degraded evidence**

## Problem

An AI agent can report completion when the requested task is incomplete, its
evidence is stale or contradictory, or the agent has observed only a correlated
proxy for the required outcome. Existing completion tests often assess the
agent's report rather than independently establishing the final state.

## Research question

Can independently grounded evidence verification and calibrated abstention
reduce false claims of autonomous task completion under missing, stale,
contradictory, correlated and operationally degraded evidence while retaining
useful completion coverage?

## Proposed contribution

A reproducible evaluation method and evidence-verification architecture that
separates task truth, observed evidence, verification confidence and the
decision to complete or abstain. The contribution is conditional: literature
review and comparative experiments must establish whether this combination
adds knowledge beyond runtime verification, completion contracts,
selective-prediction and agent-assurance methods.

## Existing evidence

- Evidence records include provenance, freshness, independence, contradiction
  and missing-evidence fields.
- Verification states include completion and abstention.
- Historical failover records, a 48-case non-circular fixture and a 40-case
  held-out synthetic report are preserved.
- In the 48-case fixture, return-code-only produced 24 false completions;
  quorum produced 18; independent abstention produced none among accepted
  decisions but abstained on 30 cases and produced six false rejections.
- These are controlled synthetic results, not confirmatory validation.

## Method

1. Freeze task specifications, independent outcome labels, evidence corruption
   conditions, seeds, baselines and metrics.
2. Execute task outcomes independently from the evidence presented to the
   verifier.
3. Compare return-code, self-report, quorum, provenance-only,
   selective-prediction and stronger runtime-assurance baselines.
4. Evaluate false completion, legitimate completion, false rejection,
   abstention, calibration, risk-coverage and computational overhead.
5. Use a fresh held-out set without threshold tuning.

## Supervision and validation needs

The technical supervisor would guide verification architecture, experimental
design, statistics and systems evaluation. A second supervisor is optional for
this project but valuable if the work is integrated with computational law,
governance or human assurance.

No human participants, ethics submission or live production deployment is
needed for the initial software experiment. Those become relevant only if
human adjudication or operational users are later studied.

## Doctoral work programme

- **Initial stage:** literature/novelty challenge, frozen protocol,
  independently authored cases and execution oracle.
- **Validation stage:** held-out experiments, baselines, calibration,
  uncertainty and risk-coverage analysis.
- **Doctoral stage:** broader domains, external replication and final analysis
  of generalisation, failure modes and contribution.

## Main risks and solutions

Synthetic fixture bias is addressed through independent task authorship and
separate execution outcomes. Circular evidence is addressed by leakage checks
and blinded partitions. Low coverage is reported as a risk-coverage trade-off,
not hidden by optimising thresholds. Novelty is treated as a hypothesis until
the competing-method review and experiments support it.


## 2026-12-09 — literature anchors and proposed independent-outcome protocol

Source records checked on 2026-12-09 (initial targeted search, not systematic review):
- Geifman and El-Yaniv (2017), [Selective Classification for Deep Neural Networks](https://papers.neurips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html), NeurIPS 30. Reject-option risk/coverage is established prior art; compare a confidence threshold rather than claiming abstention as novel.
- Leucker and Schallhart (2009), [A brief account of runtime verification](https://doi.org/10.1016/j.jlap.2008.08.004), JLAP 78(5), 293–303. Runtime monitoring and contract enforcement are established; compare a specification monitor with the same available evidence.
- Jimenez et al. (2024), [SWE-bench](https://doi.org/10.48550/arXiv.2310.06770), ICLR. Executable task evaluation is established; the proposed question concerns decisions under degraded observations, not invention of executable benchmarks.

Candidate gap: does provenance-aware selective completion outperform strong evidence-matched monitors and confidence-based rejection when evidence sources are dependent or corrupted? This is a falsifiable question, not a demonstrated literature gap. Search recent agent evaluation, process supervision, conformal risk control and runtime assurance before finalising novelty.

### Proposed pilot AV-01 (not executed)
Use 24 independently authored disposable software tasks (12 development, 12 held-out), grouped by task family so variants cannot cross partitions. Balance intended successful and unsuccessful outcomes within each partition. Generate actual outcomes by applying pre-specified correct and incorrect changes in isolated temporary workspaces; an independent runner executes hidden assertions and records binary truth Y. Invalid oracle runs are separately reported, never treated as failure or success. Present six evidence conditions per outcome: clean, missing, stale, contradictory, duplicated/correlated and misleading success receipt. This gives 144 planned observations, not 144 independent tasks. Freeze manifests and hashes before evaluation; hide truth and oracle logs from all decision methods.

Compare exit-code, self-report, quorum, provenance-only, evidence-matched deterministic monitor, confidence-threshold selective predictor and proposed provenance-aware selective verifier. Use identical evidence per paired comparison; a full-information oracle is a ceiling, not a competing deployable method. Tune only on development tasks. No threshold changes after held-out inspection.

For accepted-completion indicator A and independent truth Y, report false completion count sum(A*(1-Y)), acceptance coverage sum(A)/N, selective false-completion risk sum(A*(1-Y))/sum(A), and true completion recall sum(A*Y)/sum(Y). Risk is undefined if no tasks accepted. Report rejection and abstention separately, calibration (Brier score for estimated P(Y=1)), latency and resource overhead. Compare risk at matched coverage; cluster uncertainty by original task family, not evidence variant. Pilot estimates are descriptive; use them to plan a larger independent study, not to claim statistical superiority.

### Bounded engineering handoff
After AiOS/AUT reliability acceptance, audit existing verifier and test harness before implementing anything. Use a disposable local workspace with network disabled, no credentials or production targets. First implement deterministic oracle separation and manifest validation; verify deliberate leakage and invalid-oracle cases are rejected. Run only development fixtures initially, record exact command, commit, seed, environment, exit status and output hashes. Proposed cap: 30 minutes and no paid calls; stop on isolation failure or missing independent labels. Held-out cases must be authored or reviewed separately and sealed before execution. No local execution is authorised by this document.

Acceptance for pilot readiness: reproducible oracle, disjoint task families, complete evidence-condition matrix, all methods receive equivalent evidence, no truth leakage, and metrics independently recomputable from sanitised records. A null result or lower coverage is publishable evidence, not grounds to silently change the protocol. Institutional ethics determination remains required if human participants or identifiable data are introduced.

## 2026-12-10 — AV-01 novelty challenge and independent oracle specification

Two recent arXiv source records checked (preprints; peer review not established):
- Gao and Zhou (2026), [Can Agent Benchmarks Support Their Scores?](https://arxiv.org/abs/2605.10448), 11 May. Their evidence reporting layer separates supported, failed and unknown outcomes and bounds benchmark scores. Evidence-aware scoring and unknown labels are therefore not a sufficient originality claim.
- Bellibatlu, Wang and Zhang (2026), [Do Agent Benchmarks Do What They Say?](https://arxiv.org/abs/2609.37315), 29 September. Executable contracts audit tool implementations and trace evaluator verdicts to state changes. Independent contract checking is competing prior art, not a new invention here.

Refine the candidate contribution to prospective completion decisions under controlled evidence dependence and corruption, with an independently validated outcome oracle and matched-coverage comparisons. Compare a locked evidence checklist with unknown outcome bounds as an additional baseline, and contract-based state verification with the same observable inputs. The full hidden state remains evaluation-only. A null incremental benefit against these comparators would weaken the proposed contribution. These two records are a targeted novelty challenge, not a systematic review.

### Oracle and fixture acceptance supplement (proposed, not executed)

Retain AV-01's 24 tasks and six evidence variants. Use six task families (three development and three held out), four tasks per family, two intended successes and two failures. Example development families: atomic file replacement with content checks; SQLite transaction with exact row and non-effect assertions; deterministic configuration transformation with schema and semantic assertions. Held-out families must be selected independently, not published with answers. The independent author supplies task contract, initial-state hash, allowed effects, required postconditions, prohibited effects, and oracle version; a separate executor produces state snapshots and receipts. A third reviewer checks oracle adequacy against deliberately wrong-target, no-op, partial-write and extra-side-effect mutations before sealing. No agent self-report or verifier output may determine truth. Reject fixtures whose mutation controls do not distinguish intended success from failure. Record oracle invalidity separately; report attrition by family and arm, with no silent exclusion.

Evidence records carry source group, causal parent receipt, observation time, target identity and content hash. Duplicating a receipt or deriving several summaries from one receipt must not create independent corroboration. Test invariance to duplicate insertion and permutation; do not require invariance to genuinely new evidence. Freeze the dependency grouping rule before held-out inspection. Compare provenance-only and dependency-aware variants on development cases before freezing the latter. For a fixed set of N records with P supported, F refuted and U unresolved, report identification interval [P/N,(P+U)/N], conditional on sound labels; this is not a confidence interval. Separately report selective risk and coverage against hidden truth. At zero accepted cases risk is undefined. Compare paired risk-coverage curves on a prespecified development threshold grid; do not tune on held-out outcomes. With only three held-out families, report family-level counts and descriptive contrasts, not population guarantees or precise confidence claims.

Local handoff supplement: after existing reliability acceptance and separate authorisation, use existing AV-01 harness; first validate one development fixture per family and four mutation controls per fixture, with no model calls, network or new dependencies. One attempt, 30-minute total cap, stop on isolation or oracle failure. Record manifest and oracle hashes, exact commands, mutation outcomes and independent reviewer receipt. Only then seal the held-out set and approve the full comparison. No fixture authorship, execution or independent validation is claimed by this specification. No local access in this pass.

## 2026-12-15 — AV-01 oracle soundness and completeness admission

Molinelli et al., [Do LLMs Generate Useful Test Oracles?](https://doi.org/10.1109/ASE63991.2025.00031), peer-reviewed ASE 2025 research paper, pp. 278–290; IEEE abstract and conference programme checked 2026-12-15. The study reports mean mutation scores of 43% for generated assertions versus 45% for human-authored assertions on its Java corpus. Mutation detection is an imperfect proxy for semantic correctness; neither authorship nor independence alone establishes oracle validity. This is a competing method for oracle construction, not evidence that AV-01 works. No external corpus imported.

Extend the existing development admission checks without changing the 24-task design: for each development contract, the independent reviewer supplies two semantically equivalent valid final states (where the contract permits alternatives) and the existing four invalid mutations. Score the same frozen state twice with a read-only oracle; compare pre/post canonical state hashes and verdicts. A changed state, inconsistent verdict, rejected valid alternative or accepted prohibited effect blocks admission. Record legitimate nondeterministic fields explicitly in the canonicalisation contract before scoring; do not ignore protected fields. If an alternative is impossible, record the reason rather than fabricate a control.

Report mutation detection M = rejected invalid controls / validly executed invalid controls and valid-state acceptance V = accepted valid controls / validly executed valid controls, separately from agent false-completion risk. Undefined denominators remain undefined. Report oracle execution errors separately, and retain all failed admission receipts. Compare a fixed assertion-only oracle against the independently reviewed semantic contract on identical development states; this is an oracle-quality diagnostic, not an extra held-out agent arm. No LLM oracle generation is required for the offline pilot. If later compared, freeze model/version and budget, and use separately authored reference outcomes. A perfect small control score does not prove general oracle soundness. The conditional novelty remains selective completion under degraded dependent evidence, not oracle generation.

Handoff: within the existing 30-minute offline AV-01 cap, prioritise reliability acceptance and independent fixture availability, then perform read-only and valid-alternative checks on the existing development families before opening any held-out material. Stop on first admission failure; no new dependencies or model calls. Proposed only; no local execution, independent validation or ethics determination claimed.


## 2026-12-16 — AV-01 benchmark validity versus completion validity

Suh et al., [AgentSuite](https://proceedings.mlr.press/v306/suh26a.html), peer-reviewed ICML 2026, PMLR 306:116300–116319 (official abstract checked 2026-12-16), proposes COBA, a hybrid rules/LLM audit of user, environment, ground truth and evaluation components. Reported expert-agreement F1 ranges from 0.791 to 0.874 across six benchmarks. This challenges broad benchmark-auditing novelty; it does not establish prospective completion reliability under degraded evidence. Full method and licence review remain pending; no reproduction or import.

Proposed admission refinement: classify existing development-control failures by those four components before scoring any agent. A contradictory task instruction, unavailable required environment operation, incorrect reference outcome or defective evaluator invalidates the fixture rather than counting as agent failure. Preserve a separate invalid-fixture ledger with reason, reviewer receipt and original assignment; report invalidity fraction by family before any exclusion. Compare a fixed component checklist against the existing semantic oracle admission on identical development controls; this is a diagnostic inspired by COBA, not its implementation. Freeze both before held-out access. Report paired disagreement counts and independently adjudicated reasons; no additional held-out arms. A valid fixture can still produce unresolved completion evidence, which must remain in the selective-risk analysis. If fixture validity cannot be independently established, stop rather than infer truth from agent output. This separates instrument failure from epistemic abstention.

Within the existing 30-minute offline handoff after reliability acceptance and separate authorisation, annotate existing development receipts only; stop if independent review is unavailable. No new dependencies, model calls or local execution here. Proposed only.


## 2026-12-19 — Nigel/supervisor cooperation experiment (AV-01 extension)
[Examiner charter](examiner-review.md) · [Offline development contract test](nigel_contract_test.py). Not a seventh doctoral study and not activation of VD. No local supervisor change yet.

**Question:** Under equal aggregate model, tool, time and token budgets, does a bounded adversarial examiner loop reduce independently adjudicated false completions and repeated mistakes relative to ordinary cooperating agents? Does an intermediate formal check add value beyond the examiner? A negative outcome, excessive refusals or increased cost is a valid result. Recent competing work includes [Du et al., ICML 2024 multiagent debate](https://composable-models.github.io/llm_debate/); [Wynn et al. 2025 debate failure modes](https://arxiv.org/abs/2509.05396) and [Chen et al. 2025 collaborative oversight](https://arxiv.org/abs/2510.20963) (the last two preprint records; not independently reproduced). Criticism itself is not novelty. Compare persistent corrective feedback under actual interruption, bounded retries and independent final outcomes.

**Four conditions** (extension after existing AV-01 pilot admission; do not silently alter the frozen 24-task design): A single worker; B cooperative workers with ordinary peer review; C workers plus Nigel formalised adversarial review; D C plus intermediate formal verification. All share an evaluation-only oracle and identical task contracts; intermediate checks in D count within the same resource cap. Freeze model versions, permissions, tool access, initial state, clocks, tokens, seeds, task family and stopping rules. Randomise counterbalanced arm order, isolate contexts, retain timeouts, invalid oracles and failed handoffs. No tuning on held-out data. Begin with disposable development tasks from existing AV-01; sample size for confirmatory design depends on development effect sizes and expected discordant pairs. No independent fixture authorship or experimental superiority claimed.

**Outcomes:** independently checked expected final state and effect count; false completion per accepted outcome; acceptance coverage, true completion recall, false refusal/rejection, abstention, time, tokens, CPU, cost, number of retries, repeated errors and human interventions. Compare matched coverage, pair by original task family; retain unresolved reference states, no zero-denominator claims. Nigel must be evaluated against independently specified correct and incorrect claims; rejection of a correct finding counts against him. A different role or model is not an independent truth oracle. Review decisions are not scientific validation. Formal checks establish specified properties only.

**Interaction contract and Codex handoff (existing supervisor only):**
- First locate actual task register, attempt ledger, acceptance path, supervisor entrypoint, retry policy, existing AV harness and authorisation boundaries on AIOS/AUT. Record file paths, current versions and baseline tests. Do not create another scheduler, service, queue, agent framework or authoritative dashboard.
- Add a review stage to the existing task acceptance path for tagged research tasks, initially dry-run/advisory. Persist task ID, attempt ID, monotonic event ID, worker receipt, artifact and contract digests, reviewer role and model/version, decision, objection severity, evidence pointer, corrective acceptance criteria, timestamps, budget usage, state/result and verification receipt. Store raw logs locally; publish only sanitised aggregates.
- Existing supervisor alone owns reassignment and retry policy; Nigel cannot authorise execution or approve his own work. Require a distinct authorised verification receipt against the exact task attempt and artifact. Reject stale or conflicting events and duplicate side effects; deduplicate on durable identity not merely in-memory ID. Cap at the existing retry limit (proposed dry-run cap two revisions), escalate external dependencies or spent budget; do not loop. Preserve already accepted artifacts, leases and checkpoint recovery. Validate identities, signatures or equivalent trusted provenance through existing mechanisms, not self-declared role strings.
- Run the offline contract test, adapt existing local acceptance tests, exercise clean/revise/reject/pass/invalid-oracle, stale/duplicate/reordered receipts, digest mismatch, forged role, concurrent workers, restart/checkpoint replay and fault injection in disposable workspace. Check durable effect count; one attempt per fixture in the existing 30-minute offline development cap, no paid calls and no production changes. Stop on failed isolation/identity/recovery gate. Human override should be recorded in existing audit trail, never silently bypass verification.
- After existing reliability acceptance, run one distinct authorised dry-run task on each machine, with verified end state and attempt IDs; then two successive tasks and interrupted recovery under existing acceptance gate. Require adjudicated external oracle for held-out comparison; independently authored fixtures and permissions before scoring. Only after gates pass allow a bounded supervised research pilot, no production promotion by this note.

**Executed now in isolated workspace:** Python stdlib in-memory development fixture, 13/13 unit checks passed on 19 Dec 2026; SHA-256 eba247b49e1001f92a8f348b9358b2ade54b31f2d6bd3770ed10076b96f8ae8c. Tests: exact artifact/contract binding, duplicate idempotence and collision, stale attempt, bounded two revisions, external escalation, worker cannot self-accept, Nigel cannot act as oracle, independent-labelled verifier may fail after review pass, mandatory receipt/objection, serialisable event log. It models a state contract, not live agents. The roles are trusted labels within a test; no authentication, durable recovery, real oracle, model calls, actual cooperation or local integration is established. Exact execution: python3 research/nigel_contract_test.py. This is a regression prototype for adaptation to existing components, not a deployable new framework. Do not raise academic maturity from it.

**Status:** development contract test executed; actual AIOS/AUT integration and experiment blocked on access to actual workspace and persistence acceptance. Use existing study ID AV-01 and VD-01–03 dependencies. No additional purchase or independent reviewer contacted.

### Nigel adversarial review pass — same day
**REJECT** initial contract fixture for task-scope binding: reproduced an old fixture accepting a worker-supplied easier contract digest after supervisor reassignment. This is a real counterexample to the prototype's attempted task-scope invariant, not a claim concerning AIOS/AUT. Corrected development gate to bind the task contract at assignment and preserve it across retries; worker submission cannot replace it. Added initial and retry substitution tests. **PASS-BOUNDED**: 15/15 development checks now pass; corrected source SHA-256 74da84eb2cc5a3161b17b64a0fddfac27b5f63758a6b93474b3991081a37baa7. Historical 13/13 receipt retained, not the final fixture version. No independent reviewer or local integration; separate critique pass within same AI session only. Actual authentication, durable storage, independent oracle and role isolation remain open. Existing acquisition register checked unchanged at blob b5c2fb32465784b1c3f4ce010b6facfde527db5f; no new acquired source/assets to record. This is one observed correction cycle, not an empirical four-arm experiment.

# Doctoral candidate: persistent autonomous AI and cross-domain discovery

**Status:** proposed research direction; novelty, feasibility and doctoral suitability subject to literature review, experiments and supervisor assessment. No discovery or completed implementation is claimed.

## Research question
Can persistent, resource-constrained autonomous AI agents discover, independently verify and transfer reusable computational abstractions across heterogeneous technical and regulatory domains more effectively than matched-budget conventional AI workflows?

## Candidate contribution
A reproducible method for abstraction discovery, counterexample-guided refinement, provenance-aware knowledge transfer and independent verification. Unlike the existing [autonomous verification proposal](phd-candidate-autonomous-verification.md), which evaluates whether tasks are genuinely complete, this study evaluates whether reusable knowledge discovered in one domain improves outcomes in another. Verification is a shared methodological dependency, not a duplicate contribution.

## Scope
Use AiOS/AUT as experimental infrastructure, subject to engineering acceptance. Start with two bounded domains: network-security configuration assurance and computational regulatory reasoning. Financial model risk and other laboratories are optional external generalisation tests, not required thesis scope. Dashboards and GitHub provide evidence and reproducibility infrastructure, not scientific contributions by themselves.

## Experimental method
1. Review automated scientific discovery, analogical reasoning, program synthesis, neuro-symbolic AI, continual learning, formal methods and agent memory literature; establish a novelty gap.
2. Freeze task specifications, source licences, independent outcome oracles, domain partitions, budgets and statistical analysis plan.
3. Compare single-agent, retrieval-augmented, persistent within-domain and cross-domain discovery workflows using matched model and compute budgets.
4. Generate candidate abstractions, search for counterexamples, test transfer on unseen tasks and reject unsupported conclusions.
5. Verify executable properties using independent tests, Z3 or policy engines as appropriate; formal verification establishes specified properties only, not empirical or legal truth.
6. Perform ablations of persistence, cross-domain retrieval, abstraction and independent verification. Repeat across seeds and report uncertainty and negative findings.
7. Publish sanitised protocols, reproducible artifacts and human-readable explanations.

## Evaluation
Measure independently verified task success, false discovery rate, transfer gain over matched baselines, abstention, cost, runtime, reproducibility and abstraction reuse. Separate genuinely novel findings from retrieval, recombination and known solutions. Prevent leakage through held-out tasks and independently authored test cases. Include failed hypotheses and counterexamples in the research record.

## Engineering prerequisites
Audit existing AiOS/AUT components before adding modules. Require explicit workspace isolation, productive failover, durable restart, bounded scheduling, independent verification and resource accounting before autonomous experiments. Use local deterministic tools where feasible and bounded model calls. No unattended execution or production-network changes are authorised by this proposal.

## Work programme
- Year 1: literature review, novelty challenge, protocol and bounded pilot.
- Year 2: controlled cross-domain experiments, ablations and replication.
- Year 3: generalisation, limitations, publications and thesis preparation.
Indicative stages only; part-time duration and resources depend on institutional requirements.

## Risks and boundaries
Cross-domain transfer may fail or be explained by prior model knowledge; use controlled comparisons and report null results. Formal specifications may be wrong or incomplete; use independent domain review. Legal applicability requires professional interpretation. Use authorised isolated lab data and obtain ethics approval where required. Do not rely on unverified media claims about mathematical breakthroughs as evidence of feasibility.

## Relationship to existing portfolio
Complement the existing autonomous verification and 5G computational-law proposals without replacing either. Keep certification labs, dashboards and other GitHub projects as optional testbeds or infrastructure. Supervisor selection remains open.


## 2026-12-09 — prior-art challenge and proposed CD-01 transfer pilot

Targeted source-record checks on 2026-12-09 (not a systematic review):

| Prior art | Established method | Implication for this proposal |
|---|---|---|
| Ellis et al., DreamCoder, PLDI 2021, https://doi.org/10.1145/3453483.3454080 | Learned reusable program libraries and search policies | Library learning and abstraction discovery are not novel by themselves. |
| Wang et al., Voyager, 2023 preprint, https://arxiv.org/abs/2305.16291 | Persistent skill library, iterative feedback and transfer in Minecraft | Persistent agent memory and skill reuse are established; compare an executable skill-library baseline. |
| Solar-Lezama, Program Synthesis by Sketching, 2008, https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-176.html | Counterexample-guided inductive synthesis | Counterexample refinement is established; compare bounded deterministic synthesis. |
| Wong et al., LAPS, ICML 2021, https://proceedings.mlr.press/v139/wong21a.html | Language-guided abstraction and search | Natural-language guidance alone is not a contribution. |

Candidate gap (unconfirmed): whether verified, typed abstractions with explicit domain applicability improve transfer between heterogeneous assurance tasks under matched resource budgets, without increasing false acceptance. Extend the review to recent cross-domain program synthesis, analogical transfer, agent memory and automated discovery before claiming novelty.

### CD-01: controlled synthetic transfer (proposed, not executed)

Represent an abstraction as a typed predicate/program A, a precondition P, domain adapter m, specification S, provenance record and counterexample history. Accept only if the independent checker establishes that no input in the declared finite domain violates P(x) implies S(x,A(x)). An SMT UNSAT result establishes this bounded formula only; UNKNOWN or timeout means abstain. Domain adapters are frozen independently of agent outputs. Legal labels represent synthetic evidence-review states, not statutory compliance.

Create 24 source development tasks and 24 target held-out tasks (12 target tasks per transfer direction, network-to-regulatory and regulatory-to-network). Use independently authored families involving evidence freshness, contradiction, applicability and dependency. Include negative-transfer cases where superficially similar rules have incompatible semantics. Keep target answers and hidden assertions inaccessible to agents. Reserve separate development fixtures for tuning; no target feedback enters memory during evaluation. Record family identifiers and source/target hashes; use three fixed seeds for stochastic methods, yielding repeated observations rather than independent samples.

Compare (1) fresh single-agent, (2) raw source retrieval, (3) persistent within-domain memory, (4) cross-domain executable skill library without the proposed typed applicability gate, (5) proposed typed verified abstraction transfer, and (6) bounded deterministic synthesis as a non-LLM reference. Give LLM arms the same model, target task descriptions, tool permissions and total source-plus-target token/call budget; charge source library construction to the budget and report amortised and unamortised costs. Keep source training tasks and target evaluation conditions fixed. Use a common hidden oracle for every arm; do not confuse internal verification with evaluation. Compare ablations removing provenance or applicability separately in development before freezing confirmatory comparisons.

Primary endpoint: paired target success difference between arm 5 and arm 4, with success requiring all hidden assertions and no unsafe acceptance. Secondary endpoints: difference versus raw retrieval, false acceptance count/rate, abstention, negative transfer, verified reuse count, tokens, wall time and solver time. Define transfer gain as mean paired difference of binary oracle success, not percentage improvement over a zero baseline. Report family-clustered uncertainty and seed variability; the small pilot is descriptive, not a powered superiority test. Count reuse only when a logged source abstraction is invoked in the target solution and passes independent checks; distinguish known patterns, recombinations and candidate discoveries. No claim of scientific novelty follows from reuse alone.

### Bounded handoff and gates

After existing AiOS/AUT reliability acceptance, inspect shared verifier, evidence schema and existing lab fixtures. Implement only missing deterministic adapters and an offline finite-domain oracle in a disposable workspace; no production network, credentials, external calls or paid services. Start with four development cases (two valid transfers, two incompatible transfers), test that invalid adapters and hidden-answer leakage fail closed, and record commit, fixture hashes, commands, environment and outcomes. Cap initial engineering smoke test at 30 minutes; stop on isolation or oracle failure. Do not execute the full model comparison until a budget and sealed target cases are approved. Review readiness requires independent task authorship, equivalent budgets, negative-transfer controls, reproducible oracle and a clear distinction from AV-01 task-completion verification. Technical supervision in program synthesis, formal methods and experimental ML is desirable; legal domain review is needed for any later real statutory interpretation. Institutional ethics determination precedes any participant or identifiable-data study.

Evidence status: proposal and source-record review only; no new software, experiments, formal proofs or discoveries executed in this pass.


## 2026-12-10 — contemporary skill-transfer challenge and semantic mutation gate

Targeted source checks (official research institution records, not a systematic review):
- Ma et al., SkillGen: Verified Inference-Time Agent Skill Synthesis, May 2026, arXiv preprint listed at https://www.microsoft.com/en-us/research/publication/skillgen-verified-inference-time-agent-skill-synthesis/ . Paired with/without-skill evaluation explicitly counts repairs and regressions. Verified skill induction and transfer across models are therefore not sufficient novelty.
- Wang et al., WebXSkill: Skill Learning for Autonomous Web Agents, April 2026, arXiv preprint listed at https://www.microsoft.com/en-us/research/publication/webxskill-skill-learning-for-autonomous-web-agents/ . Parameterised executable actions with explanatory guidance and context-aware retrieval challenge the proposed executable library baseline.
- Microsoft Research, SkillOpt, 30 June 2026, https://www.microsoft.com/en-us/research/blog/skillopt-agent-skills-as-trainable-parameters/ . Institutional research summary, not independently confirmed peer-reviewed publication: bounded skill edits, validation gates and transfer across harnesses. Treat as a competing approach, not independently reproduced evidence.

The narrower hypothesis is that explicit semantic applicability checks reduce harmful transfer between assurance domains even relative to a library admitted through empirical net-benefit validation. Strengthen CD-01 arm 4 with paired development-only skill admission (retain a candidate only when repairs exceed regressions); give arm 5 the same admission procedure plus the typed applicability gate. This supersedes the weaker ungated comparator specification only for skill admission; retain the six arms and locked budgets. No target outcomes enter admission.

### Semantic mutation and independent fixture supplement (proposed)

For each abstraction define source and target semantic interpretations I_s and I_t, adapter m and precondition P. Require a target-side contract independently authored from target requirements, not translated by the skill generator. For finite declared inputs, check P(x) implies S_t(x,A(m(x))). Also check existence of at least one applicable input; vacuous satisfaction is not evidence of useful transfer. Unknown, timeout, empty applicability or incompatible units/types must abstain. This is a bounded specification check, not proof of legal validity.

Development-only mutation examples: invert a freshness inequality at its boundary; change seconds to minutes without conversion; replace an unknown evidence state with false; substitute a different evidence subject while preserving schema. Each mutation must be detected by the independent target oracle before the fixture family is accepted. Use independently authored unseen variants in held-out families; do not publish their answer keys. Keep a matched positive control for each mutation so rejecting everything cannot pass. Record mutation detection and positive-control recall separately. Require all four development mutations detected and all four valid controls accepted before proceeding; these are engineering gates, not scientific results.

For paired target outcomes define repairs R = count(baseline fails, proposed succeeds), regressions G = count(baseline succeeds, proposed fails), and net gain (R-G)/N. Report R and G separately, by transfer direction and family, alongside unsafe acceptance and abstention. At equal coverage compare unsafe acceptance using thresholds fixed on development data; do not tune on held-out outcomes. Report a negative or null gain without changing the primary endpoint. The existing 24 target tasks remain a descriptive pilot, not a powered test. Record source construction and validation costs, including rejected skills, under the same budget. No claims of discovery from mere retrieval or adaptation.

Handoff: after existing reliability acceptance, add these eight development controls to the existing CD-01 offline oracle smoke test, within the existing 30-minute cap; no new framework or model calls. Freeze adapter and oracle hashes, record each mutation and control verdict, stop on failed controls or isolation. Independent authorship and reviewer signoff remain outstanding; no experiments or proofs executed here. Peer-reviewed contemporary literature, benchmark licence checks and a systematic novelty search remain review dependencies.


## 2026-12-15 — CD-01 discovery comparator and blinded admission supplement

Contemporary source records checked on 2026-12-15:
- Liu et al., ResearchBench, peer-reviewed Findings of ACL 2026, pp. 13187–13207, https://doi.org/10.18653/v1/2026.findings-acl.644 (official record https://aclanthology.org/2026.findings-acl.644/). Separates inspiration retrieval, hypothesis composition and ranking across 12 disciplines. Retrieval and plausible composition alone cannot establish the proposed contribution.
- Bouras, CrossTrace, 30 March 2026 preprint, https://arxiv.org/abs/2603.28924. Grounded reasoning traces and cross-domain training directly challenge a broad transfer novelty claim. Source grounding is not identical to independently testing a target-domain contract.
- Yu et al., PRISM, EMNLP 2026 proceedings, https://aclanthology.org/2026.emnlp-main.1180/. Entropy-guided selection of diverse perspectives challenges the claim that diverse cross-domain inspiration alone is novel.

These are bibliographic and abstract-level comparisons, not reproduced results. The narrower hypothesis is incremental benefit from target-side semantic admission over empirically admitted skills, conditional on equal resources. No external benchmark dataset or code is imported; review source-specific terms before reuse.

**Proposed blinded admission record.** For each existing CD-01 target task, an independent author records family, direction, target contract version, applicability predicate, allowed effects and oracle hash; seal expected outcomes separately. A reviewer checks that the oracle distinguishes the existing paired semantic mutations and positive controls without access to arm outputs. The generator receives only the public contract and permitted source material. Record retrieval, composition, admission and target execution as separate stages; a plausible hypothesis rejected by the target gate is not a discovery. For each arm report the number of candidates proposed, admitted, independently successful and unsafe, including zero denominators as undefined. To distinguish selection effects from transfer benefit, report unconditional success per assigned target alongside conditional success per admitted target. Retain the existing primary paired endpoint and 24-target pilot; no new held-out tasks or thresholds. Randomise arm presentation to reviewers and mask arm identity where possible; report any unblinding. A null advantage against arm 4 or deterministic synthesis is a substantive negative finding.

Handoff: after existing reliability acceptance and separate authorisation, reuse the existing 30-minute offline CD-01 smoke test. Check manifest separation and oracle mutation receipts before any target access; stop if the independent author or reviewer is unavailable. No new framework, model calls, participant recruitment or network changes. Ethics determination precedes any participant study. Status: proposed protocol and checked literature records only; no executed or independently verified experiment.

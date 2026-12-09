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

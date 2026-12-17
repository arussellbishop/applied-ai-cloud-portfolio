# Resource-Constrained Persistent Autonomous Multi-Agent Systems for Verifiable Scientific Discovery and Regulatory Assurance

**Next project · proposed 17 December 2026 · awaiting AIOS/AUT persistence acceptance**

[Academic plan and handover](next-project-plan.md) · [Separate requirements register · VD-01–24](next-project-requirements.csv)

[Research dashboard](master-register.md) · [Autonomous verification](phd-candidate-autonomous-verification.md) · [Cross-domain discovery](phd-candidate-cross-domain-discovery.md)

## Research question

Under the same time and token limits, does separating hypothesis generation, implementation and criticism increase the number of independently verified findings per unit of cost on two CPU-only computers?

This proposed study connects AV-01 recovery evidence with CD-01 discovery methods. It leaves the six current studies and their assignments unchanged. The [OpenAI Navier–Stokes account](https://openai.com/index/navier-stokes-solution/) motivates testing the separation of search and formal checking at a much smaller scale.

## When to start

First demonstrate 72 hours of supervised autonomous operation across AIOS and AUT. Include a controlled worker interruption and a simulated model outage. Retain attempt IDs, checkpoints and independently checked final states for at least two distinct assignments across the machines. Require successful resumption within the agreed retry budget and zero duplicate effects. Record any failure before repeating the trial.

## First experiment

1. Freeze 100 benchmark tasks, split equally between bounded mathematical proofs and synthetic 5G regulatory evidence cases. Hold back reference answers and test cases from the workers.
2. Run each task twice in randomised order. Compare one agent with a researcher, implementer and critic sharing the same total budget. Use the same independent verifier in both conditions. Run roles sequentially where memory limits require it.
3. For mathematics, check the exact target with Lean 4 and Mathlib, reject proof gaps and inspect assumptions. For regulatory cases, compare Python and OPA decisions against independently reviewed expectations. Use Z3 to check logical consistency. Record disagreements for review.
4. Report paired success rates, false acceptances, abstentions, elapsed time, CPU hours, tokens and cost per verified result. Count timeouts as unsuccessful attempts. Report local and hosted inference separately. Retain negative results.

## From benchmarks to discovery

Once the benchmark is reproducible, look for a previously undocumented combination of stale and conflicting evidence that changes a 5G assurance decision. Preserve a minimal example and have an independent reviewer reproduce the result and assess its regulatory meaning. A discrepancy may reflect an implementation defect. Claim originality only after a prior-work search and independent review.

Publish a sanitised protocol, versioned task manifest, verification logs and replication instructions. All milestones are proposed. No experiment or discovery is claimed here.

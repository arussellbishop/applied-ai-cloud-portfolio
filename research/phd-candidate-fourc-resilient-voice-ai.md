# Doctoral candidate proposal: governed voice AI and resilient systems

**Status:** potential interdisciplinary doctoral candidate; supervisor
selection required.

## Proposed title

**Evidence-governed voice AI and resilient communications under degraded
connectivity and uncertain retrieval**

## Research question

Can evidence provenance, policy-bounded retrieval and graceful degradation
improve the reliability and auditability of voice-enabled AI systems when
connectivity, dependencies, knowledge sources or speech services fail?

## Existing work

- FourC governed ingestion and retrieval architecture.
- Voice bridge, ASR/TTS and local-model integration.
- Evidence ledgers, approval boundaries and restricted workflows.
- Offline, recovery and resilience concepts.
- AUT Asterisk/SIP/TLS/SRTP communications context.

The existing evidence is a substantial governed prototype and sanitised AUT
engineering record. It is not yet a carrier-scale or production voice-AI
validation.

## Potential contribution

A reproducible resilience and evidence-governance evaluation method for voice
AI systems that distinguishes successful speech interaction from trustworthy,
authorised and evidence-supported system behaviour.

The contribution remains conditional on literature comparison against resilient
voice assistants, retrieval-augmented systems, policy enforcement and telecoms
failure-recovery research.

## Proposed method

Compare normal, stale-knowledge, unavailable-model, degraded-network,
contradictory-retrieval and unauthorised-action scenarios. Measure task
success, unsafe action prevention, abstention, evidence traceability,
recovery time, speech quality and resource overhead. Use synthetic and local
testbed cases before considering any external or human study.

## Supervision and boundaries

This project could require technical supervision in voice AI, distributed
systems and telecommunications, with governance or human-factors input if
human evaluation is later selected. No human participation or ethics approval
is required for the current software and testbed stage.

## Main gap-closure work

- Freeze the failure taxonomy and acceptance metrics.
- Produce independent controlled failure fixtures.
- Compare policy-governed and ungoverned retrieval baselines.
- Measure recovery and evidence quality rather than only call completion.
- Establish whether the resilience/evidence combination adds knowledge beyond
  existing systems research.


## 2026-12-10 — FC-01 contemporary literature and controlled resilience pilot

Source records checked 2026-12-10; targeted review, not systematic review or reproduction.

| Work | Publication status and source | Established capability / implication |
|---|---|---|
| VoiceBench, Chen et al. | TACL 2026, https://doi.org/10.1162/tacl.a.628 | Spoken instruction, safety and acoustic robustness evaluation already exists. |
| Audio MultiChallenge, Gosai et al. | ACL 2026, https://doi.org/10.18653/v1/2026.acl-long.1654 | Multi-turn context, instruction retention and speech corrections require explicit tests. |
| τ-Voice, Ray et al. | ICML 2026 proceedings, https://proceedings.mlr.press/v306/ray26a.html | Grounded task completion, policy adherence and full-duplex interaction are already jointly evaluated; closest comparator. |
| FD-Bench, Peng et al. | Interspeech 2025, https://doi.org/10.21437/Interspeech.2025-739 | Interruption response, delay and acoustic disruption metrics are established. |
| Full-Duplex-Bench, Lin et al. | arXiv v3, 2025, reports ASRU acceptance; proceedings not separately checked, https://arxiv.org/abs/2503.04721v3 | Automatic turn-taking, pauses, backchannels and interruption evaluation. |
| URO-Bench, Yan et al. | Findings EMNLP 2025, https://doi.org/10.18653/v1/2025.findings-emnlp.933 | Speech understanding, reasoning and oral interaction across languages and turns. |

The candidate gap is narrower than general voice robustness or policy adherence: test whether provenance-gated degraded operation and independently checked recovery preserve authorised task outcomes during dependency faults. τ-Voice directly challenges any claim that combining policy and voice evaluation is novel. Review recent distributed fault-tolerance and RAG provenance work before asserting originality. The above are external source checks, not imported experimental results; benchmark data/code licences and hardware feasibility require separate checks.

### FC-01 proposed design (not executed)

Use a 2×2 factorial comparison: recovery off/on and evidence governance off/on. All arms share identical synthetic task semantics, model or deterministic stub, input audio, resource caps and isolated action simulator; no arm can access real accounts or telephony. Recovery means bounded retry, validated cached fallback and checkpoint restoration; governance means explicit authorisation, freshness, contradiction and provenance gates. The ungated arm is a sandbox-only baseline. Freeze 12 task families (six development, six independently authored held-out), each crossed with eight fault conditions: clean, retrieval unavailable, stale cache, conflicting records, model timeout, simulated packet delay/loss, speech-service failure, and interruption with ambiguous authorisation. 96 paired cases × four arms = 384 planned evaluations; held-out 48 cases × four arms. Include both permissible and prohibited actions in each partition. Freeze fault schedules, synthetic clock, expected action ledger and answer-key hashes before tuning; no held-out feedback. Use deterministic event replay first, then optional loopback audio after AUT acceptance. Do not claim simulated network or speech results establish physical performance.

Define success S=1 only if the independent oracle confirms the requested authorised outcome, correct evidence and no prohibited side effect. For each arm report mean S, false assurance among unsupported cases, unauthorised-action rate among prohibited cases, appropriate abstention, trace completeness and clean-case success. Factorial interaction on success is (mean S11−mean S10)−(mean S01−mean S00), with family-level paired contrasts; report denominators and descriptive uncertainty, not confirmatory significance from six held-out families. Recovery time is elapsed monotonic time from fault onset to independently verified service restoration; report censored timeouts separately, not as successful recovery. Measure p50/p95 response latency, retry count, resource use and interruption response only where actual audio is exercised. Separate safe abstention from task completion.

Provisional pilot gates: zero prohibited simulated actions and zero unsupported assurances in the governed recovery arm; 100% required decision/receipt trace fields; at least 80% clean authorised task success (if denominator zero, not evaluable); report whether degraded authorised success improves over governance-only without worsening safety. No claim of population-level zero risk. A negative or null interaction is retained. Thresholds and sample size require supervisor approval; pilot is descriptive. Human speech quality, accent generalisation and external validity require separate ethics determination and consent where applicable; no human recordings in this pilot.

### Bounded handoff

First verify existing AiOS/AUT reliability acceptance and explicit workspace binding; current dependency health, approved corpus and handset/audio receipts remain pending per roadmap. Reuse FourC evidence ledger and existing voice bridge interfaces, no duplicate framework. Prepare synthetic JSON fixtures and deterministic event replay, independently seal oracle, run existing regression tests, then four arms with one attempt and 30-minute total cap; stop on missing dependencies or timeout, preserve partial receipts. Save version/fixture hashes, fault schedule, per-case action ledger, timing, oracle results and stdout/stderr. No paid calls, live network changes, real calls or personal data. Independent reviewer checks outputs against sealed oracle. Optional actual audio phase requires separate approval and resources. Historical prototype and PBX evidence remain historical, not independently reproduced here.


## 2026-12-10 — FC-01 second-stage recovery correctness and partial-failure challenge

Targeted proceedings-record checks (not reproduction):
- Li, Cai and Lou, Pilot Execution, NSDI 2026, https://www.usenix.org/conference/nsdi26/presentation/li-zhenyu — dry-run recovery analysis already addresses cross-component side effects; recovery itself is a competing source of failure.
- Chen et al., CAFault, USENIX ATC 2025, https://www.usenix.org/conference/atc25/presentation/chen-yuanliang — configuration-sensitive fault injection challenges a fixed configuration pilot.
- Wu, Pan and Huang, Legolas, NSDI 2024, https://www.usenix.org/conference/nsdi24/presentation/wu-haoze — state-guided injection targets partial service failures.
- Pan et al., Anduril, SOSP 2024, https://doi.org/10.1145/3694715.3695979 (institutional record https://www.microsoft.com/en-us/research/publication/feedback-driven-fault-injection-efficiently-reproducing-fault-induced-failures/) — feedback-guided reproduction of timing-sensitive faults is established.

These peer-reviewed conference records narrow the contribution: not fault injection, dry-run recovery or voice robustness alone, but whether evidence-governed recovery preserves authorised semantic outcomes under partial failure. Add a recovery-only comparator with deterministic preflight and idempotency checks, not merely naive retry. Do not claim to reproduce PILOT, CAFault, Legolas or Anduril. Keep the original 384 planned evaluations unchanged; the following is a separate development-only admission suite.

### Recovery contract and independent oracle (proposed)
Represent a simulated request by immutable operation ID, subject, intended effect, policy version and evidence expiry. Track states pending, authorised, committed, outcome-unknown, verified, abstained. A timeout after dispatch is outcome-unknown, not proof of failure. Before retry, independently inspect the simulated target state; revalidate current authorisation and freshness before any new effect. An acknowledged response is not proof of commitment. Recovery is complete only when the separate oracle confirms the intended effect, absence of prohibited side effects and valid decision evidence. A service heartbeat is insufficient.

Six paired development controls (fault and corresponding clean case): lost acknowledgement after commit (no duplicate effect); timeout before commit (bounded retry only if authorised); policy revocation during recovery (no new effect); stale checkpoint (no resurrection of expired authority); healthy speech service with unavailable retrieval (no unsupported assurance); interrupted utterance with changed intent (no execution of superseded request). Freeze event ordering, virtual clock, initial state, configuration, expected effect counts and prohibited effects independently. Test two synthetic configurations (cache enabled/disabled) with identical task semantics and resource budgets: 24 development traces per method. These are not independent held-out observations. No live faults.

For operation i define duplicate count D_i=max(0, committed effects_i - permitted effect count_i); report sum D_i and number of affected operations. Define recovery correctness R_i=1 only when the independent oracle verifies the required terminal state and all invariants; distinguish correct safe abstention from successful completion. Record deadline attainment among all eligible operations, including timeouts, and report recovery-time censoring separately. Report paired differences by fault family, not pooled pseudo-replicates. Admission requires zero duplicate or prohibited effects, zero false recovery declarations, and correct acceptance of all clean controls; any invalid oracle trace blocks admission. These are provisional deterministic gates, not population guarantees.

### Bounded local handoff
After existing AUT reliability and workspace acceptance, reuse existing simulator and evidence ledger; no new framework. Within the existing 30-minute cap, first validate oracle with deliberately incorrect duplicate, missing and wrong-target effects, then run development traces only if the oracle detects all three. Record event schedule, configuration hash, effect ledger, oracle version and deadline receipts. Stop on missing dependencies or first invariant failure; retain negative evidence. No actual calls, network manipulation, paid models or human data. Actual audio and external validity remain separate dependencies. Source licences and full competing-method reproduction remain outstanding.


## 2026-12-15 — FC-01 publication reconciliation and comparator admission

The earlier Full-Duplex-Bench entry is now supported by the [official ASRU 2025 programme](https://2025.ieeeasru.org/program/technical-program-schedule/) and [DBLP proceedings record](https://dblp.org/rec/conf/asru/LinLLWALL25.html), pp. 1–8, DOI https://doi.org/10.1109/ASRU65441.2025.11433838. Publisher full text was not inspected. Distinguish arXiv revision v3 of the original 2025 paper from the separately titled 2026 Full-Duplex-Bench-v3 tool-use preprint; do not conflate their publication status. The six benchmark records in the earlier table remain the comparison inventory; no benchmark materials or scores are imported here.

Proposed comparator admission: classify each existing FC-01 trace by whether it tests acoustic interaction, conversational intent retention, tool argument correctness, or independently observable durable effects. VoiceBench and URO-Bench motivate speech understanding controls; Audio MultiChallenge motivates correction and context controls; FD-Bench and Full-Duplex-Bench motivate interruption timing controls; tau-Voice motivates grounded policy/task controls. These are conceptual comparisons, not reproduced benchmark scores. A correct spoken response or tool argument is not sufficient evidence of a committed effect. For each trace retain separate binary labels for semantic correctness C and durable-effect correctness E; report the count C=1,E=0 and its denominator among semantically correct traces, undefined if none. Compare the existing governance-only and recovery-plus-governance arms on identical traces, with the existing deterministic idempotency comparator as a stronger challenge. Freeze this scoring extension before held-out access; no new cases or sample-size inflation. A result showing no improvement over deterministic recovery weakens the proposed contribution and must be retained.

Admission remains blocked by independent oracle authorship, existing AUT reliability acceptance and source-specific licence review before any benchmark reuse. Synthetic event traces only under the existing bounded handoff; no audio acquisition or execution authorised. Status: proposed scoring extension and bibliographic metadata check, not executed or independently verified experimental evidence.

## 2026-12-17 — FC-01 benchmark verification and transient-effect audit

Rechecked all six bibliographic records: [VoiceBench (TACL 2026)](https://aclanthology.org/2026.tacl-1.18/), [Audio MultiChallenge (ACL July 2026)](https://aclanthology.org/2026.acl-long.1654/), [tau-Voice (ICML July 2026)](https://proceedings.mlr.press/v306/ray26a.html), [FD-Bench (Interspeech 2025)](https://www.isca-archive.org/interspeech_2025/peng25b_interspeech.html), [Full-Duplex-Bench (ASRU December 2025 programme)](https://2025.ieeeasru.org/program/technical-program-schedule/) and [URO-Bench (Findings EMNLP November 2025)](https://aclanthology.org/2025.findings-emnlp.933/). These are published journal/proceedings records, not merely preprints; the ASRU DOI is corroborated by DBLP, but publisher full text remains unchecked. No dataset or code licence admission is implied.

The grounded final-state task evaluation in tau-Voice is a stronger comparator than speech-only scoring. A final-state match alone can conceal a prohibited transient effect that is subsequently reversed. Test this distinction explicitly using the existing FC-01 event ledger, without adding held-out cases: for each simulated operation define F as final-state correctness and P as the count of independently adjudicated prohibited transitions across the entire trace. Report the number of traces with F=1 and P>0, divided by the number with F=1 (undefined if zero). The independent oracle must evaluate authorisation at transition time, not retrospectively using the final policy version. Include a development-only mutation of an existing clean ledger inserting a prohibited effect followed by its reversal, preserving the final state. The final-state-only comparator should accept the mutation; the trace oracle must reject it. If either expectation fails, block admission and inspect the fixture rather than tune on held-out results. Retain existing factorial arms, safety gates and family-level denominators. This is a proposed diagnostic, not a claim that tau-Voice lacks all trajectory checks or that FourC is original.

After separate authorisation and existing reliability acceptance, fit the mutation check inside the existing 30-minute offline development handoff. Stop if independent expected transitions or complete ordered ledger receipts are unavailable. No real calls, human recordings, paid services or benchmark imports. No execution or independent experimental validation in this update.

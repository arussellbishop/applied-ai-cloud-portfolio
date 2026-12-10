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

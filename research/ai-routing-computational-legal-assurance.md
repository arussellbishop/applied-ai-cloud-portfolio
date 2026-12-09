# Computational Legal Assurance for AI Model Routing and Data Sovereignty

**Status (9 December 2026): research proposal and preliminary control design; not implemented or validated.**

## Research question
Can a versioned, uncertainty-aware policy engine prevent contractually prohibited AI data routing and produce independently verifiable decision evidence across heterogeneous model providers?

This extends the portfolio's Hybrid Legal AI and AI governance methods to model routing, without claiming that telecommunications rules apply to AI providers.

## Sources and legal distinctions
- [OpenRouter privacy policy](https://openrouter.ai/privacy) and [DPA](https://openrouter.ai/data-processing-agreement).
- [UK GDPR](https://www.legislation.gov.uk/eur/2016/679/contents), including Articles 5, 6, 9, 28, 32 and Chapter V as applicable.
- [Data Protection Act 2018](https://www.legislation.gov.uk/ukpga/2018/12/contents).
- [Data (Use and Access) Act 2025](https://www.legislation.gov.uk/ukpga/2025/18/contents).
- [ICO international transfers guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/international-transfers/).

Trigger: provider notification dated 9 December 2026 describes a privacy update effective 2 December and DPA changes effective 10 January 2027. Notification-derived requirements are preliminary; acquire authoritative versioned agreement texts, verify effective dates, applicability and statutory amendments before encoding. Contractual restrictions are distinct from statutory transfer requirements. Regional routing alone does not establish compliance; ZDR is not a guarantee of lawful processing.

## Proposed controls
| ID | Control |
|---|---|
| OR-001 | Endpoint and regional routing evidence |
| OR-002 | Personal data and jurisdiction classification |
| OR-003 | Sensitive and prohibited data |
| OR-004 | Zero data retention and feature restrictions |
| OR-005 | Provider and subprocessor terms |
| OR-006 | External tools and plugin disclosures |
| OR-007 | Logging and retention |
| OR-008 | International transfer safeguards |
| OR-009 | Purpose and lawful basis |
| OR-010 | Contract versions and effective dates |
| OR-011 | Failover preserving routing restrictions |
| OR-012 | Independent verification and evidence integrity |
| OR-013 | Legal and contractual change monitoring |
| OR-014 | Local processing and data minimisation |

## Architecture
Local classification -> versioned source-linked policy -> OPA/Rego decision -> independently checked routing enforcement -> minimised audit record. Use Z3 to check bounded rule consistency and invariants. Unknown, stale or contradictory material evidence yields ABSTAIN; confirmed prohibition yields DENY; PERMIT is limited to verified policy conditions, not a general legal compliance certificate. Apply the same gate to retries, fallback providers and external tools. No raw personal payloads in public evidence.

## Evaluation plan
Use synthetic cases first: UK personal data to US endpoint after effective date; unknown region; sensitive payload with ZDR disabled; external tool enabled; prohibited payload; verified permitted route; fallback bypass; stale agreement; contradictory metadata; and pre/post-effective-date distinctions. Test expected decisions, false permits, false denials, abstention, latency, provenance completeness and failover invariants. Compare a static routing baseline against versioned policy enforcement. Require independent legal review and technical verification before real-data trials.

## Development gates
1. Audit existing AiOS/AUT routing and policy components before adding code.
2. Capture authoritative sources with hashes, dates, clause references and applicability.
3. Implement synthetic fixtures, policy rules and formal checks.
4. Verify actual provider routing and tool boundaries without exposing personal data.
5. Publish sanitised reproducible evidence and limitations.

No production compliance, deployment, completed experiment or doctoral originality is claimed. No account upgrades or external configuration changes are authorised by this proposal.

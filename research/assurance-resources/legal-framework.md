# From a 5G alert to a regulatory review

UK research snapshot · 17 December 2026 · Synthetic cases only

**Question.** If a network alarm has a high anomaly score, what evidence allows a reviewer to assess the provider’s investigation? Start with [Regulation 6(2)(b)](https://www.legislation.gov.uk/uksi/2022/933/regulation/6#6-2-b). A model score can identify a lead. It cannot establish who investigated the event or how the provider responded.

## Which authority answers which question?

| Decision | Primary source and research use |
|---|---|
| What is the underlying duty? | Sections [1](https://www.legislation.gov.uk/ukpga/2021/31/section/1) and [2](https://www.legislation.gov.uk/ukpga/2021/31/section/2) of the Telecommunications (Security) Act 2021 amended the Communications Act 2003. Read [105A](https://www.legislation.gov.uk/ukpga/2003/21/section/105A) for prevention and risk management and [105C](https://www.legislation.gov.uk/ukpga/2003/21/section/105C) for response to compromise. An anomaly does not by itself establish a compromise. |
| Where do the specific measures come from? | The [original instrument](https://www.legislation.gov.uk/uksi/2022/933/pdfs/uksi_20220933_en.pdf) cites 105B, 105D and 402(3). Check the applicable revised text using the [index of all 16 regulations and Schedule](regulations.csv). Only Regulation 6 has a detailed worksheet here. |
| Who and when? | Check regulations 1, 2 and 16. Confirm the public network or service, provider role, facts at the event date and relevant functions or supplied equipment. Regulation 6(1) concerns network providers. Paragraphs 2–4 also cover service providers. Record why measures are appropriate and proportionate under paragraphs 1–2. |
| Is there an exemption? | Under [16(1)](https://www.legislation.gov.uk/uksi/2022/933/regulation/16), regulations 3–15 do not apply to qualifying micro-entities. Review the entire provision including its treatment of Companies Act 2006 s 384A. Never infer status from headcount alone. This conclusion does not dispose of separate statutory duties. |
| How should the Code be used? | See Communications Act 105E–105I in the [source register](sources.csv) and [Code v1.1](https://www.gov.uk/government/publications/revised-telecommunications-security-code-of-practice-2026-version-11/telecommunications-security-code-of-practice-2026-version-11) paragraphs 0.19–0.23 and 0.30. Relevant provisions in force matter to Ofcom and courts. A departure alone does not establish liability. Record any alternative approach and rationale. Tier 3 providers may adopt Code measures voluntarily. Check tier, effective dates and implementation schedules independently. |
| Is notification required? | Open a separate [105K](https://www.legislation.gov.uk/ukpga/2003/21/section/105K) assessment using [Ofcom guidance](https://www.ofcom.org.uk/internet-based-services/network-security/guidance-for-operators?language=en). Record the facts and timing for qualified review. The demonstrator neither decides reportability nor sends reports. Section 105M concerns Ofcom’s oversight. |

## Worked example and counterexamples

1. **Establish scope.** Assume a hypothetical public service provider, a reviewed non-exempt status and an event on 1 August 2026. Record the source version and reviewer. A private lab alone establishes none of those facts.
2. **Connect the evidence.** Use [Code v1.1](https://www.gov.uk/government/publications/revised-telecommunications-security-code-of-practice-2026-version-11/telecommunications-security-code-of-practice-2026-version-11) measure M16.22 to ask how an asset and its usual traffic were associated with the anomaly. Use M16.21 to examine assessment, investigation and response. The Code table links both measures to 6(2)(b). The [crosswalk](crosswalk.csv) selects examples from that table for each worksheet row. The selected links are non-exhaustive.
3. **Compare like with like.** In [cases 03 and 04](cases.csv), keep the provider and verified quality fixed. With an alert alone, request more evidence. With a linked investigation and disposition, refer the record for human review. Those three fields are a proposed research test. A reviewer must still assess timing, substance, reliability and proportionality.
4. **Challenge the result.** A complete-looking packet with contradictory timestamps needs escalation. A 2025 event needs the earlier Code reviewed. A missing provider classification leaves scope unresolved. Neither technical readiness nor an ISO mapping determines compliance.

## Reading the other measures

| Code measure | Evidence question |
|---|---|
| M16.04 | Is monitoring linked to a current asset inventory? |
| M16.12 | Can the relevant equipment logs be produced for audit over 13 months? |
| M16.14 | Do records capture access attempts and flag unauthorised attempts? |
| M16.16 | Are unexpected configuration changes detected by repeated automated comparisons? |
| M16.17 | Can each log be traced to equipment or a service? |
| M16.18 | Can log processing latency be reconstructed? The Code’s five-minute processing measure cannot substitute for the immediate manual-change alert requirement in 6(3)(c). |
| M16.21 | What action followed the anomaly and when? |
| M16.22 | What inventory and traffic baseline support the anomaly assessment? |

For 6(3)(e), test secure retention for at least 13 months of data needed for paragraph 1 or paragraph 3(a)–(c). Do not generalise this to all data. An archive setting cannot demonstrate retrieval or integrity.

## Boundaries and change control

Before any use of personal logs, assess purpose, lawful basis, minimisation, retention and security under UK GDPR Articles 5, 6 and 32 and relevant Data Protection Act 2018 provisions as amended. Check commencement of relevant Data (Use and Access) Act 2025 changes. Refer any interception, access-authority or communications privacy issue for separate analysis. These areas and case law remain outside the executable model. No real subscriber logs belong in this pack.

Use the [review record](review-record.csv) for a new scenario. Preserve the old record when a source changes. Compare versions, identify affected clauses and cases, rerun tests and obtain independent legal review before upgrading any claim. ISO references in the [worksheet](evidence.csv) are candidate comparisons pending licensed review.

[Run the examples](README.md) · [Research protocol](protocol.md)

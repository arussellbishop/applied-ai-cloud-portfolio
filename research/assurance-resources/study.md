# When an alert is insufficient

**A reproducible methods note for UK telecommunications security research**  
Adrian Peter Russell-Bishop · Draft for supervisor review · 17 December 2026

## Abstract

Can an anomaly score tell a reviewer that an investigation is documented? We constructed two records with identical flow features. Both scored 0.90. One supplied an alert alone, while the second also supplied an investigation and its disposition. Only the second met the proposed evidence rule. Ten deliberately selected cases demonstrate how missing context changes routing. The result is a counterexample to using a score alone for this task. Estimating real-world error rates requires independent labels and representative sampling.

## Research setting

[Regulation 6(2)(b)](https://www.legislation.gov.uk/uksi/2022/933/regulation/6#6-2-b) motivates a narrowly scoped task. A reviewer asks whether a case packet is ready for substantive examination. Both an investigation and its outcome are useful research fields. Their presence does not establish the adequacy of the investigation. See the [legal analysis](legal-framework.md) and [Code crosswalk](crosswalk.csv).

[Arp and colleagues](https://www.usenix.org/conference/usenixsecurity22/presentation/arp) motivate scrutiny of evaluation design in security ML. [Geifman and El-Yaniv](https://arxiv.org/abs/1705.08500) motivate reporting what proportion of cases a selective system handles alongside its errors. [LegalRuleML](https://www.oasis-open.org/standard/legalruleml-core-specification-version-1-0-oasis-standard/) provides a reference point for representing rules and exceptions. The present implementation uses a small Python decision procedure. The connection between these research areas is a question for systematic review.

## Design

The [training file](flow-training.csv) contains twelve invented examples with two binary indicators, a traffic burst and an unusual peer. A Bernoulli naive Bayes classifier uses class frequencies and add-one smoothing. Given both indicators, the two class likelihoods are 0.75² and 0.25². Equal priors produce 0.90. Reversing both indicators gives 0.10. The score has no empirical calibration. The training rows deliberately repeat patterns.

The [ten development cases](experiment.csv) use two distinct indicator combinations. The target is eligibility for the next human review stage. For this exercise, an unsupported referral means that a method refers a case with a different authored route. A missed referral means it holds back a case labelled ready. No one should suppress an incident investigation based on these labels.

| Routing method | Referred out of 10 | Unsupported among referred | Missed among 2 ready |
|---|---:|---:|---:|
| Score at least 0.80 | 9 | 8/9 | 1/2 |
| All three evidence fields present | 9 | 7/9 | 0/2 |
| Context and evidence checks | 2 | 0/2 | 0/2 |

The contextual method refers seven fewer packets than either comparator. In case I it retains evidence despite a low anomaly score. In case J it requires review of a future legal version. The [machine-readable report](reference.json) records each route, missing fields, candidate legal references and input digests.

## What the checks establish

The [Z3 comparison](formal.py) asks whether Python disagrees with a separate conjunction of seven Boolean inputs. It enumerates all 128 combinations for one fixed public service scenario and one clause. A positive witness checks that referral is reachable. Removing the disposition requirement from the specification produces a detectable mismatch. The reduced model contrasts a valid date with one future date, verified with untrusted records, scope confirmed with unknown, exemption absent with present, and all subsets of the three fields. It does not model every calendar date, Code measure or reason for withholding referral.

The examples and expected routes share a design. The ten cases are neither independent samples nor a validation cohort. No significance test, confidence interval, compliance conclusion or model superiority claim follows. Agreement with the Boolean specification cannot validate the legal interpretation. No 5G-NIDD data were used in this experiment. [Earlier derivative results](../hybrid-legal-ai-5g.md) address a different classification task.

## Reproduction and next experiment

[Run the suite](README.md) and compare the results with the committed record. The [doctoral proposal](proposal.md) specifies the independent test required before making effectiveness claims. Real provider records, qualified adjudication, OPA equivalence and external replication remain outstanding.

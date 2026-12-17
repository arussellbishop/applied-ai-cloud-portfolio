"""Run from any working directory. Inputs are invented counterexamples."""
import hashlib
import json
import sys
from check import ROOT, rows
from legal_review import assess

FEATURES = ("burst", "unusual_peer")
INPUTS = ("check.py legal_review.py reproduce.py evidence.csv sources.csv crosswalk.csv "
          "cases.csv challenge.csv experiment.csv flow-training.csv").split()


def score(flow, training):
    """Bernoulli naive Bayes with add-one smoothing and empirical priors."""
    weights = []
    for label in ("0", "1"):
        group = [r for r in training if r["anomaly"] == label]
        if not group:
            raise ValueError("Both classes required")
        weight = len(group) / len(training)
        for key in FEATURES:
            if flow[key] not in ("0", "1"):
                raise ValueError(key)
            count = sum(r[key] == flow[key] for r in group)
            weight *= (count + 1) / (len(group) + 2)
        weights.append(weight)
    return round(weights[1] / sum(weights), 6)


def experiment():
    training = rows("flow-training.csv")
    packets = rows("cases.csv") + rows("challenge.csv")
    cases = {r["id"]: r for r in packets}
    if len(cases) != len(packets):
        raise ValueError("Ambiguous evidence IDs")
    links = {r["clause"]: r for r in rows("crosswalk.csv")}
    rules = {r["clause"]: r for r in rows("evidence.csv")}
    outputs = []
    for event in rows("experiment.csv"):
        case = cases[event["evidence_id"]]
        clause = case["clause"]
        link = links[clause]
        required = set(rules[clause]["required_fields"].split("|"))
        missing = sorted(required - set(case["present"].split("|")))
        probability = score(event, training)
        decision, context = assess(case, event["event_date"], event["micro"], event["tier"])
        outputs.append(dict(id=event["id"], evidence=case["id"], score=probability,
                            score_only=probability >= 0.8, fields_only=not missing,
                            contextual=decision == "HUMAN_REVIEW", decision=decision,
                            missing=missing, code_context=context, source=link["statutory_text"],
                            candidate_measures=link["selected_measures"],
                            expected=event["expected"]))
    summary = {}
    for arm in ("score_only", "fields_only", "contextual"):
        selected = [r for r in outputs if r[arm]]
        summary[arm] = dict(referred=len(selected),
                            unsupported=sum(r["expected"] != "HUMAN_REVIEW" for r in selected),
                            missed=sum(not r[arm] and r["expected"] == "HUMAN_REVIEW"
                                       for r in outputs))
    return dict(scope="synthetic development examples only", results=outputs,
                summary=summary, sha256={p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
                                        for p in INPUTS})


if __name__ == "__main__":
    result = experiment()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--verify"]:
        if rendered != (ROOT / "reference.json").read_text():
            sys.exit("Record changed. Inspect inputs and outputs before updating the reference.")
        print(result["summary"])
    elif sys.argv[1:]:
        sys.exit("Usage: python3 reproduce.py [--verify]")
    else:
        print(rendered, end="")

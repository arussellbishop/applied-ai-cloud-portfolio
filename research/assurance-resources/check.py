"""Offline evidence routing examples. No legal decisions or live inputs."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def route(rule, case):
    if case["quality"] != "verified":
        return {"stale": "REFRESH", "conflict": "ESCALATE"}.get(
            case["quality"], "ABSTAIN")
    provider = case["provider"]
    if provider not in ("network", "service") or case["scope_confirmed"] != "yes":
        return "CHECK_SCOPE"
    if rule["scope"] not in ("either", provider):
        return "CHECK_SCOPE"
    missing = set(rule["required_fields"].split("|")) - set(case["present"].split("|"))
    return "REQUEST_EVIDENCE" if missing else "HUMAN_REVIEW"


def check():
    sources = rows("sources.csv")
    ids = {s["id"] for s in sources}
    evidence = rows("evidence.csv")
    rules = {r["clause"]: r for r in evidence}
    cases = rows("cases.csv")
    if len(ids) != len(sources) or not {"R6", "CODE", "DATA"} <= ids:
        raise ValueError("Check source identifiers")
    if len(rules) != len(evidence) or len(rules) != 10:
        raise ValueError("Check worksheet coverage")
    for rule in evidence:
        if not set(rule["comparison_sources"].split("|")) <= ids:
            raise ValueError(rule["clause"])
    if {c["clause"] for c in cases} != set(rules):
        raise ValueError("Fixture coverage changed")
    for case in cases:
        result = route(rules[case["clause"]], case)
        if result != case["expected"]:
            raise ValueError((case["id"], result, case["expected"]))
    print(f"{len(ids)} references, {len(rules)} rows, {len(cases)} synthetic checks passed")


if __name__ == "__main__":
    check()

"""Route synthetic records for review. Scope and evidence quality are supplied facts."""
from datetime import date
from check import route, rows

COMMENCEMENT = date(2022, 10, 1)
CODE_ISSUED = date(2026, 7, 14)
SNAPSHOT = date(2026, 12, 17)


def assess(case, event_date, micro_status, tier):
    """Return two independent labels for evidence and Code context."""
    try:
        event = date.fromisoformat(event_date)
    except (TypeError, ValueError):
        return "CHECK_DATE", "UNRESOLVED"
    if event < COMMENCEMENT or event > SNAPSHOT:
        return "CHECK_LAW_VERSION", "UNRESOLVED"
    if case.get("quality") != "verified":
        return route({}, case) if "quality" in case else "ABSTAIN", "UNRESOLVED"
    rules = {r["clause"]: r for r in rows("evidence.csv")}
    rule = rules.get(case.get("clause"))
    if rule is None:
        return "UNMAPPED", "UNRESOLVED"
    provider = case.get("provider")
    if (case.get("scope_confirmed") != "yes" or provider not in ("network", "service")
            or rule["scope"] not in ("either", provider)):
        return "CHECK_SCOPE", "UNRESOLVED"
    if micro_status == "yes":
        return "REVIEW_REG16_EXEMPTION", "UNRESOLVED"
    if micro_status != "no":
        return "CHECK_REG16", "UNRESOLVED"
    if event < CODE_ISSUED:
        context = "CHECK_EARLIER_CODE"
    elif tier == "3":
        context = "VOLUNTARY_CODE"
    elif tier in ("1", "2"):
        context = "CHECK_MEASURE_DATES"
    else:
        context = "CHECK_TIER"
    return route(rule, dict(case, present=case.get("present") or "")), context


if __name__ == "__main__":
    cases = {c["id"]: c for c in rows("cases.csv")}
    for record in rows("review-record.csv"):
        case = cases[record["evidence_ids"]]
        print(record["record_id"], *assess(case, record["event_date"],
                                            record["micro_status"], record["tier"]))

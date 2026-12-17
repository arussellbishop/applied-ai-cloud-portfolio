"""Change one synthetic investigation packet interactively in a terminal."""
import argparse
from legal_review import assess
from reproduce import score, rows

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--quality", choices=["verified", "stale", "conflict", "untrusted"], default="verified")
parser.add_argument("--alert-only", action="store_true")
parser.add_argument("--micro", choices=["yes", "no", "unknown"], default="no")
parser.add_argument("--tier", choices=["1", "2", "3", "unknown"], default="2")
parser.add_argument("--date", default="2026-08-01")
parser.add_argument("--low-score", action="store_true")
args = parser.parse_args()
case = next(c for c in rows("cases.csv") if c["id"] == ("03" if args.alert_only else "04"))
case["quality"] = args.quality
bit = "0" if args.low_score else "1"
print("Invented flow score:", score(dict(burst=bit, unusual_peer=bit), rows("flow-training.csv")))
print("Supplied evidence:", case["present"])
print("Evidence route and Code context:", *assess(case, args.date, args.micro, args.tier))
print("6(2)(b) | Candidate Code measures M16.21 and M16.22 | No compliance verdict")

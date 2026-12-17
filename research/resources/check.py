"""Validate the register and reconcile private collector receipts offline."""
import csv
import hashlib
import json
import re
from collect import ROOT, STORE


def checked(item):
    folder = STORE / item
    log = folder / "receipts.jsonl"
    if not log.is_file():
        return False
    for line in reversed(log.read_text().splitlines()):
        r = json.loads(line)
        digest = r.get("sha256", "")
        if r.get("id") != item or not re.fullmatch("[a-f0-9]{64}", digest):
            continue
        for suffix in (".pdf", ".xml"):
            p = folder / (digest + suffix)
            if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == digest:
                return True
    return False


if __name__ == "__main__":
    with (ROOT / "register.csv").open() as stream:
        records = list(csv.DictReader(stream))
    ids = set()
    for row in records:
        key = row["id"]
        if not re.fullmatch("[A-Za-z0-9-]+", key) or key in ids:
            raise ValueError(key)
        ids.add(key)
        status = row["local_status"]
        if status.startswith("ACQUIRED") and row["evidence_or_next_check"] == "Pending":
            raise ValueError("Missing evidence for " + key)
        if checked(key):
            status = "ACQUIRED_LOCAL_REVIEW_PENDING"
        print(key, status)

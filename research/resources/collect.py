"""Offline validation by default. Fetch selected public documents only on request."""
import argparse
import csv
import datetime
import hashlib
import json
import os
from pathlib import Path
import urllib.request
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
STORE = Path.home() / ".local/share/aios/research-sources"
HOSTS = {"www.legislation.gov.uk", "www.etsi.org", "www.ofcom.org.uk",
         "www.supremecourt.uk", "www.itu.int"}


def fetch(row):
    link = row["url"]
    xml = row["category"] == "Legislation"
    if xml:
        link = link.removesuffix("/contents") + "/data.xml"
    elif row["id"] == "ISO27011":
        link = "https://www.itu.int/rec/dologin_pub.asp?id=T-REC-X.1051-202306-I%21%21PDF-E&lang=e&type=items"
    elif row["source_access"] != "public PDF":
        return
    if urlsplit(link).hostname not in HOSTS:
        raise ValueError("Review publisher domain")
    with urllib.request.urlopen(link, timeout=45) as response:
        if urlsplit(response.url).hostname not in HOSTS or not response.url.startswith("https://"):
            raise ValueError("Review redirect")
        data = response.read(64000001)
    if len(data) > 64000000:
        raise ValueError("Size limit")
    if xml:
        if not ET.fromstring(data).tag.endswith("}Legislation"):
            raise ValueError("Check legislation XML structure")
    elif not data.startswith(b"%PDF-") or b"%%EOF" not in data[-2048:]:
        raise ValueError("Check PDF response")
    digest = hashlib.sha256(data).hexdigest()
    folder = STORE / row["id"]
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / (digest + (".xml" if xml else ".pdf"))
    if not dest.exists():
        with dest.open("xb") as out:
            out.write(data)
    if hashlib.sha256(dest.read_bytes()).hexdigest() != digest:
        raise ValueError("Stored digest mismatch")
    receipt = dict(id=row["id"], url=link, sha256=digest, status="REVIEW_REQUIRED",
                   retrieved=datetime.datetime.now(datetime.timezone.utc).isoformat())
    with (folder / "receipts.jsonl").open("a") as out:
        print(json.dumps(receipt), file=out)
    print(row["id"], digest)


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    with (ROOT / "register.csv").open(encoding="utf8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    seen = set()
    studies = set()
    for r in rows:
        key = r["id"]
        if not key.replace("-", "").isalnum() or key in seen or None in r or not all(r.values()):
            raise ValueError(key)
        if not r["url"].startswith("https://") or not urlsplit(r["url"]).hostname:
            raise ValueError(key)
        seen.add(key)
        studies.update(r["studies"].split("|"))
    if studies != set("CL-01 FM-01 AV-01 GA-01 FC-01 CD-01".split()):
        raise ValueError("Check project coverage")
    print(len(seen), "unique entries across", len(studies), "studies")
    failures = 0
    if args.fetch:
        for r in rows:
            try:
                fetch(r)
            except (OSError, ValueError, ET.ParseError) as exc:
                print(r["id"], "UNRESOLVED", exc)
                failures += 1
    raise SystemExit(1 if failures else 0)

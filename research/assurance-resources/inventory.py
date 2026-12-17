"""Local read-only CSV receipt. No rows, paths or individual labels are emitted."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


def inventory(path):
    start = path.stat()
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader, [])
        keys = [name.strip().casefold() for name in header]
        if not keys or len(set(keys)) != len(keys) or "" in keys:
            raise ValueError("Missing or ambiguous header")
        index = keys.index("label") if "label" in keys else None
        counts = Counter()
        total = 0
        for row in reader:
            if len(row) != len(header):
                raise ValueError(f"Unexpected width at record {total + 1}")
            if index is not None:
                counts[row[index]] += 1
                if len(counts) > 1000:
                    raise ValueError("Unexpected Label cardinality")
            total += 1
    end = path.stat()
    if any(getattr(start, k) != getattr(end, k)
           for k in ("st_ino", "st_dev", "st_mtime_ns", "st_size")):
        raise ValueError("File changed during inventory")
    return dict(sha256=digest.hexdigest(), bytes=end.st_size, rows=total,
                columns=len(header), header=header,
                label_frequencies_descending=sorted(counts.values(), reverse=True),
                historical_dimensions_match=(total, len(header)) == (1215890, 52),
                excluded_baseline_candidates=[h for h, k in zip(header, keys)
                                              if k in ("seq", "offset")],
                status="local derivative inventory only")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    print(json.dumps(inventory(parser.parse_args().csv), indent=2))

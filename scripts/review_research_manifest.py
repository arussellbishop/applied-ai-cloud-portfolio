#!/usr/bin/env python3
"""Controlled research CSV manifest checker and explicit review recorder."""
from __future__ import annotations
import argparse, csv, hashlib, json, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def inspect_csv(path: Path) -> tuple[list[str], str]:
    with path.open(encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        header = next(rows, None)
        if not header:
            raise ValueError("empty CSV")
        for row in rows:
            if len(row) != len(header):
                raise ValueError("row/header length mismatch")
            if any(cell.lstrip().startswith(("=", "+", "-", "@")) or
                   any(ch in cell for ch in ("\\x00", "\\r", "\\n")) for cell in row):
                raise ValueError("unsafe spreadsheet cell")
    return header, hashlib.sha256(path.read_bytes()).hexdigest()

def research_csvs(root: Path) -> list[Path]:
    return sorted((root / "research").rglob("*.csv"))

def load_manifest(root: Path) -> dict:
    path = root / "scripts" / "reviewed_research.json"
    return json.loads(path.read_text(encoding="utf-8"))

def check(root: Path = ROOT) -> list[str]:
    manifest = load_manifest(root)
    issues = []
    actual = set()
    for path in research_csvs(root):
        rel = path.relative_to(root).as_posix()
        actual.add(rel)
        try:
            header, digest = inspect_csv(path)
        except (OSError, UnicodeError, csv.Error, ValueError) as exc:
            issues.append(f"{rel}: invalid CSV ({exc})")
            continue
        record = manifest.get(rel)
        if not record:
            issues.append(f"{rel}: missing reviewed manifest entry")
        elif record.get("header") != header:
            issues.append(f"{rel}: reviewed header differs")
        elif record.get("sha256") != digest:
            issues.append(f"{rel}: reviewed SHA-256 differs")
    for rel in sorted(set(manifest) - actual):
        issues.append(f"{rel}: manifest entry has no repository CSV")
    return issues

def record(root: Path, relative: str, reviewer: str, reviewed_on: str, replace: bool) -> None:
    path = (root / relative).resolve(strict=True)
    if path.parent not in (root / "research").resolve().parents and (root / "research").resolve() not in path.parents:
        raise SystemExit("refusing path outside research/")
    if path.suffix.lower() != ".csv":
        raise SystemExit("only research CSV files may be recorded")
    manifest = load_manifest(root)
    key = path.relative_to(root).as_posix()
    if key in manifest and not replace:
        raise SystemExit("entry already exists; use --replace only after review")
    header, digest = inspect_csv(path)
    manifest[key] = {"header": header, "sha256": digest,
                     "reviewed_by": reviewer, "reviewed_on": reviewed_on}
    target = root / "scripts" / "reviewed_research.json"
    temp = target.with_suffix(".json.tmp")
    temp.write_text(json.dumps(dict(sorted(manifest.items())), indent=2) + "\n", encoding="utf-8")
    temp.replace(target)

def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--record")
    ap.add_argument("--reviewer")
    ap.add_argument("--reviewed-on", default=date.today().isoformat())
    ap.add_argument("--replace", action="store_true")
    args = ap.parse_args(argv)
    if args.record:
        if not args.reviewer:
            ap.error("--reviewer is required with --record")
        record(ROOT, args.record, args.reviewer, args.reviewed_on, args.replace)
    issues = check(ROOT)
    if issues:
        print("\n".join(issues))
        return 1
    print(f"research manifest passed ({len(research_csvs(ROOT))} CSV files)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

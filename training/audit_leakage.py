#!/usr/bin/env python3
"""Unified leakage audit for GGWB-Cartographer training stages.

Reads per-split event lists (JSON or CSV) and reports kept overlaps
between splits and against earlier stages, separately for image-hash
matches and event-ID/GPS matches. A missing source list is reported
as null with status "MISSING_SOURCE" -- never as 0, because an absent
list proves nothing.

Event list format (JSON): a list of objects, or an object with an
"events" list. Each event needs an identifier field ("event_id",
"id" or "gps") and/or a hash field ("hash", "image_hash" or
"sha256"). CSV input uses the same column names.

Usage:
    python training/audit_leakage.py \
        --train train.json --validation val.json --test test.json \
        [--earlier earlier_stage.json ...] \
        [--excluded excluded.json] [--out audit.json]

Exit code is non-zero if any kept overlap is non-zero or any required
source is missing.
"""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ID_FIELDS = ("event_id", "id", "gps", "gravityspy_id")
HASH_FIELDS = ("hash", "image_hash", "sha256")
MISSING = "MISSING_SOURCE"


def _pick(event, fields):
    for field in fields:
        value = event.get(field)
        if value is not None and str(value) != "":
            return str(value)
    return None


def load_events(path):
    """Return (ids, hashes) lists, or None if the source is missing."""
    if path is None:
        return None
    p = Path(path)
    if not p.is_file():
        return None
    if p.suffix.lower() == ".csv":
        with p.open(newline="", encoding="utf-8") as fh:
            events = list(csv.DictReader(fh))
    else:
        data = json.loads(p.read_text(encoding="utf-8"))
        events = data["events"] if isinstance(data, dict) else data
    ids = [v for v in (_pick(e, ID_FIELDS) for e in events) if v]
    hashes = [v for v in (_pick(e, HASH_FIELDS) for e in events) if v]
    return ids, hashes


def _overlap(a, b):
    if a is None or b is None:
        return None
    return len(set(a) & set(b))


def audit(train, validation, test, earlier=(), excluded=None):
    """Build the audit report dict from loaded (ids, hashes) tuples.

    Any argument may be None to signal a missing source list.
    """
    splits = {"train": train, "validation": validation, "test": test}
    report = {"sources": {}, "status": "OK"}
    for name, loaded in splits.items():
        report["sources"][name] = (
            {"status": MISSING, "events": None}
            if loaded is None
            else {"status": "OK", "events": max(len(loaded[0]), len(loaded[1]))}
        )
    earlier_ids, earlier_hashes, earlier_missing = [], [], False
    for loaded in earlier:
        if loaded is None:
            earlier_missing = True
        else:
            earlier_ids += loaded[0]
            earlier_hashes += loaded[1]
    report["sources"]["earlier_stages"] = (
        {"status": MISSING, "events": None}
        if earlier_missing
        else {"status": "OK", "events": max(len(earlier_ids), len(earlier_hashes))}
    )

    def part(loaded, index):
        return None if loaded is None else loaded[index]

    pairs = [("train_val", train, validation),
             ("train_test", train, test),
             ("val_test", validation, test)]
    for label, a, b in pairs:
        report[f"kept_hash_overlap_{label}"] = _overlap(part(a, 1), part(b, 1))
        report[f"kept_id_overlap_{label}"] = _overlap(part(a, 0), part(b, 0))
    kept_ids = [i for loaded in splits.values() if loaded for i in loaded[0]]
    kept_hashes = [h for loaded in splits.values() if loaded for h in loaded[1]]
    any_missing = any(v is None for v in splits.values())
    report["kept_hash_overlap_earlier_stages"] = (
        None if any_missing or earlier_missing
        else _overlap(kept_hashes, earlier_hashes)
    )
    report["kept_id_overlap_earlier_stages"] = (
        None if any_missing or earlier_missing
        else _overlap(kept_ids, earlier_ids)
    )
    report["duplicate_hashes_within_kept"] = (
        None if any_missing
        else sum(c - 1 for c in Counter(kept_hashes).values() if c > 1)
    )
    if excluded is None:
        report["excluded_count"] = None
        report["excluded_ids"] = None
        report["excluded_status"] = MISSING
    else:
        report["excluded_count"] = max(len(excluded[0]), len(excluded[1]))
        report["excluded_ids"] = sorted(set(excluded[0]))
        report["excluded_status"] = "OK"

    kept_values = [v for k, v in report.items() if k.startswith("kept_")]
    if any(v is None for v in kept_values):
        report["status"] = MISSING
    elif any(v != 0 for v in kept_values) or report["duplicate_hashes_within_kept"]:
        report["status"] = "OVERLAP_FOUND"
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train")
    parser.add_argument("--validation")
    parser.add_argument("--test")
    parser.add_argument("--earlier", action="append", default=[])
    parser.add_argument("--excluded")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    report = audit(
        load_events(args.train),
        load_events(args.validation),
        load_events(args.test),
        earlier=[load_events(p) for p in args.earlier],
        excluded=load_events(args.excluded),
    )
    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0 if report["status"] == "OK" else 1


if __name__ == "__main__":
    sys.exit(main())

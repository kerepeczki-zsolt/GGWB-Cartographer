#!/usr/bin/env python3
"""Recount the H1 Power_Line candidate pools (audit 2026-12-27).

Usage:
    python3 exp/h1_powerline_candidates.py <candidate-list.json>

The candidate list is the local rare-class audit output built from
Zenodo 13904422 volunteer classifications plus Panoptes metadata
(not committed: large, CC BY-NC-ND source). Each row needs keys
osztaly, tipus, gravityspy_id, ifo, era. Disjointness is checked
against every training/*/dataset_manifest.json in this repo.
Qualifying bar: human consensus, consensus_n >= 5,
consensus_frac >= 0.70, detector H1, disjoint from all manifests.
"""
import collections
import glob
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(path):
    rows = json.load(open(path))
    used = set()
    for f in glob.glob(os.path.join(REPO, "training/*/dataset_manifest.json")):
        for e in json.load(open(f))["events"]:
            used.add(e["gravityspy_id"])
    pools = collections.Counter()
    disjoint = collections.Counter()
    qualifying = 0
    for r in rows:
        if r["osztaly"] != "Power_Line" or r["ifo"] != "H1":
            continue
        pools[r["tipus"]] += 1
        if r["gravityspy_id"] in used:
            continue
        disjoint[(r["tipus"], r["era"])] += 1
        frac = r.get("konszenzus_frac")
        n = r.get("konszenzus_n")
        if (r["tipus"] == "onkentes_konszenzus_uj"
                and isinstance(frac, (int, float)) and frac >= 0.70
                and isinstance(n, (int, float)) and n >= 5):
            qualifying += 1
    print("H1 Power_Line pools:", dict(pools))
    print("Disjoint from stage manifests:", dict(disjoint))
    print("Qualifying unused H1 consensus events:", qualifying)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1]))

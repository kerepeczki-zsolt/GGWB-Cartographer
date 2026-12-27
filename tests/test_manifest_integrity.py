"""Manifest integrity: committed stage manifests must stay identical to
the hash-identified inventory, and kept split overlaps recomputed from
the committed manifests alone must stay zero.

This guards the evidence chain against silent drift: if a manifest in
the repository changes, either its SHA-256 stops matching
audit_log/2026-12-27-score-and-manifest-archive.json, or the kept
overlap recomputation below stops returning zero.
"""
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "audit_log" / "2026-12-27-score-and-manifest-archive.json"
STAGES = ("o4-v8", "o4-v9", "o4-masodlagos")
FILES = ("dataset_manifest.json", "cache_meta.json")


def _inventory():
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    return {item["id"]: item for item in data["items"]}


def test_committed_manifests_match_inventory_digests():
    inventory = _inventory()
    for stage in STAGES:
        for name in FILES:
            path = ROOT / "training" / stage / name
            raw = path.read_bytes()
            item = inventory[f"stage/{stage}/{name}"]
            assert len(raw) == item["bytes"], f"{stage}/{name} size drift"
            assert hashlib.sha256(raw).hexdigest() == item["sha256"], (
                f"{stage}/{name} digest drift")


def _kept_splits(stage):
    manifest = json.loads(
        (ROOT / "training" / stage / "dataset_manifest.json")
        .read_text(encoding="utf-8"))
    cache_meta = json.loads(
        (ROOT / "training" / stage / "cache_meta.json")
        .read_text(encoding="utf-8"))
    leakage = json.loads(
        (ROOT / "training" / stage / "leakage_checks.json")
        .read_text(encoding="utf-8"))
    excluded = set(leakage["excluded_indices"])
    hashes = cache_meta["image_sha256"]
    splits = {}
    for index, event in enumerate(manifest["events"]):
        if index in excluded:
            continue
        entry = splits.setdefault(event["split"], {"ids": set(),
                                                    "hashes": set()})
        entry["ids"].add(event["gravityspy_id"])
        if index < len(hashes) and hashes[index]:
            per_event = hashes[index]
            if isinstance(per_event, list):
                entry["hashes"].update(h for h in per_event if h)
            else:
                entry["hashes"].add(per_event)
    return splits


def test_kept_split_overlaps_recompute_to_zero():
    for stage in STAGES:
        splits = _kept_splits(stage)
        assert len(splits) >= 3, f"{stage}: unexpected splits {sorted(splits)}"
        for a, b in itertools.combinations(sorted(splits), 2):
            assert not (splits[a]["ids"] & splits[b]["ids"]), (
                f"{stage}: kept id overlap {a}/{b}")
            assert not (splits[a]["hashes"] & splits[b]["hashes"]), (
                f"{stage}: kept hash overlap {a}/{b}")


def test_inventory_records_o3v5_manifests_not_in_repo():
    # o3-v5 manifests stay outside the repository (size limit); the
    # inventory must keep identifying them so the archive copy can be
    # verified, and no partial copy may appear in the repo unnoticed.
    inventory = _inventory()
    for name in FILES:
        item = inventory[f"stage/o3-v5/{name}"]
        assert item["status"] == "PRESENT_LOCAL"
        assert not (ROOT / "training" / "o3-v5" / name).exists()

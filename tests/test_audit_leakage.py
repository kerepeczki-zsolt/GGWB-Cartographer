# -*- coding: utf-8 -*-
"""Tests for training/audit_leakage.py with synthetic event lists."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "training"))

from audit_leakage import audit, load_events, main  # noqa: E402


def ev(*pairs):
    return ([p[0] for p in pairs], [p[1] for p in pairs])


def test_clean_splits_pass():
    report = audit(
        ev(("e1", "h1"), ("e2", "h2")),
        ev(("e3", "h3")),
        ev(("e4", "h4")),
        earlier=[ev(("e0", "h0"))],
        excluded=ev(("e9", "h9")),
    )
    assert report["status"] == "OK"
    assert report["kept_hash_overlap_train_test"] == 0
    assert report["kept_id_overlap_earlier_stages"] == 0
    assert report["duplicate_hashes_within_kept"] == 0
    assert report["excluded_count"] == 1
    assert report["excluded_ids"] == ["e9"]


def test_hash_and_id_overlap_counted_separately():
    # Same image hash under a different event ID, and same ID with a
    # different hash: the two match types must not be conflated.
    report = audit(
        ev(("e1", "h1"), ("e2", "h2")),
        ev(("e3", "h3")),
        ev(("e9", "h1"), ("e2", "h7")),
    )
    assert report["kept_hash_overlap_train_test"] == 1
    assert report["kept_id_overlap_train_test"] == 1
    assert report["status"] == "OVERLAP_FOUND"


def test_missing_source_is_null_never_zero():
    report = audit(ev(("e1", "h1")), None, ev(("e4", "h4")))
    assert report["kept_hash_overlap_train_val"] is None
    assert report["kept_id_overlap_val_test"] is None
    assert report["duplicate_hashes_within_kept"] is None
    assert report["sources"]["validation"]["status"] == "MISSING_SOURCE"
    assert report["status"] == "MISSING_SOURCE"


def test_duplicate_hashes_within_kept():
    report = audit(ev(("e1", "h1"), ("e2", "h1")), ev(("e3", "h3")), ev(("e4", "h4")))
    assert report["duplicate_hashes_within_kept"] == 1
    assert report["status"] == "OVERLAP_FOUND"


def test_cli_exit_codes_and_json_csv_input(tmp_path):
    train = tmp_path / "train.json"
    train.write_text(json.dumps([{"event_id": "e1", "hash": "h1"}]), encoding="utf-8")
    val = tmp_path / "val.csv"
    val.write_text("event_id,hash\ne2,h2\n", encoding="utf-8")
    test = tmp_path / "test.json"
    test.write_text(json.dumps({"events": [{"gps": "123.5", "sha256": "h3"}]}),
                    encoding="utf-8")
    assert load_events(str(val)) == (["e2"], ["h2"])
    assert load_events(str(tmp_path / "nope.json")) is None
    assert main(["--train", str(train), "--validation", str(val),
                 "--test", str(test)]) == 0
    # Missing test list must fail, not silently pass as zero overlap.
    assert main(["--train", str(train), "--validation", str(val)]) == 1

"""Web-atlas v2 gates: schema, explicit N/A, JSON/HTML version match,
slice separation, no external dependencies or trackers."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "web"))

from validate_atlas import validate  # noqa: E402

INDEX = json.loads((ROOT / "web/gallery-index.json").read_text("utf-8"))
SCHEMA = json.loads((ROOT / "web/card-schema.json").read_text("utf-8"))
HTML = (ROOT / "web/index.html").read_text("utf-8")


def test_atlas_validates():
    assert validate(INDEX, HTML, SCHEMA) == []


def test_card_counts_and_slices():
    assert INDEX["card_count"] == 105
    counts = {}
    for card in INDEX["cards"]:
        counts[card["slice"]] = counts.get(card["slice"], 0) + 1
    assert counts == {
        "internal_sample": 20,
        "internal_random": 40,
        "selected_gallery": 30,
        "measurement_open_set": 15,
    }


def test_missing_metadata_is_explicit_na():
    for card in INDEX["cards"]:
        for field in ("gps_time", "frequency_scale", "licence"):
            assert card[field] == "N/A"
        assert "cache preview" in card["image_kind"]


def test_version_mismatch_fails():
    broken = HTML.replace(INDEX["commit_sha"], "0" * 40)
    assert validate(INDEX, broken, SCHEMA)


def test_no_external_dependencies():
    for marker in ("http://", "https://", "src=\"//", "google-analytics"):
        assert marker not in HTML


def test_limitations_visible():
    for text in ("63.0%", "16.2%", "0/75", "NOT a blind test",
                 "Cite / Archive"):
        assert text in HTML


def test_gap_reason_codes_and_manifest_date():
    codes = {"missing_in_source", "not_recorded_at_export", "schema_gap"}
    for card in INDEX["cards"]:
        assert isinstance(card["provenance_gaps"], dict)
        assert set(card["provenance_gaps"].values()) <= codes
        for field in ("gps_time", "q_value", "frequency_scale", "licence"):
            assert card[field] == "N/A"
            assert field in card["provenance_gaps"]
        # Manifest calendar date recovered for every card; it is
        # not a GPS time and gps_time stays explicit N/A.
        assert len(card["event_date"]) == 10
        assert card["manifest_stage"] in ("o4-v9", "o4-masodlagos")


def test_exports_and_checksums():
    jsonl = (ROOT / "web/gallery-manifest.jsonl").read_text("utf-8")
    lines = [l for l in jsonl.splitlines() if l.strip()]
    assert len(lines) == 105
    first = json.loads(lines[0])
    assert first["card_id"] == INDEX["cards"][0]["card_id"]
    sums = (ROOT / "web/SHA256SUMS").read_text("utf-8").splitlines()
    assert len(sums) == 111  # 6 exports + 105 cards
    assert INDEX["atlas_commit"] in HTML
    assert "52134297454" in INDEX["ci_status"]

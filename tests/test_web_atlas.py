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

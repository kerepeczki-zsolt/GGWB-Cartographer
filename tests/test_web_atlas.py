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
        for field in ("gps_time", "frequency_scale", "licence"):
            assert card[field] == "N/A"
            assert field in card["provenance_gaps"]
        # Q value recovered from Panoptes subject metadata for
        # every card; GPS time is absent from that metadata and
        # from the Zenodo classification fields, so it stays N/A.
        assert isinstance(card["q_value"], float) and card["q_value"] > 0
        assert "q_value" not in card["provenance_gaps"]
        assert card["panoptes_id"].isdigit()
        assert "CC BY-NC-ND 4.0" in card["licence_note"]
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
    assert len(sums) == 113  # 8 exports + 105 cards
    # SHA256SUMS covers the JSONL manifest and every card image
    # without listing itself (no circular reference), and the
    # export hashes verify against the committed files.
    import hashlib
    entries = dict(line.split("  ", 1)[::-1] for line in sums)
    assert "web/gallery-manifest.jsonl" in entries
    assert "web/SHA256SUMS" not in entries
    for name, digest in entries.items():
        if name.startswith("web/"):
            raw = (ROOT / name).read_bytes()
            assert hashlib.sha256(raw).hexdigest() == digest, name
    card_digests = {c["card_sha256"] for c in INDEX["cards"]}
    listed = {d for n, d in entries.items() if n.startswith("card:")}
    assert listed == card_digests
    assert INDEX["atlas_commit"] in HTML
    assert "52134297454" in INDEX["ci_status"]


def test_stop_banner_filters_classifier_comparison():
    for text in ("Csatorna- és GPS-kapcsolat nélkül itt megáll a fizikai",
                 "f-epoch", "f-disputed", "f-gps", "f-licence",
                 "f-locked", "f-q-min", "f-q-max", "f-reset",
                 "Instant Gravity Spy classifier view",
                 "blind-test lock", "verified=false",
                 "Mixed/70Hz-suspect", "annotator_id",
                 "Comparison: model vs human vs previous run",
                 "99/105", "59/88", "Live coverage",
                 "no server-side authentication",
                 "No fake protection is claimed"):
        assert text in HTML, text
    pages = (ROOT / "web/PAGES_DECISION.md").read_text("utf-8")
    assert "Pages NOT enabled" in pages
    assert "CC BY-NC-ND 4.0" in pages and "CC BY 4.0" in pages


def test_classifier_gates_locked_verified_export():
    # blind-test locked slices are excluded from free labelling
    assert "clLockedSlices" in HTML
    assert "selected_gallery" in HTML and "measurement_open_set" in HTML
    # new annotations default to unverified
    assert "verified: false" in HTML
    # annotation export carries GPS N/A reason code and manifest reference
    for text in ("gps_time: c.gps_time", "gps_reason_code",
                 "source_manifest_digest: c.source_manifest_digest",
                 "release_tag: c.release_tag"):
        assert text in HTML, text


def test_channel_lexicon_descriptive_only():
    assert "Csak leírás — nem diagnosztikai bizonyíték" in HTML
    assert "unverified_no_aux" in HTML
    for text in ("lexicon_ref", "channel_family_hint",
                 "diagnostic_status", "mains/magnetic",
                 "seismic/mirror-motion", "detector-state/noise-level"):
        assert text in HTML, text
    lex = json.loads((ROOT / "web/channel-lexicon.json").read_text("utf-8"))
    assert lex["diagnostic_status"] == "unverified_no_aux"
    assert lex["lexicon_version"] == "frozen-2026-12-28"

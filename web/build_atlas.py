#!/usr/bin/env python3
"""Build the GGWB web-atlas v2 static gallery from the eye-check packs.

Reads the three stamped HTML sample packs, extracts every card into a
machine-readable index (web/gallery-index.json) with mandatory
provenance metadata, and renders a dependency-free static page
(web/index.html) with client-side filters. Missing metadata is
written explicitly as "N/A"; silent absence is a validation error
(see web/validate_atlas.py).

Usage:
    python3 web/build_atlas.py PACK_DIR

PACK_DIR holds szemrevetelezes-mintacsomag.html,
szemrevetelezes-bizonytalan.html and szemrevetelezes-veletlen.html.
The generated files are committed; rebuilding must reproduce them
byte-for-byte from the same packs.
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

RELEASE_TAG = "archive-2026-12-27"
COMMIT_SHA = "d991755b2e0894f562b446ef03243e2493580d93"
ARCHIVE_ZIP_SHA256 = (
    "34fb7ce68588621bf13b642bf84bfb723433a293b958dafa4b56551d9b810f30"
)
MODEL = "model-O4-v9.pt"
NA = "N/A"

# Slice taxonomy. Every card belongs to exactly one slice; slices are
# never merged in the UI. Badges state the honest scope.
SLICES = {
    "internal_sample": {
        "label": "Internal eye-check sample (20)",
        "badge": "already-measured material, NOT a blind test",
    },
    "internal_random": {
        "label": "Random calibration sample (40)",
        "badge": "already-measured material, NOT a blind test",
    },
    "selected_gallery": {
        "label": "Selected error and uncertainty gallery (45)",
        "badge": "selected worst/uncertain cases, NOT representative",
    },
    "measurement_open_set": {
        "label": "Measurement slice, unseen classes (15 of 75)",
        "badge": "open-set: classes never seen in training, 0/75",
    },
}

SUMMARY_SLICES = [
    {
        "slice": "closed_set",
        "label": "Closed-set performance",
        "badge": "reused test material, NOT a blind test",
        "text": "o4-v9 test 373/382, secondary 37/43. The test shares "
        "369 events with the o4-v8 test.",
    },
    {
        "slice": "ablation",
        "label": "OOD ablation (exp/ablation-ood)",
        "badge": "experimental branch, archive untouched",
        "text": "No arm beats the recorded directing baseline "
        "(rejection 63.0%, known recognition 83.1%, high-confidence "
        "error 16.2%). Closed thresholding 16.0%/34.2%, temperature "
        "scaling 15.7%/34.2%, density OOD head 14.5% high-confidence "
        "error at 74.8% known recognition.",
    },
    {
        "slice": "measurement_open_set",
        "label": "Measurement open-set block",
        "badge": "out-of-scope / unseen classes",
        "text": "0/75 on classes never seen in training. Reported "
        "separately from closed-set metrics, never merged.",
    },
]


def confidence_band(conf):
    if conf is None:
        return NA
    if conf < 0.5:
        return "<0.50"
    if conf < 0.8:
        return "0.50-0.80"
    if conf < 0.9:
        return "0.80-0.90"
    if conf < 0.99:
        return "0.90-0.99"
    return "0.99-1.00"


def base_card(slice_name, source_pack):
    return {
        "release_tag": RELEASE_TAG,
        "commit_sha": COMMIT_SHA,
        "source_manifest_digest": ARCHIVE_ZIP_SHA256,
        "model": MODEL,
        "model_id": MODEL,
        "q_value": NA,
        "card_sha256": NA,
        "provenance_gaps": ["gps_time", "frequency_scale", "licence",
                            "q_value"],
        "slice": slice_name,
        "source_pack": source_pack,
        "event_id": NA,
        "detector": NA,
        "epoch": NA,
        "gps_time": NA,
        "frequency_scale": NA,
        "licence": NA,
        "image_kind": "cache preview (first spectrogram-cache view, "
        "3 channels as RGB), NOT a full-resolution Q-transform",
        "true_label": NA,
        "predicted_label": NA,
        "confidence": None,
        "confidence_band": NA,
        "correct": None,
        "confusion_pair": NA,
        "image": NA,
    }


def finish(card):
    if card["image"] != NA:
        import base64
        raw = base64.b64decode(card["image"].split(",", 1)[1])
        card["card_sha256"] = hashlib.sha256(raw).hexdigest()
    card["confidence_band"] = confidence_band(card["confidence"])
    if card["true_label"] != NA and card["predicted_label"] != NA:
        card["correct"] = card["true_label"] == card["predicted_label"]
        card["confusion_pair"] = (
            f"{card['true_label']} -> {card['predicted_label']}"
        )
    return card


def parse_internal_sample(text):
    cards = []
    pat = re.compile(
        r'<div class="card (ok|bad)">\s*<img src="(data:image/png;base64,[^"]+)"[^>]*>'
        r".*?<b>([^<]+)</b> → tipp: <b>([^<]+)</b><br>\s*"
        r"bizalom: ([\d.]+)% · (találat|tévedés)<br>\s*"
        r"<small>([^·<]+) · (H1|L1) · ([^·<]+) · index \d+</small>",
        re.S,
    )
    for m in pat.finditer(text):
        c = base_card("internal_sample", "szemrevetelezes-mintacsomag.html")
        c["image"] = m.group(2)
        c["true_label"] = m.group(3).strip()
        c["predicted_label"] = m.group(4).strip()
        c["confidence"] = round(float(m.group(5)) / 100.0, 4)
        c["event_id"] = m.group(7).strip()
        c["detector"] = m.group(8)
        c["epoch"] = m.group(9).strip()
        cards.append(finish(c))
    return cards


def parse_selected_gallery(text):
    cards = []
    pat = re.compile(
        r'<div class="card (ok|bad)">\s*<img src="(data:image/png;base64,[^"]+)"[^>]*>'
        r".*?Valódi címke: <b>([^<]+)</b><br>\s*"
        r"Tipp: <b>([^<]+)</b> \(([\d.]+)%\)<br>"
        r"(?:\s*Második tipp: [^<]+<br>)?\s*"
        r"Esemény: ([^·<]+) · (H1|L1) · ([^·<]+) · halmaz: ([^<]+)</p>",
        re.S,
    )
    for m in pat.finditer(text):
        dataset = m.group(9).strip()
        slice_name = (
            "measurement_open_set"
            if "measurement" in dataset
            else "selected_gallery"
        )
        c = base_card(slice_name, "szemrevetelezes-bizonytalan.html")
        c["image"] = m.group(2)
        c["true_label"] = m.group(3).strip()
        c["predicted_label"] = m.group(4).strip()
        c["confidence"] = round(float(m.group(5)) / 100.0, 4)
        c["event_id"] = m.group(6).strip()
        c["detector"] = m.group(7)
        c["epoch"] = m.group(8).strip()
        c["dataset"] = dataset
        cards.append(finish(c))
    return cards


def parse_random_sample(text):
    cards = []
    pat = re.compile(
        r'<div class="card (ok|bad)">\s*<img src="(data:image/png;base64,[^"]+)"[^>]*>'
        r".*?<b>([^<]+)</b> \((test|secondary), (H1|L1), ([^)]+)\)<br>\s*"
        r"Valódi: ([^<]+)<br>Tipp: ([^<]+)<br>Bizalom: ([\d.]+)<br>\s*"
        r"(Találat|TÉVEDÉS)",
        re.S,
    )
    for m in pat.finditer(text):
        c = base_card("internal_random", "szemrevetelezes-veletlen.html")
        c["image"] = m.group(2)
        c["event_id"] = m.group(3).strip()
        c["dataset"] = "o4-v9/" + m.group(4)
        c["detector"] = m.group(5)
        c["epoch"] = m.group(6).strip()
        c["true_label"] = m.group(7).strip()
        c["predicted_label"] = m.group(8).strip()
        c["confidence"] = float(m.group(9))
        cards.append(finish(c))
    return cards


def build(pack_dir):
    pack_dir = Path(pack_dir)
    parsers = [
        ("szemrevetelezes-mintacsomag.html", parse_internal_sample, 20),
        ("szemrevetelezes-bizonytalan.html", parse_selected_gallery, 45),
        ("szemrevetelezes-veletlen.html", parse_random_sample, 40),
    ]
    cards = []
    for name, parser, expected in parsers:
        text = (pack_dir / name).read_text(encoding="utf-8")
        if RELEASE_TAG not in text or COMMIT_SHA not in text:
            raise SystemExit(f"{name}: version stamp missing or mismatched")
        got = parser(text)
        if len(got) != expected:
            raise SystemExit(f"{name}: parsed {len(got)} cards, want {expected}")
        cards.extend(got)
    for i, c in enumerate(cards):
        c["card_id"] = f"card-{i:03d}"
    for c in cards:
        c["provenance_note"] = (
            "N/A fields are source gaps: not recorded at pack "
            "generation time, not zero values."
        )
    index = {
        "schema_version": 1,
        "release_tag": RELEASE_TAG,
        "commit_sha": COMMIT_SHA,
        "source_manifest_digest": ARCHIVE_ZIP_SHA256,
        "model": MODEL,
        "model_id": MODEL,
        "q_value": NA,
        "card_sha256": NA,
        "provenance_gaps": ["gps_time", "frequency_scale", "licence",
                            "q_value"],
        "slices": SLICES,
        "summary_slices": SUMMARY_SLICES,
        "card_count": len(cards),
        "cards": [
            {k: v for k, v in c.items() if k != "image"} | {
                "image_status": "embedded in index.html"
                if c["image"] != NA else NA
            }
            for c in cards
        ],
    }
    return index, cards


def render_html(index, cards):
    data = json.dumps(
        {"index": index, "images": {c["card_id"]: c["image"] for c in cards}},
        ensure_ascii=False,
    )
    template = Path(__file__).with_name("atlas_template.html").read_text(
        encoding="utf-8"
    )
    stamp = (
        f"Release: {RELEASE_TAG} | Source commit: {COMMIT_SHA} | "
        f"Model: {MODEL} | Archive SHA-256: {ARCHIVE_ZIP_SHA256}"
    )
    return template.replace("__VERSION_STAMP__", html.escape(stamp)).replace(
        "__ATLAS_DATA__", data.replace("</", "<\\/")
    )


def main(argv):
    if len(argv) != 2:
        raise SystemExit(__doc__)
    index, cards = build(argv[1])
    here = Path(__file__).parent
    (here / "gallery-index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    (here / "index.html").write_text(render_html(index, cards), encoding="utf-8")
    import csv, io
    buf = io.StringIO()
    fields = [k for k in index["cards"][0] if k != "provenance_gaps"]
    w = csv.DictWriter(buf, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    for c in index["cards"]:
        w.writerow(c)
    (here / "gallery-index.csv").write_text(buf.getvalue(), encoding="utf-8")
    bib = (
        "@misc{ggwb_cartographer_archive_2026_12_27,\n"
        "  title = {GGWB-Cartographer score and manifest archive},\n"
        f"  howpublished = {{GitHub Release {RELEASE_TAG}}},\n"
        f"  note = {{Source commit {COMMIT_SHA}; archive SHA-256 "
        f"{ARCHIVE_ZIP_SHA256}; model {MODEL}}},\n"
        "  year = {2026}\n}\n"
    )
    (here / "CITATION.bib").write_text(bib, encoding="utf-8")
    digest = hashlib.sha256(
        (here / "gallery-index.json").read_bytes()
    ).hexdigest()
    print(f"cards={len(cards)} gallery-index.json sha256={digest}")


if __name__ == "__main__":
    main(sys.argv)

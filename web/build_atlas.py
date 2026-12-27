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
ATLAS_COMMIT = "52683aa4ff6ce568ee17a28d70b6493102ffafac"
ATLAS_VERSION = "web-atlas-v2"
CI_STATUS = ("CI success on feat/web-atlas-v2 at " + ATLAS_COMMIT +
             " (Python 3.11 and 3.12, run 52134297454)")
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
        "panoptes_id": NA,
        "licence_note": (
            "Preview images come from Zooniverse Panoptes subjects; "
            "subject metadata carries no licence field. The Gravity "
            "Spy volunteer-classifications dataset (Zenodo "
            "10.5281/zenodo.13904422) is CC BY-NC-ND 4.0 and the "
            "updated training set (Zenodo 10.5281/zenodo.1476551) "
            "is CC BY 4.0, but neither licence is asserted for "
            "these preview images, so licence stays N/A."
        ),
        "card_sha256": NA,
        "provenance_gaps": {
            "gps_time": "missing_in_source",
            "q_value": "missing_in_source",
            "frequency_scale": "not_recorded_at_export",
            "licence": "missing_in_source",
        },
        "slice": slice_name,
        "source_pack": source_pack,
        "event_id": NA,
        "detector": NA,
        "epoch": NA,
        "gps_time": NA,
        "event_date": NA,
        "manifest_stage": NA,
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


def load_manifest_events(manifest_dir):
    """Event metadata from stage manifests, keyed by gravityspy_id.

    Manifests record a calendar date (YYYYMMDD) but no GPS time,
    no Q value and no frequency scale; those stay explicit N/A
    with a missing_in_source / not_recorded_at_export reason code.
    """
    events = {}
    if manifest_dir is None:
        return events
    manifest_dir = Path(manifest_dir)
    for stage in ("o4-v9", "o4-masodlagos"):
        path = manifest_dir / stage / "dataset_manifest.json"
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for ev in data.get("events", []):
            events.setdefault(ev["gravityspy_id"], (stage, ev))
    return events


def load_panoptes_provenance():
    """Q values from the committed Panoptes metadata snapshot.

    web/panoptes-provenance.json records, per gravityspy_id, the
    panoptes_id and q_value read from the public Panoptes subjects
    API on 2026-12-27, verified against card event_id, event_date
    and detector. The same metadata carries no GPS/event time and
    no licence, so gps_time and licence stay explicit N/A.
    """
    path = Path(__file__).with_name("panoptes-provenance.json")
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8")).get("subjects", {})


def enrich(cards, manifest_dir):
    events = load_manifest_events(manifest_dir)
    panoptes = load_panoptes_provenance()
    for c in cards:
        hit = events.get(c["event_id"])
        if hit:
            stage, ev = hit
            c["manifest_stage"] = stage
            date = str(ev.get("date") or "")
            if len(date) == 8 and date.isdigit():
                c["event_date"] = f"{date[:4]}-{date[4:6]}-{date[6:]}"
        sub = panoptes.get(c["event_id"])
        if sub and str(sub.get("date")) == c["event_date"].replace("-", "") \
                and sub.get("ifo") == c["detector"]:
            c["panoptes_id"] = str(sub["panoptes_id"])
            c["q_value"] = float(sub["q_value"])
            c["provenance_gaps"].pop("q_value", None)
    return cards


def build(pack_dir, manifest_dir=None):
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
    enrich(cards, manifest_dir)
    for i, c in enumerate(cards):
        c["card_id"] = f"card-{i:03d}"
    for c in cards:
        c["provenance_note"] = (
            "N/A fields carry a reason code in provenance_gaps "
            "(missing_in_source / not_recorded_at_export / "
            "schema_gap); they are not zero values. event_date is "
            "the manifest calendar date, not a GPS time. q_value "
            "comes from Panoptes subject metadata "
            "(web/panoptes-provenance.json); that metadata and the "
            "Zenodo volunteer-classifications fields carry no GPS "
            "time, so gps_time stays N/A."
        )
    index = {
        "schema_version": 2,
        "atlas_version": ATLAS_VERSION,
        "atlas_commit": ATLAS_COMMIT,
        "ci_status": CI_STATUS,
        "rebuild_cli": "python3 web/build_atlas.py PACK_DIR [TRAINING_DIR]",
        "validate_cli": "python3 web/validate_atlas.py",
        "checksum_file": "web/SHA256SUMS",
        "release_tag": RELEASE_TAG,
        "commit_sha": COMMIT_SHA,
        "source_manifest_digest": ARCHIVE_ZIP_SHA256,
        "model": MODEL,
        "model_id": MODEL,
        "q_value": NA,
        "panoptes_id": NA,
        "licence_note": (
            "Preview images come from Zooniverse Panoptes subjects; "
            "subject metadata carries no licence field. The Gravity "
            "Spy volunteer-classifications dataset (Zenodo "
            "10.5281/zenodo.13904422) is CC BY-NC-ND 4.0 and the "
            "updated training set (Zenodo 10.5281/zenodo.1476551) "
            "is CC BY 4.0, but neither licence is asserted for "
            "these preview images, so licence stays N/A."
        ),
        "card_sha256": NA,
        "provenance_gaps": {
            "gps_time": "missing_in_source",
            "q_value": "missing_in_source",
            "frequency_scale": "not_recorded_at_export",
            "licence": "missing_in_source",
        },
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
        f"Model: {MODEL} | Archive SHA-256: {ARCHIVE_ZIP_SHA256} | "
        f"Atlas: {ATLAS_VERSION} at {ATLAS_COMMIT}"
    )
    return template.replace("__VERSION_STAMP__", html.escape(stamp)).replace(
        "__ATLAS_DATA__", data.replace("</", "<\\/")
    )


def main(argv):
    if len(argv) not in (2, 3):
        raise SystemExit(__doc__)
    manifest_dir = argv[2] if len(argv) == 3 else (
        Path(__file__).resolve().parent.parent / "training")
    index, cards = build(argv[1], manifest_dir)
    here = Path(__file__).parent
    (here / "gallery-index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    (here / "index.html").write_text(render_html(index, cards), encoding="utf-8")
    import csv, io
    buf = io.StringIO()
    fields = [k for k in index["cards"][0] if k != "provenance_gaps"] + ["provenance_gap_codes"]
    w = csv.DictWriter(buf, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    for c in index["cards"]:
        row = dict(c)
        row["provenance_gap_codes"] = ";".join(
            f"{k}={v}" for k, v in sorted(c["provenance_gaps"].items()))
        w.writerow(row)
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
    with open(here / "gallery-manifest.jsonl", "w", encoding="utf-8") as fh:
        for c in index["cards"]:
            fh.write(json.dumps(c, ensure_ascii=False, sort_keys=True) + "\n")
    sums = []
    for name in ("gallery-index.json", "gallery-index.csv",
                 "gallery-manifest.jsonl", "CITATION.bib",
                 "card-schema.json", "panoptes-provenance.json",
                 "index.html"):
        sums.append(f"{hashlib.sha256((here / name).read_bytes()).hexdigest()}"
                    f"  web/{name}")
    for c in index["cards"]:
        sums.append(f"{c['card_sha256']}  card:{c['card_id']}:{c['event_id']}")
    (here / "SHA256SUMS").write_text("\n".join(sums) + "\n", encoding="utf-8")
    digest = hashlib.sha256(
        (here / "gallery-index.json").read_bytes()
    ).hexdigest()
    print(f"cards={len(cards)} gallery-index.json sha256={digest}")


if __name__ == "__main__":
    main(sys.argv)

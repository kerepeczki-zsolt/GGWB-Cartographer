#!/usr/bin/env python3
"""Validate web/gallery-index.json against web/card-schema.json and
check that web/index.html carries the same version stamp.

Fails (exit 1) on: missing/empty metadata (silent absence), unknown
slice, confidence out of range, correct/confusion mismatch, or a
JSON/HTML version mismatch. No third-party dependencies.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
NA = "N/A"


def validate(index, html_text, schema):
    errors = []
    required = schema["required"]
    slices = set(schema["properties"]["slice"]["enum"])
    for key in ("release_tag", "commit_sha", "source_manifest_digest"):
        if index.get(key) not in html_text:
            errors.append(f"version mismatch: {key} not in index.html")
    if index.get("card_count") != len(index.get("cards", [])):
        errors.append("card_count does not match cards length")
    seen_slices = set()
    for card in index.get("cards", []):
        cid = card.get("card_id", "?")
        for field in required:
            if field not in card:
                errors.append(f"{cid}: missing field {field}")
            elif card[field] == "":
                errors.append(f"{cid}: empty field {field} (use N/A)")
        if card.get("slice") not in slices:
            errors.append(f"{cid}: unknown slice {card.get('slice')}")
        seen_slices.add(card.get("slice"))
        conf = card.get("confidence")
        if conf is not None and not (0.0 <= conf <= 1.0):
            errors.append(f"{cid}: confidence out of range {conf}")
        if card.get("release_tag") != index.get("release_tag"):
            errors.append(f"{cid}: release_tag mismatch with index")
        if card.get("commit_sha") != index.get("commit_sha"):
            errors.append(f"{cid}: commit_sha mismatch with index")
        if card.get("source_manifest_digest") != index.get(
            "source_manifest_digest"
        ):
            errors.append(f"{cid}: manifest digest mismatch with index")
        gaps = card.get("provenance_gaps")
        if not isinstance(gaps, dict):
            errors.append(f"{cid}: provenance_gaps must be a reason-code map")
        else:
            for field, code in gaps.items():
                if code not in ("missing_in_source",
                                "not_recorded_at_export", "schema_gap"):
                    errors.append(f"{cid}: bad gap code {field}={code}")
                if card.get(field) != NA:
                    errors.append(f"{cid}: gap field {field} is not N/A")
            for field in ("gps_time", "q_value", "frequency_scale",
                          "licence"):
                if card.get(field) == NA and field not in gaps:
                    errors.append(f"{cid}: N/A {field} lacks reason code")
        true, pred = card.get("true_label"), card.get("predicted_label")
        if true != NA and pred != NA:
            if card.get("correct") != (true == pred):
                errors.append(f"{cid}: correct flag mismatch")
            if card.get("confusion_pair") != f"{true} -> {pred}":
                errors.append(f"{cid}: confusion_pair mismatch")
    missing = slices - seen_slices
    if missing:
        errors.append(f"slices with no cards: {sorted(missing)}")
    return errors


def main():
    index = json.loads((HERE / "gallery-index.json").read_text("utf-8"))
    schema = json.loads((HERE / "card-schema.json").read_text("utf-8"))
    html_text = (HERE / "index.html").read_text("utf-8")
    errors = validate(index, html_text, schema)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"atlas OK: {index['card_count']} cards, "
          f"release {index['release_tag']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

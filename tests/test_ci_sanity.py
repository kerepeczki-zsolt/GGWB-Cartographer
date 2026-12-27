"""Torch-free numerical sanity gate (CI blind-spot narrowing).

Runs in CI without torch and fails on silent label_map swaps,
class-order drift, spectrogram-constant drift, or input-scaling
drift in the golden fixture. It does not replace the torch
golden-inference test; it covers what can be checked without it.
"""
import base64
import hashlib
import json
import pathlib
import zlib

import numpy as np

from ggwb.spectrogram import (BLOCK_TIME, CLIM, FRANGE, QRANGE,
                              SAMPLE_FREQUENCY, WINDOWS)

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _json(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def test_label_map_agrees_everywhere():
    fixture = _json("tests/golden_inference.json")
    classes = fixture["classes"]
    assert len(classes) == 23 and len(set(classes)) == 23
    for rel in ("training/o4-v9/dataset_manifest.json",
                "training/o4-masodlagos/dataset_manifest.json"):
        assert _json(rel)["classes23"] == classes, rel
    manifest = _json("models/manifest.json")
    entry = next(e for e in manifest
                 if e["file"] == fixture["model_file"])
    assert entry["expected_metadata"]["classes"] == classes
    assert entry["sha256"] == fixture["model_sha256"]
    # Expected predictions must be labels of this exact ordering.
    for top1, top3 in zip(fixture["expected_top1"],
                          fixture["expected_top3"]):
        assert top1 in classes and top3[0] == top1
        assert all(c in classes for c in top3)


def test_spectrogram_constants_frozen():
    assert WINDOWS == [0.5, 1.0, 2.0, 4.0]
    assert FRANGE == (10, 2048)
    assert QRANGE == (4, 64)
    assert CLIM == (0, 25.5)
    assert SAMPLE_FREQUENCY == 16384
    assert BLOCK_TIME == 64


def test_golden_input_scaling_frozen():
    fixture = _json("tests/golden_inference.json")
    assert fixture["input_shape"] == [4, 12, 48, 56]
    assert fixture["input_dtype"] == "uint8"
    raw = zlib.decompress(
        base64.b64decode(fixture["inputs_zlib_base64"]))
    x = np.frombuffer(raw, dtype=np.uint8).reshape(
        fixture["input_shape"])
    assert int(x.min()) == 1 and int(x.max()) == 253
    # Recorded 2026-12-27 from the frozen fixture; a preprocessing
    # or scaling change moves these and must fail here first.
    assert abs(float(x.mean()) - 90.88582744295636) < 1e-9
    assert abs(float(x.std()) - 69.00271537913694) < 1e-9
    channel_means = x.mean(axis=(0, 2, 3))
    expected = [111.1878, 76.2054, 92.0286, 108.7826, 70.9473,
                91.9792, 108.2036, 69.3737, 91.9904, 109.376,
                69.3702, 91.1853]
    np.testing.assert_allclose(channel_means, expected, atol=1e-3)
    scaled = x.astype(np.float64) / 255.0
    assert 0.0 < float(scaled.min()) < float(scaled.max()) < 1.0


def test_model_digest_matches_encoded_weights():
    fixture = _json("tests/golden_inference.json")
    manifest = _json("models/manifest.json")
    entry = next(e for e in manifest
                 if e["file"] == fixture["model_file"])
    data = base64.b64decode(
        (ROOT / entry["encoded"]).read_text(encoding="ascii"))
    assert len(data) == entry["bytes"]
    assert hashlib.sha256(data).hexdigest() == entry["sha256"]

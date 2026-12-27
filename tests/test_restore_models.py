"""Metadata verification must never unpickle checkpoint content."""
import io
import pickle
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "models"))
import restore_models


def fake_checkpoint(payload):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("model/data.pkl", pickle.dumps(payload))
    return buf.getvalue()


ENTRY = {"expected_metadata": {
    "top_level_keys": ["state_dict", "classes", "mean", "std", "seed"],
    "state_dict_keys": ["head.1.weight"],
    "classes": ["Blip", "Tomte"],
    "mean": None, "std": None,
    "run": "O4", "stage": 9, "seed": 20261218,
    "provenance": "volunteer_consensus"}}

PAYLOAD = {"state_dict": {"head.1.weight": 1}, "classes": ["Blip", "Tomte"],
           "mean": [0.1], "std": [0.2], "seed": 20261218,
           "run": "O4", "stage": 9, "provenance": "volunteer_consensus"}


def test_metadata_ok_except_unrecorded_mean_std():
    problems = restore_models.check_metadata(ENTRY, fake_checkpoint(PAYLOAD))
    assert problems and all("unverified" in p for p in problems)


def test_metadata_mismatch_is_hard_failure():
    bad = dict(PAYLOAD, seed=1, classes=["Blip"])
    problems = restore_models.check_metadata(ENTRY, fake_checkpoint(bad))
    assert any("seed" in p and "unverified" not in p for p in problems)
    assert any("classes" in p and "unverified" not in p for p in problems)


def test_non_checkpoint_rejected():
    problems = restore_models.check_metadata(ENTRY, b"not a zip")
    assert problems and "not a readable" in problems[0]

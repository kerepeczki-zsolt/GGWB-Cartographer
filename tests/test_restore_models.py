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


def _uni(text):
    raw = text.encode("utf-8")
    return b"X" + len(raw).to_bytes(4, "little") + raw


def tensor_checkpoint(shape=(2, 3), classes=("Blip", "Tomte")):
    """Hand-built pickle stream with a torch-style tensor rebuild.

    Built byte by byte so no torch (and no unpickling) is involved:
    state_dict {'head.1.weight': FloatStorage tensor of `shape`},
    classes list, mean/std keys, seed/run/stage/provenance scalars.
    """
    dims = b"".join(b"K" + bytes([d]) for d in shape)
    stream = (
        b"\x80\x02}("
        + _uni("state_dict") + b"}(" + _uni("head.1.weight")
        + b"ctorch._utils\n_rebuild_tensor_v2\n"
        + b"(( " .replace(b" ", b"")  # MARK MARK
        + _uni("storage") + b"ctorch\nFloatStorage\n" + _uni("0")
        + _uni("cpu") + b"K\x06tQ"          # storage tuple + BINPERSID
        + b"K\x00(" + dims + b"t"           # offset, size tuple
        + b")\x89"                          # stride (), requires_grad False
        + b"}tR"                            # backward hooks {}, REDUCE
        + b"u"                              # SETITEMS state_dict
        + _uni("classes") + b"]("
        + b"".join(_uni(c) for c in classes) + b"e"
        + _uni("mean") + b"]K\x01a" + _uni("std") + b"]K\x01a"
        + _uni("seed") + b"Jb)5\x01"  # 20261218 little-endian
        + _uni("run") + _uni("O4")
        + _uni("stage") + b"K\x09"
        + _uni("provenance") + _uni("volunteer_consensus")
        + b"u."
    )
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("model/data.pkl", stream)
    return buf.getvalue()


TENSOR_ENTRY = {"expected_metadata": dict(
    ENTRY["expected_metadata"],
    tensors={"head.1.weight": {"shape": [2, 3], "dtype": "float32"}})}


def test_tensor_shape_dtype_and_class_order_verified():
    problems = restore_models.check_metadata(
        TENSOR_ENTRY, tensor_checkpoint())
    assert problems and all("unverified" in p for p in problems), problems


def test_tensor_shape_mismatch_is_hard_failure():
    problems = restore_models.check_metadata(
        TENSOR_ENTRY, tensor_checkpoint(shape=(3, 2)))
    assert any("tensor head.1.weight" in p and "unverified" not in p
               for p in problems)


def test_class_order_mismatch_is_hard_failure():
    problems = restore_models.check_metadata(
        TENSOR_ENTRY, tensor_checkpoint(classes=("Tomte", "Blip")))
    assert any("classes" in p and "unverified" not in p for p in problems)

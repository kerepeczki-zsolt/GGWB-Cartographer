#!/usr/bin/env python3
"""Restore trained model weights from base64 text and verify them.

Verification has two layers:

1. Byte identity: SHA-256 and byte length against models/manifest.json.
2. Checkpoint metadata: the expected top-level keys, state_dict keys,
   class list, and run/stage/seed/provenance values recorded in the
   manifest under "expected_metadata" are checked against the
   checkpoint itself.

Layer 2 never unpickles or executes checkpoint content. A .pt file is
a zip archive whose data.pkl is a pickle stream; this script only
scans that stream's opcodes with pickletools (which reads, never
executes) and collects the string/number constants. That is enough to
verify keys, class names and scalar metadata without loading the
checkpoint. mean/std tensor values live in the zip storage entries;
their keys' presence is verified, but the numeric tensor values are
not decoded here, and unrecorded expected values are reported as
unverified, never silently treated as checked.

The weights are stored as base64 text because the repository upload
path accepts UTF-8 text only. Loading a .pt file with PyTorch can
execute code contained in it, so only load weights from a source you
trust, preferably with weights_only=True where the format allows it.
"""
import base64
import hashlib
import io
import json
import pathlib
import pickletools
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent


def checkpoint_constants(data):
    """String/number constants in a .pt checkpoint, without unpickling.

    Returns (strings, numbers) as sets, or None if the file is not a
    zip-format checkpoint with a readable data.pkl.
    """
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        return None
    names = [n for n in archive.namelist() if n.endswith("data.pkl")]
    if not names:
        return None
    strings, numbers = set(), set()
    for _opcode, arg, _pos in pickletools.genops(archive.read(names[0])):
        if isinstance(arg, str):
            strings.add(arg)
        elif isinstance(arg, (int, float)):
            numbers.add(arg)
    return strings, numbers


def check_metadata(entry, data):
    """Compare manifest expected_metadata against the checkpoint.

    Returns a list of problem strings; empty means fully verified.
    Fields recorded as null in the manifest are reported as
    unverified, never silently treated as checked.
    """
    expected = entry.get("expected_metadata")
    if not expected:
        return ["no expected_metadata recorded in manifest"]
    scanned = checkpoint_constants(data)
    if scanned is None:
        return ["checkpoint is not a readable zip-format .pt file"]
    strings, numbers = scanned
    problems = []
    for field in ("top_level_keys", "state_dict_keys", "classes"):
        wanted = expected.get(field)
        if wanted is None:
            problems.append(f"{field}: not recorded (null), unverified")
            continue
        missing = [v for v in wanted if v not in strings]
        if missing:
            problems.append(f"{field}: missing in checkpoint: {missing}")
    for field in ("run", "stage", "provenance"):
        wanted = expected.get(field)
        if wanted is None:
            problems.append(f"{field}: not recorded (null), unverified")
        elif str(wanted) not in strings and wanted not in numbers:
            problems.append(f"{field}: {wanted!r} not found in checkpoint")
    seed = expected.get("seed")
    if seed is None:
        problems.append("seed: not recorded (null), unverified")
    elif seed not in numbers:
        problems.append(f"seed: {seed} not found in checkpoint")
    for field in ("mean", "std"):
        if field not in strings:
            problems.append(f"{field}: key missing in checkpoint")
        if expected.get(field) is None:
            problems.append(
                f"{field}: expected values not recorded (null), "
                "tensor values unverified")
    return problems


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    ok = True
    for entry in manifest:
        # Resolve the recorded path as recorded: a manifest pointing
        # into a different subdirectory must fail loudly, not be
        # silently reduced to a bare filename.
        encoded = REPO_ROOT / entry["encoded"]
        if not encoded.is_file():
            print(entry["file"], "MISSING encoded file", entry["encoded"])
            ok = False
            continue
        data = base64.b64decode(encoded.read_text(encoding="ascii"))
        digest = hashlib.sha256(data).hexdigest()
        match = digest == entry["sha256"] and len(data) == entry["bytes"]
        print(entry["file"], len(data), digest, "OK" if match else "MISMATCH")
        if not match:
            ok = False
            continue
        problems = check_metadata(entry, data)
        hard = [p for p in problems if "unverified" not in p]
        for problem in problems:
            print(" ", entry["file"], "metadata:", problem)
        if hard:
            ok = False
            continue
        (ROOT / entry["file"]).write_bytes(data)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Restore trained model weights from base64 text and verify SHA-256.

The weights are stored as base64 text because the repository upload path
accepts UTF-8 text only. Restoring reproduces the original .pt files
byte for byte; each file is checked against models/manifest.json.
Loading a .pt file with PyTorch can execute code contained in it, so only
load weights from a source you trust, preferably with weights_only=True
where the checkpoint format allows it.
"""
import base64, hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    ok = True
    for entry in manifest:
        encoded = ROOT / pathlib.Path(entry["encoded"]).name
        data = base64.b64decode(encoded.read_text(encoding="ascii"))
        digest = hashlib.sha256(data).hexdigest()
        match = digest == entry["sha256"] and len(data) == entry["bytes"]
        print(entry["file"], len(data), digest, "OK" if match else "MISMATCH")
        if not match:
            ok = False
            continue
        (ROOT / entry["file"]).write_bytes(data)
    return 0 if ok else 1
if __name__ == "__main__":
    sys.exit(main())

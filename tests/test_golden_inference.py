"""Golden-inference regression test for the o4-v9 model.

Four fixed kept-test spectrograms (tests/golden_inference.json,
uint8, zlib+base64) are run through the verified-restored
model-O4-v9.pt; top-1, top-3 and logits must match the recorded
values within tolerance. Fixed seed, eval mode, weights_only load.

PyTorch is an optional extra (pyproject "model" extra) and is not
installed in CI, so this test skips honestly there instead of
pretending to run; it runs locally where torch is available.
"""
import base64
import hashlib
import json
import pathlib
import zlib

import numpy as np
import pytest

torch = pytest.importorskip(
    "torch", reason="torch not installed (optional model extra); "
                    "golden inference runs locally only")
nn = torch.nn

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURE = json.loads((ROOT / "tests" / "golden_inference.json")
                     .read_text(encoding="utf-8"))


class Block(nn.Module):
    def __init__(self, cin, cout, stride=1):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(cin, cout, 3, stride=stride, padding=1, bias=False),
            nn.BatchNorm2d(cout), nn.ReLU(inplace=True), nn.MaxPool2d(2))

    def forward(self, x):
        return self.net(x)


class Net(nn.Module):
    def __init__(self, n_classes):
        super().__init__()
        self.features = nn.Sequential(Block(12, 32, stride=2),
                                      Block(32, 64), Block(64, 128))
        self.head = nn.Sequential(nn.Dropout(0.30),
                                  nn.Linear(128 * 3 * 3, 128),
                                  nn.ReLU(inplace=True),
                                  nn.Dropout(0.30),
                                  nn.Linear(128, n_classes))

    def forward(self, x):
        return self.head(torch.flatten(self.features(x), 1))


def test_golden_inference_o4_v9(tmp_path):
    torch.manual_seed(FIXTURE["seed"])
    # Verified restore: decode the base64 weights and check digest
    # and byte length against models/manifest.json before loading.
    manifest = json.loads((ROOT / "models" / "manifest.json")
                          .read_text(encoding="utf-8"))
    entry = next(e for e in manifest if e["file"] == FIXTURE["model_file"])
    data = base64.b64decode((ROOT / entry["encoded"])
                            .read_text(encoding="ascii"))
    assert hashlib.sha256(data).hexdigest() == entry["sha256"]
    assert hashlib.sha256(data).hexdigest() == FIXTURE["model_sha256"]
    assert len(data) == entry["bytes"]
    weights = tmp_path / FIXTURE["model_file"]
    weights.write_bytes(data)

    with torch.serialization.safe_globals(
            [np.ndarray, np.dtype, np.dtypes.Float32DType,
             np.core.multiarray._reconstruct]):
        ckpt = torch.load(weights, map_location="cpu", weights_only=True)
    classes = list(ckpt["classes"])
    assert classes == FIXTURE["classes"]
    mean = torch.as_tensor(np.asarray(ckpt["mean"], dtype=np.float32))
    std = torch.as_tensor(np.asarray(ckpt["std"], dtype=np.float32))
    model = Net(len(classes))
    model.load_state_dict(ckpt["state_dict"])
    model.eval()

    raw = zlib.decompress(base64.b64decode(FIXTURE["inputs_zlib_base64"]))
    x = np.frombuffer(raw, dtype=np.uint8).reshape(
        FIXTURE["input_shape"]).copy()
    with torch.no_grad():
        logits = model((torch.as_tensor(x).float() / 255.0 - mean) / std)
    probs = torch.softmax(logits, dim=1).numpy()

    top1 = [classes[int(k)] for k in probs.argmax(1)]
    top3 = [[classes[int(k)] for k in row.argsort()[::-1][:3]]
            for row in probs]
    assert top1 == FIXTURE["expected_top1"]
    assert top3 == FIXTURE["expected_top3"]
    np.testing.assert_allclose(
        logits.numpy(), np.array(FIXTURE["expected_logits"]),
        atol=FIXTURE["logit_tolerance"], rtol=0)

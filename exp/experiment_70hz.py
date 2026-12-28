#!/usr/bin/env python3
"""Isolated experiment: fine-tune o4-v9 copy with 70Hz_Line as 24th class
on the checked reference selection (incl. No_Glitch H1 O4 supplement and
Power_Line H1 O3 supplement), evaluate on the 105 blind set, the
measurement slice and the disputed 88. Original weights untouched."""
import base64, collections, hashlib, io, json, pathlib, re, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
import torch, torch.nn as nn

torch.set_num_threads(4)
SEED = 20261234
torch.manual_seed(SEED); np.random.seed(SEED)
import os
ROOT = pathlib.Path(os.environ.get("GGWB_SELECTION_DIR", "."))
REPO = pathlib.Path(os.environ.get("GGWB_REPO", pathlib.Path(__file__).resolve().parent.parent))
CACHE = pathlib.Path(os.environ.get("GGWB_CACHE", "/tmp/ggwb-exp-cache"))
CACHE.mkdir(parents=True, exist_ok=True)

sel = json.load(open(ROOT / "zngbadi-referencia-vakteszt.json"))
groups = []  # (label, split, item)
for cls in ["Power_Line", "70Hz_Line", "Scattered_Light", "No_Glitch"]:
    for split in ["reference", "blind_test"]:
        for it in sel["classes"][cls][split]:
            groups.append((cls, split, it))
supp = sel["supplement_2026_12_27"]["power_line_h1_o3_supplement"]
for split in ["reference", "blind_test"]:
    for it in supp[split]:
        groups.append(("Power_Line_H1_O3", split, it))

man = json.load(open(REPO / "training/o4-masodlagos/dataset_manifest.json"))
measurement = [e for e in man["events"] if e["split"] == "measurement"]
assert len(measurement) == 75

def fetch_one(args):
    key, urls = args
    f = CACHE / (key + ".npy")
    if f.exists():
        return key, np.load(f)
    chans = []
    for url in urls:
        req = urllib.request.Request(url, headers={"User-Agent": "GGWB-Cartographer research"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        im = Image.open(io.BytesIO(data)).convert("RGB")
        if im.size != (800, 600):
            im = im.resize((800, 600), Image.BILINEAR)
        im = im.crop((120, 70, 680, 545)).resize((56, 48), Image.BILINEAR)
        chans.append(np.asarray(im, dtype=np.uint8).transpose(2, 0, 1))
    arr = np.concatenate(chans, axis=0)
    np.save(f, arr)
    return key, arr

jobs = {}
for label, split, it in groups:
    jobs[it["gravityspy_id"]] = it["images"]
for e in measurement:
    jobs["meas_" + e["gravityspy_id"]] = e["urls"]
print("download jobs", len(jobs), flush=True)
imgs = {}
with ThreadPoolExecutor(max_workers=16) as ex:
    for key, arr in ex.map(fetch_one, list(jobs.items())):
        imgs[key] = arr
print("downloaded", len(imgs), flush=True)

# disputed 88: embedded 420x315 views from the blind sheet, proportional crop
html = (ROOT / "vak-cimkezes-h1.html").read_text(encoding="utf-8", errors="ignore")
m = re.search(r"const DATA\s*=\s*(\[.*?\]);", html, re.S)
data88 = json.loads(m.group(1))
assert len(data88) == 88, len(data88)
def arr88(item):
    chans = []
    for b64 in item["imgs"]:
        raw = base64.b64decode(b64.split(",", 1)[-1])
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        w, h = im.size
        box = (int(120*w/800), int(70*h/600), int(680*w/800), int(545*h/600))
        im = im.crop(box).resize((56, 48), Image.BILINEAR)
        chans.append(np.asarray(im, dtype=np.uint8).transpose(2, 0, 1))
    return np.concatenate(chans, axis=0)
x88 = np.stack([arr88(it) for it in data88])

class Block(nn.Module):
    def __init__(self, cin, cout, stride=1):
        super().__init__()
        self.net = nn.Sequential(nn.Conv2d(cin, cout, 3, stride=stride, padding=1, bias=False),
                                 nn.BatchNorm2d(cout), nn.ReLU(inplace=True), nn.MaxPool2d(2))
    def forward(self, x): return self.net(x)

class Net(nn.Module):
    def __init__(self, n_classes):
        super().__init__()
        self.features = nn.Sequential(Block(12, 32, stride=2), Block(32, 64), Block(64, 128))
        self.head = nn.Sequential(nn.Dropout(0.30), nn.Linear(128*3*3, 128),
                                  nn.ReLU(inplace=True), nn.Dropout(0.30),
                                  nn.Linear(128, n_classes))
    def forward(self, x): return self.head(torch.flatten(self.features(x), 1))

manifest = json.loads((REPO / "models/manifest.json").read_text())
entry = next(e for e in manifest if e["file"] == "model-O4-v9.pt")
raw = base64.b64decode((REPO / entry["encoded"]).read_text())
assert hashlib.sha256(raw).hexdigest() == entry["sha256"]
wpath = CACHE / "model-O4-v9.pt"; wpath.write_bytes(raw)
with torch.serialization.safe_globals([np.ndarray, np.dtype, np.dtypes.Float32DType,
                                       (np._core.multiarray._reconstruct,
                                        "numpy.core.multiarray._reconstruct")]):
    ckpt = torch.load(wpath, map_location="cpu", weights_only=True)
CLASSES = list(ckpt["classes"])
mean = torch.as_tensor(np.asarray(ckpt["mean"], dtype=np.float32))
std = torch.as_tensor(np.asarray(ckpt["std"], dtype=np.float32))

def predict(model, x):
    model.eval(); out = []
    with torch.no_grad():
        for s in range(0, len(x), 128):
            b = (torch.as_tensor(x[s:s+128]).float()/255.0 - mean)/std
            out.append(torch.softmax(model(b), dim=1).numpy())
    return np.concatenate(out)

ref = [(l, it) for l, s, it in groups if s == "reference"]
blind = [(l, it) for l, s, it in groups if s == "blind_test"]
assert len(ref) == 160 and len(blind) == 105, (len(ref), len(blind))
# 0 ID overlap proof
ref_ids = {it["gravityspy_id"] for _, it in ref}
blind_ids = {it["gravityspy_id"] for _, it in blind}
meas_ids = {e["gravityspy_id"] for e in measurement}
ids88 = {it.get("id") for it in data88}
overlap = {"ref_blind": len(ref_ids & blind_ids),
           "ref_measurement": len(ref_ids & meas_ids),
           "blind_measurement": len(blind_ids & meas_ids)}
print("overlap", overlap, flush=True)
assert all(v == 0 for v in overlap.values())

x_ref = np.stack([imgs[it["gravityspy_id"]] for _, it in ref])
x_blind = np.stack([imgs[it["gravityspy_id"]] for _, it in blind])
x_meas = np.stack([imgs["meas_" + e["gravityspy_id"]] for e in measurement])
meas_labels = [e["label"] for e in measurement]

EXP_CLASSES = CLASSES + ["70Hz_Line"]
def label_idx(label, classes):
    if label == "Power_Line_H1_O3": label = "Power_Line"
    return classes.index(label) if label in classes else -1

def evaluate(model, classes, tag):
    res = {}
    for name, x, items in [("blind105", x_blind, blind)]:
        p = predict(model, x); pred = p.argmax(1)
        per = {}
        for label in sorted({l for l, _ in items}):
            idx = [i for i, (l, _) in enumerate(items) if l == label]
            ti = label_idx(label, classes)
            correct = int(sum(1 for i in idx if pred[i] == ti)) if ti >= 0 else 0
            per[label] = {"n": len(idx), "correct": correct,
                          "pred_counts": dict(collections.Counter(classes[pred[i]] for i in idx))}
        known = [i for i, (l, _) in enumerate(items) if label_idx(l, classes) >= 0]
        res[name] = {"per_class": per,
                     "known_class_accuracy": float(np.mean([pred[i] == label_idx(items[i][0], classes) for i in known])),
                     "known_n": len(known),
                     "overall_accuracy_counting_unseen_as_wrong": float(np.mean(
                         [pred[i] == label_idx(items[i][0], classes) for i in range(len(items))]))}
    p = predict(model, x_meas); pred = p.argmax(1); conf = p.max(1)
    res["measurement75"] = {
        "true_labels": dict(collections.Counter(meas_labels)),
        "top1_in_true_label": int(sum(1 for i, l in enumerate(meas_labels)
                                      if l in classes and pred[i] == classes.index(l))),
        "mean_max_prob": float(conf.mean()),
        "frac_max_prob_ge_0.90": float((conf >= 0.90).mean()),
        "frac_max_prob_lt_0.50": float((conf < 0.50).mean()),
        "pred_counts": dict(collections.Counter(classes[pred[i]] for i in range(len(pred))))}
    p = predict(model, x88); pred = p.argmax(1)
    pl = classes.index("Power_Line")
    res["disputed88"] = {"agree_power_line": int((pred == pl).sum()), "n": 88,
                         "pred_counts": dict(collections.Counter(classes[pred[i]] for i in range(88))),
                         "high_conf_ge_0.90_not_power_line": int(sum(
                             1 for i in range(88) if pred[i] != pl and p[i].max() >= 0.90))}
    print(tag, json.dumps(res)[:600], flush=True)
    return res

base = Net(len(CLASSES)); base.load_state_dict(ckpt["state_dict"])
results = {"seed": SEED, "overlap": overlap,
           "reference_counts": dict(collections.Counter(l for l, _ in ref)),
           "blind_counts": dict(collections.Counter(l for l, _ in blind)),
           "baseline_o4v9": evaluate(base, CLASSES, "baseline")}

# fine-tune copy, 24 classes
exp = Net(len(EXP_CLASSES))
sd = dict(ckpt["state_dict"])
old_w, old_b = sd.pop("head.4.weight"), sd.pop("head.4.bias")
exp.load_state_dict(sd, strict=False)
with torch.no_grad():
    exp.head[4].weight[:len(CLASSES)] = old_w
    exp.head[4].bias[:len(CLASSES)] = old_b
    exp.head[4].weight[len(CLASSES)] = old_w[CLASSES.index("Low_Frequency_Lines")]
    exp.head[4].bias[len(CLASSES)] = old_b[CLASSES.index("Low_Frequency_Lines")]
y_ref = np.array([label_idx(l, EXP_CLASSES) for l, _ in ref])
counts = np.bincount(y_ref, minlength=len(EXP_CLASSES)).astype(np.float64)
weights = torch.tensor(np.where(counts > 0, len(y_ref)/(counts.sum()*0+ (counts>0).sum()*np.maximum(counts,1)), 0), dtype=torch.float32)
# simpler: inverse frequency for present classes
weights = torch.zeros(len(EXP_CLASSES))
for k in range(len(EXP_CLASSES)):
    if counts[k] > 0: weights[k] = len(y_ref) / ((counts > 0).sum() * counts[k])
opt = torch.optim.AdamW([
    {"params": exp.features.parameters(), "lr": 1e-4},
    {"params": exp.head.parameters(), "lr": 1e-3}], weight_decay=1e-4)
lossf = nn.CrossEntropyLoss(weight=weights, label_smoothing=0.02)
xtr = torch.as_tensor(x_ref); ytr = torch.as_tensor(y_ref)
g = torch.Generator().manual_seed(SEED)
history = []
for epoch in range(25):
    exp.train()
    perm = torch.randperm(len(xtr), generator=g)
    tot = 0.0
    for s in range(0, len(xtr), 32):
        idx = perm[s:s+32]
        xb = xtr[idx].clone()
        flip = torch.rand(len(idx), generator=g) < 0.5
        xb[flip] = torch.flip(xb[flip], dims=[3])
        b = (xb.float()/255.0 - mean)/std
        opt.zero_grad()
        loss = lossf(exp(b), ytr[idx])
        loss.backward(); opt.step()
        tot += float(loss) * len(idx)
    if epoch % 5 == 0 or epoch == 24:
        p = predict(exp, x_ref)
        acc = float((p.argmax(1) == y_ref).mean())
        history.append({"epoch": epoch+1, "train_loss": tot/len(xtr), "reference_accuracy": acc})
        print(history[-1], flush=True)
results["training"] = {"epochs": 25, "history": history,
                       "note": "fine-tune copy, 24th class 70Hz_Line appended; original weights untouched"}
results["experiment"] = evaluate(exp, EXP_CLASSES, "experiment")
out_w = CACHE / "model-exp-70hz-v1.pt"
torch.save({"state_dict": exp.state_dict(), "classes": EXP_CLASSES,
            "mean": ckpt["mean"], "std": ckpt["std"], "seed": SEED,
            "base_model_sha256": entry["sha256"]}, out_w)
results["experiment_weights_sha256"] = hashlib.sha256(out_w.read_bytes()).hexdigest()
results["experiment_weights_bytes"] = out_w.stat().st_size
json.dump(results, open(CACHE/"exp-result.json", "w"), indent=1)
print(json.dumps(results, indent=1))

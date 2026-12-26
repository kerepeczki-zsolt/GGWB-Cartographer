#!/usr/bin/env python3
"""8. szakasz: O4 modell tanítása (5. szakasz receptje), validációs
kiválasztás, érintetlen teszt egyszer, eredményfájl-védelemmel."""
import json, os, sys, csv, collections, time, random
import numpy as np
sys.path.insert(0, '<local-path>'
                   'trainingset/external-v4/pylibs')
import torch, torch.nn as nn
BASE = os.path.dirname(os.path.abspath(__file__))
RESULT = os.path.join(BASE, 'test-result.json')
if os.path.exists(RESULT):
    raise SystemExit('Eredmeny mar letezik: egyszeri meres.')
torch.set_num_threads(4)
SEED = 20261216
man = json.load(open(os.path.join(BASE, 'dataset_manifest.json')))
CLASSES = man['classes23']; events = man['events']
meta = json.load(open(os.path.join(BASE, 'cache_meta.json')))
hashes = meta['image_sha256']
leak = json.load(open(os.path.join(BASE, 'leakage_checks.json')))
excluded = set(leak['excluded_indices'])
print('esemenyek', len(events), 'kizart', len(excluded), leak)
if leak['download_failures'] > 0.10 * len(events):
    raise SystemExit('STOP: letoltesi hiba >10%')
cache = np.load(os.path.join(BASE, 'cache.uint8.npy'), mmap_mode='r')
keep = [i for i in range(len(events)) if i not in excluded]

class Block(nn.Module):
    def __init__(self, cin, cout, stride=1):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(cin, cout, 3, stride=stride, padding=1, bias=False),
            nn.BatchNorm2d(cout), nn.ReLU(inplace=True), nn.MaxPool2d(2))
    def forward(self, x):
        return self.net(x)

class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(Block(12, 32, stride=2),
                                      Block(32, 64), Block(64, 128))
        self.head = nn.Sequential(nn.Dropout(0.30),
                                  nn.Linear(128 * 3 * 3, 128),
                                  nn.ReLU(inplace=True),
                                  nn.Dropout(0.30),
                                  nn.Linear(128, len(CLASSES)))
    def forward(self, x):
        return self.head(torch.flatten(self.features(x), 1))

def metrics(y, pred):
    present = sorted(set(y.tolist())); per = {}
    for k in present:
        tp = int(((y == k) & (pred == k)).sum())
        fp = int(((y != k) & (pred == k)).sum())
        fn = int(((y == k) & (pred != k)).sum())
        prec = tp / (tp + fp) if tp + fp else 0.0
        rec = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
        per[CLASSES[k]] = {'support': int((y == k).sum()), 'tp': tp,
                           'fp': fp, 'fn': fn, 'precision': prec,
                           'recall': rec, 'f1': f1}
    return {'n': int(len(y)),
            'accuracy': float((y == pred).mean()) if len(y) else None,
            'balanced_accuracy': float(np.mean(
                [per[CLASSES[k]]['recall'] for k in present])),
            'macro_f1_present': float(np.mean(
                [per[CLASSES[k]]['f1'] for k in present])),
            'weighted_f1': float(np.average(
                [per[CLASSES[k]]['f1'] for k in present],
                weights=[per[CLASSES[k]]['support'] for k in present])),
            'classes_present': len(present), 'per_class': per}

def predict(model, x, mean, std):
    model.eval(); probs = []
    with torch.no_grad():
        for s in range(0, len(x), 128):
            b = (x[s:s + 128].float() / 255.0 - mean) / std
            probs.append(torch.softmax(model(b), dim=1).numpy())
    return np.concatenate(probs)

train_idx = [i for i in keep if events[i]['split'] == 'train']
val_idx = [i for i in keep if events[i]['split'] == 'validation']
test_idx = [i for i in keep if events[i]['split'] == 'test']
print('train/val/test', len(train_idx), len(val_idx), len(test_idx))

torch.manual_seed(SEED); np.random.seed(SEED); random.seed(SEED)
xtr = torch.from_numpy(np.ascontiguousarray(cache[train_idx]))
ytr = np.array([CLASSES.index(events[i]['label']) for i in train_idx])
xval = torch.from_numpy(np.ascontiguousarray(cache[val_idx]))
yval = np.array([CLASSES.index(events[i]['label']) for i in val_idx])
xf = xtr.float() / 255.0
mean = xf.mean(dim=(0, 2, 3)).view(1, 12, 1, 1)
std = xf.std(dim=(0, 2, 3)).view(1, 12, 1, 1).clamp(min=1e-6)
del xf
counts = np.bincount(ytr, minlength=len(CLASSES)).astype(np.float64)
w = np.where(counts > 0, 1.0 / np.sqrt(np.maximum(counts, 1)), 0.0)
sample_w = w[ytr]; sample_w = sample_w / sample_w.sum()
model = Net()
opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-4)
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=35)
lossf = nn.CrossEntropyLoss(label_smoothing=0.02)
rng = np.random.default_rng(SEED)
best = None; best_state = None; bad = 0; hist = []
for epoch in range(1, 36):
    t0 = time.time(); model.train()
    draw = rng.choice(len(xtr), size=len(xtr), replace=True, p=sample_w)
    for s in range(0, len(draw), 64):
        bidx = draw[s:s + 64]
        b = xtr[bidx].float() / 255.0
        shift = int(rng.integers(-3, 4))
        if shift != 0:
            b = torch.roll(b, shifts=shift, dims=3)
        gamma = float(rng.uniform(0.8, 1.25))
        b = (b.clamp(0, 1) ** gamma - mean) / std
        yb = torch.from_numpy(ytr[bidx])
        opt.zero_grad(); loss = lossf(model(b), yb)
        loss.backward(); opt.step()
    sched.step()
    m = metrics(yval, predict(model, xval, mean, std).argmax(1))
    hist.append({'epoch': epoch, 'val_accuracy': m['accuracy'],
                 'val_macro_f1': m['macro_f1_present']})
    print(f"epoch {epoch} val_acc {m['accuracy']:.4f} "
          f"val_macroF1 {m['macro_f1_present']:.4f} "
          f"({time.time() - t0:.0f}s)", flush=True)
    key = (m['macro_f1_present'], m['accuracy'])
    if best is None or key > best[0]:
        best = (key, epoch)
        best_state = {k: v.clone() for k, v in model.state_dict().items()}
        bad = 0
    else:
        bad += 1
        if bad >= 8:
            print('early stop', epoch); break
model.load_state_dict(best_state)
torch.save({'state_dict': best_state, 'classes': CLASSES,
            'mean': mean.numpy(), 'std': std.numpy(),
            'best_epoch': best[1], 'val_macro_f1': best[0][0],
            'val_accuracy': best[0][1], 'run': 'O4',
            'provenance': 'volunteer_consensus'},
           os.path.join(BASE, 'model-O4.pt'))
val_m = metrics(yval, predict(model, xval, mean, std).argmax(1))
print('VAL', val_m['accuracy'], val_m['macro_f1_present'],
      'best epoch', best[1])

# érintetlen teszt egyszer
xtest = torch.from_numpy(np.ascontiguousarray(cache[test_idx]))
ytest = np.array([CLASSES.index(events[i]['label']) for i in test_idx])
probs = predict(model, xtest, mean, std)
pred = probs.argmax(1)
np.savez_compressed(os.path.join(BASE, 'test-predictions.npz'),
                    probs=probs.astype(np.float32), y=ytest, pred=pred,
                    ids=np.array([events[i]['gravityspy_id']
                                  for i in test_idx]),
                    classes=np.array(CLASSES))
overall = metrics(ytest, pred)

def sub(mask):
    return metrics(ytest[mask], pred[mask]) if mask.sum() else None
era = np.array([events[i]['era'] for i in test_idx])
ifo = np.array([events[i]['ifo'] for i in test_idx])
pmax = probs.max(1); correct = (pred == ytest)
# kalibráció
ece = 0.0
for lo in np.linspace(0, 0.9, 10):
    m = (pmax >= lo) & (pmax < lo + 0.1 if lo < 0.9 else pmax <= 1.0)
    if m.sum():
        ece += m.mean() * abs(correct[m].mean() - pmax[m].mean())
logloss = float(-np.log(np.clip(
    probs[np.arange(len(ytest)), ytest], 1e-12, 1)).mean())
onehot = np.zeros_like(probs); onehot[np.arange(len(ytest)), ytest] = 1
brier = float(((probs - onehot) ** 2).sum(1).mean())
thresholds = {}
for t in (0.80, 0.90, 0.95):
    m = pmax >= t
    thresholds[str(t)] = {
        'coverage': float(m.mean()),
        'accuracy_above': float(correct[m].mean()) if m.sum() else None,
        'n_above': int(m.sum()),
        'accuracy_below': float(correct[~m].mean()) if (~m).sum() else None,
        'n_below': int((~m).sum())}
# bootstrap
brng = np.random.default_rng(20261216)
accs, f1s = [], []
for _ in range(2000):
    idx = brng.integers(0, len(ytest), len(ytest))
    mm = metrics(ytest[idx], pred[idx])
    accs.append(mm['accuracy']); f1s.append(mm['macro_f1_present'])
ci = {'accuracy_95ci': [float(np.percentile(accs, 2.5)),
                        float(np.percentile(accs, 97.5))],
      'macro_f1_95ci': [float(np.percentile(f1s, 2.5)),
                        float(np.percentile(f1s, 97.5))]}
conf = collections.Counter(
    (CLASSES[ytest[i]], CLASSES[pred[i]])
    for i in range(len(ytest)) if pred[i] != ytest[i])
result = {'best_epoch': best[1], 'history': hist,
          'train_n': len(train_idx), 'val_n': len(val_idx),
          'validation': {k: val_m[k] for k in
                         ['n', 'accuracy', 'balanced_accuracy',
                          'macro_f1_present', 'weighted_f1',
                          'classes_present']},
          'test': overall,
          'test_H1': sub(ifo == 'H1'), 'test_L1': sub(ifo == 'L1'),
          'test_O4a': sub(era == 'O4a'), 'test_O4b': sub(era == 'O4b'),
          'calibration': {'ece': float(ece), 'logloss': logloss,
                          'brier': brier,
                          'mean_confidence': float(pmax.mean())},
          'thresholds': thresholds, 'bootstrap_ci': ci,
          'top_confusions': [[list(k), v] for k, v in
                             conf.most_common(15)],
          'leakage_checks': leak,
          'accuracy_recomputed': float(correct.mean()),
          'prob_sum_max_dev': float(abs(probs.sum(1) - 1).max())}
for k in ('test_H1', 'test_L1', 'test_O4a', 'test_O4b'):
    if result[k]:
        result[k] = {kk: result[k][kk] for kk in
                     ['n', 'accuracy', 'balanced_accuracy',
                      'macro_f1_present', 'weighted_f1',
                      'classes_present']}
json.dump(result, open(RESULT, 'w'), indent=1)
with open(os.path.join(BASE, 'test-per-class.csv'), 'w', newline='') as f:
    wr = csv.writer(f)
    wr.writerow(['class', 'support', 'precision', 'recall', 'f1'])
    for c, v in overall['per_class'].items():
        wr.writerow([c, v['support'], v['precision'], v['recall'],
                     v['f1']])
with open(os.path.join(BASE, 'test-confusion-matrix.csv'), 'w',
          newline='') as f:
    wr = csv.writer(f); wr.writerow(['true\\pred'] + CLASSES)
    for k, c in enumerate(CLASSES):
        wr.writerow([c] + [int(((ytest == k) & (pred == j)).sum())
                            for j in range(len(CLASSES))])
print(json.dumps({k: result[k] for k in
                  ['best_epoch', 'validation', 'calibration',
                   'thresholds', 'bootstrap_ci']}, indent=1))
print('TEST', overall['n'], overall['accuracy'],
      overall['macro_f1_present'], overall['balanced_accuracy'])
print('per class', json.dumps(overall['per_class'], indent=1))

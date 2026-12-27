#!/usr/bin/env python3
"""9. szakasz: Power_Line potlas, 3 seed, kivalasztas csak validacion,
teszt egyetlen meresi menetben (elsodleges = validacio alapjan
kivalasztott modell; masik ket seed csak szorasra).
Protokoll: protokoll-9-szakasz.md."""
import json, os, sys, csv, collections, time, random, shutil
import numpy as np
import torch, torch.nn as nn
BASE = os.path.dirname(os.path.abspath(__file__))
RESULT = os.path.join(BASE, 'test-result.json')
if os.path.exists(RESULT):
    raise SystemExit('Eredmeny mar letezik: egyszeri meres.')
torch.set_num_threads(4)
SEEDS = [20261216, 20261217, 20261218]
man = json.load(open(os.path.join(BASE, 'dataset_manifest.json')))
CLASSES = man['classes23']; events = man['events']
leak = json.load(open(os.path.join(BASE, 'leakage_checks.json')))
excluded = set(leak['excluded_indices'])
print('esemenyek', len(events), 'kizart', len(excluded),
      'hasznalhato', leak['usable_events'], flush=True)
assert leak['kept_hash_overlap_stage7'] == 0
assert leak['kept_duplicate_hashes'] == 0
cache = np.load(os.path.join(BASE, 'cache.uint8.npy'), mmap_mode='r')
keep = [i for i in range(len(events)) if i not in excluded]

# Kept-overlap proof computed from the data itself (not only read from
# leakage_checks.json): event-ID (gravityspy_id, which encodes the
# GPS time) and image-hash intersections between every pair of kept
# splits, secondary included. Any non-zero overlap, or a missing
# hash source, stops the run before training.
def _split_sets(indices, values):
    out = {}
    for i in indices:
        out.setdefault(events[i]['split'], set()).update(values(i))
    return out

_id_sets = _split_sets(keep, lambda i: [str(events[i]['gravityspy_id'])])
_meta_path = os.path.join(BASE, 'cache_meta.json')
if not os.path.exists(_meta_path):
    raise SystemExit('MISSING_SOURCE: cache_meta.json (image hashes) '
                     'not found; kept hash overlap cannot be proven')
_hashes = json.load(open(_meta_path))['image_sha256']
_hash_sets = _split_sets(keep, lambda i: [h for h in (_hashes[i] or [])
                                          if h])
_splits = sorted(set(_id_sets) | set(_hash_sets))
for _a in range(len(_splits)):
    for _b in range(_a + 1, len(_splits)):
        _sa, _sb = _splits[_a], _splits[_b]
        _id_ov = len(_id_sets.get(_sa, set()) & _id_sets.get(_sb, set()))
        _hash_ov = len(_hash_sets.get(_sa, set())
                       & _hash_sets.get(_sb, set()))
        print('kept overlap', _sa, _sb, 'id', _id_ov, 'hash', _hash_ov,
              flush=True)
        if _id_ov or _hash_ov:
            raise SystemExit(f'LEAKAGE: kept overlap {_sa}/{_sb} '
                             f'id={_id_ov} hash={_hash_ov}')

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

def summary(m):
    return {k: m[k] for k in ['n', 'accuracy', 'balanced_accuracy',
                              'macro_f1_present', 'weighted_f1',
                              'classes_present']}

train_idx = [i for i in keep if events[i]['split'] == 'train']
val_idx = [i for i in keep if events[i]['split'] == 'validation']
test_idx = [i for i in keep if events[i]['split'] == 'test']
sec_idx = [i for i in keep if events[i]['split'] == 'secondary']
print('train/val/test/secondary', len(train_idx), len(val_idx),
      len(test_idx), len(sec_idx), flush=True)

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

seed_results = {}
models = {}
for seed in SEEDS:
    torch.manual_seed(seed); np.random.seed(seed); random.seed(seed)
    model = Net()
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3,
                            weight_decay=1e-4)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=35)
    lossf = nn.CrossEntropyLoss(label_smoothing=0.02)
    rng = np.random.default_rng(seed)
    best = None; best_state = None; bad = 0; hist = []
    for epoch in range(1, 36):
        t0 = time.time(); model.train()
        draw = rng.choice(len(xtr), size=len(xtr), replace=True,
                          p=sample_w)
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
        print(f"seed {seed} epoch {epoch} val_acc {m['accuracy']:.4f} "
              f"val_macroF1 {m['macro_f1_present']:.4f} "
              f"({time.time() - t0:.0f}s)", flush=True)
        key = (m['macro_f1_present'], m['accuracy'])
        if best is None or key > best[0]:
            best = (key, epoch)
            best_state = {k: v.clone()
                          for k, v in model.state_dict().items()}
            bad = 0
        else:
            bad += 1
            if bad >= 8:
                print('early stop', seed, epoch, flush=True); break
    model.load_state_dict(best_state)
    val_m = metrics(yval, predict(model, xval, mean, std).argmax(1))
    path = os.path.join(BASE, f'model-O4-v9-seed{seed}.pt')
    torch.save({'state_dict': best_state, 'classes': CLASSES,
                'mean': mean.numpy(), 'std': std.numpy(),
                'best_epoch': best[1], 'val_macro_f1': best[0][0],
                'val_accuracy': best[0][1], 'run': 'O4', 'seed': seed,
                'stage': 9, 'provenance': 'volunteer_consensus'}, path)
    models[seed] = model
    seed_results[seed] = {
        'best_epoch': best[1], 'history': hist,
        'validation': summary(val_m),
        'validation_powerline': val_m['per_class'].get('Power_Line')}
    print('SEED', seed, 'VAL', val_m['accuracy'],
          val_m['macro_f1_present'], 'best epoch', best[1],
          'PL val', val_m['per_class'].get('Power_Line'), flush=True)

# vegso modell kivalasztasa CSAK validacion
chosen = max(SEEDS, key=lambda s: (
    seed_results[s]['validation']['macro_f1_present'],
    seed_results[s]['validation']['accuracy']))
print('KIVALASZTOTT SEED (csak validacio alapjan):', chosen, flush=True)
shutil.copyfile(os.path.join(BASE, f'model-O4-v9-seed{chosen}.pt'),
                os.path.join(BASE, 'model-O4-v9.pt'))

# --- egyetlen meresi menet: teszt + masodlagos, mindharom seed ---
xtest = torch.from_numpy(np.ascontiguousarray(cache[test_idx]))
ytest = np.array([CLASSES.index(events[i]['label']) for i in test_idx])
xsec = torch.from_numpy(np.ascontiguousarray(cache[sec_idx]))
ysec = np.array([CLASSES.index(events[i]['label']) for i in sec_idx])
era = np.array([events[i]['era'] for i in test_idx])
ifo = np.array([events[i]['ifo'] for i in test_idx])
pl_test_mask = np.array([events[i]['label'] == 'Power_Line'
                         for i in test_idx])

for seed in SEEDS:
    probs = predict(models[seed], xtest, mean, std)
    pred = probs.argmax(1)
    overall = metrics(ytest, pred)
    sec_probs = predict(models[seed], xsec, mean, std)
    sec_pred = sec_probs.argmax(1)
    sec_m = metrics(ysec, sec_pred)
    seed_results[seed]['test_summary'] = summary(overall)
    seed_results[seed]['test_powerline'] = \
        overall['per_class'].get('Power_Line')
    seed_results[seed]['secondary_powerline43'] = {
        'n': int(len(ysec)),
        'accuracy': float((ysec == sec_pred).mean()),
        'mean_confidence': float(sec_probs.max(1).mean()),
        'predicted_as': dict(collections.Counter(
            CLASSES[p] for p in sec_pred))}
    if seed == chosen:
        chosen_probs, chosen_pred = probs, pred
        chosen_overall = overall
        chosen_sec_probs, chosen_sec_pred = sec_probs, sec_pred
        chosen_sec_m = sec_m

probs, pred, overall = chosen_probs, chosen_pred, chosen_overall
np.savez_compressed(os.path.join(BASE, 'test-predictions.npz'),
                    probs=probs.astype(np.float32), y=ytest, pred=pred,
                    ids=np.array([events[i]['gravityspy_id']
                                  for i in test_idx]),
                    classes=np.array(CLASSES), chosen_seed=chosen)
np.savez_compressed(os.path.join(BASE, 'secondary-predictions.npz'),
                    probs=chosen_sec_probs.astype(np.float32), y=ysec,
                    pred=chosen_sec_pred,
                    ids=np.array([events[i]['gravityspy_id']
                                  for i in sec_idx]),
                    classes=np.array(CLASSES), chosen_seed=chosen)

def sub(mask):
    return summary(metrics(ytest[mask], pred[mask])) if mask.sum() else None

pmax = probs.max(1); correct = (pred == ytest)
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
pl_i = CLASSES.index('Power_Line')
pl_detail = {
    'test_n': int(pl_test_mask.sum()),
    'test_correct': int(correct[pl_test_mask].sum()),
    'test_predicted_as': dict(collections.Counter(
        CLASSES[p] for p in pred[pl_test_mask])),
    'test_mean_confidence': float(pmax[pl_test_mask].mean()),
    'false_positives_from': dict(collections.Counter(
        CLASSES[ytest[i]] for i in range(len(ytest))
        if pred[i] == pl_i and ytest[i] != pl_i)),
    'secondary_n': int(len(ysec)),
    'secondary_correct': int((chosen_sec_pred == ysec).sum()),
    'secondary_predicted_as': dict(collections.Counter(
        CLASSES[p] for p in chosen_sec_pred)),
    'secondary_mean_confidence': float(chosen_sec_probs.max(1).mean()),
    'secondary_by_ifo': {
        k: {'n': int(sum(1 for i in sec_idx if events[i]['ifo'] == k)),
            'correct': int(sum(
                1 for j, i in enumerate(sec_idx)
                if events[i]['ifo'] == k
                and chosen_sec_pred[j] == ysec[j]))}
        for k in ('H1', 'L1')},
}
result = {
    'chosen_seed': chosen,
    'seeds': {str(s): seed_results[s] for s in SEEDS},
    'seed_spread': {
        'validation_macro_f1': [
            seed_results[s]['validation']['macro_f1_present']
            for s in SEEDS],
        'test_accuracy': [seed_results[s]['test_summary']['accuracy']
                          for s in SEEDS],
        'test_macro_f1': [
            seed_results[s]['test_summary']['macro_f1_present']
            for s in SEEDS],
        'test_powerline_recall': [
            seed_results[s]['test_powerline']['recall'] for s in SEEDS],
        'secondary_accuracy': [
            seed_results[s]['secondary_powerline43']['accuracy']
            for s in SEEDS]},
    'train_n': len(train_idx), 'val_n': len(val_idx),
    'test_n': len(test_idx), 'secondary_n': len(sec_idx),
    'validation': seed_results[chosen]['validation'],
    'test': overall,
    'test_H1': sub(ifo == 'H1'), 'test_L1': sub(ifo == 'L1'),
    'test_O4a': sub(era == 'O4a'), 'test_O4b': sub(era == 'O4b'),
    'powerline_detail': pl_detail,
    'calibration': {'ece': float(ece), 'logloss': logloss,
                    'brier': brier,
                    'mean_confidence': float(pmax.mean())},
    'thresholds': thresholds, 'bootstrap_ci': ci,
    'top_confusions': [[list(k), v] for k, v in conf.most_common(15)],
    'leakage_checks': {k: v for k, v in leak.items()
                       if k != 'excluded_indices'},
    'accuracy_recomputed': float(correct.mean()),
    'prob_sum_max_dev': float(abs(probs.sum(1) - 1).max())}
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
print(json.dumps({'chosen_seed': chosen,
                  'seed_spread': result['seed_spread'],
                  'validation': result['validation'],
                  'calibration': result['calibration'],
                  'thresholds': thresholds, 'bootstrap_ci': ci,
                  'powerline_detail': pl_detail}, indent=1))
print('TEST', overall['n'], overall['accuracy'],
      overall['macro_f1_present'], overall['balanced_accuracy'],
      'classes', overall['classes_present'])
print('per class', json.dumps(overall['per_class'], indent=1))
print('confusions', conf.most_common(15))

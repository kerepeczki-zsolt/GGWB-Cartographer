#!/usr/bin/env python3
"""Masodlagos modell: gyenge tobbsegu ritka osztalyok, 3 seed,
kivalasztas csak validacion, meres egyetlen menetben.
Protokoll: protokoll-masodlagos.md."""
import json, os, sys, collections, time, random, shutil, math
import numpy as np
sys.path.insert(0, '<local-path>'
                   'trainingset/external-v4/pylibs')
import torch, torch.nn as nn
BASE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(BASE)
RESULT = os.path.join(BASE, 'test-result.json')
if os.path.exists(RESULT):
    raise SystemExit('Eredmeny mar letezik: egyszeri meres.')
torch.set_num_threads(4)
SEEDS = [20261216, 20261217, 20261218]
RARE = ['Air_Compressor', 'Scratchy', '1080Lines', '1400Ripples',
        'Violin_Mode', 'Wandering_Line', 'Light_Modulation', 'Helix']
PRIMARY9 = ['Blip', 'Blip_Low_Frequency', 'Extremely_Loud', 'Koi_Fish',
            'Low_Frequency_Burst', 'No_Glitch', 'Power_Line',
            'Repeating_Blips', 'Scattered_Light']
man = json.load(open(os.path.join(BASE, 'dataset_manifest.json')))
CLASSES = man['classes23']; events = man['events']
leak = json.load(open(os.path.join(BASE, 'leakage_checks.json')))
excluded = set(leak['excluded_indices'])
cache = np.load(os.path.join(BASE, 'cache.uint8.npy'), mmap_mode='r')
keep = [i for i in range(len(events)) if i not in excluded]
print('esemenyek', len(events), 'kizart', len(excluded),
      'hasznalhato', leak['usable_events'], flush=True)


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
            'classes_present': len(present), 'per_class': per}


def wilson(k, n):
    if n == 0:
        return None
    z = 1.96; p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [max(0.0, c - h), min(1.0, c + h)]


def predict(model, x, mean, std):
    model.eval(); probs = []
    with torch.no_grad():
        for s in range(0, len(x), 128):
            b = (x[s:s + 128].float() / 255.0 - mean) / std
            probs.append(torch.softmax(model(b), dim=1).numpy())
    return np.concatenate(probs)


def summary(m):
    return {k: m[k] for k in ['n', 'accuracy', 'balanced_accuracy',
                              'macro_f1_present', 'classes_present']}


def detail(idx, y, pred, probs):
    out = {}
    for cls in RARE:
        mask = np.array([events[i]['label'] == cls for i in idx])
        if mask.sum() == 0:
            out[cls] = {'n': 0}
            continue
        correct = int((pred[mask] == y[mask]).sum())
        out[cls] = {
            'n': int(mask.sum()), 'correct': correct,
            'recall': correct / int(mask.sum()),
            'wilson95': wilson(correct, int(mask.sum())),
            'predicted_as': dict(collections.Counter(
                CLASSES[p] for p in pred[mask])),
            'mean_confidence': float(probs[mask].max(1).mean())}
    tot_correct = int((pred == y).sum())
    out['_osszes'] = {'n': int(len(y)), 'correct': tot_correct,
                      'accuracy': tot_correct / len(y),
                      'wilson95': wilson(tot_correct, len(y))}
    return out


train_idx = [i for i in keep if events[i]['split'] == 'train']
val_idx = [i for i in keep if events[i]['split'] == 'validation']
test_idx = [i for i in keep if events[i]['split'] == 'test']
sec_idx = [i for i in keep if events[i]['split'] == 'secondary']
meas_idx = [i for i in range(len(events))
            if events[i]['split'] == 'measurement']
print('train/val/test/secondary/measurement', len(train_idx),
      len(val_idx), len(test_idx), len(sec_idx), len(meas_idx),
      flush=True)


def load(idx):
    x = torch.from_numpy(np.ascontiguousarray(cache[idx]))
    y = np.array([CLASSES.index(events[i]['label']) for i in idx])
    return x, y


xtr, ytr = load(train_idx)
xval, yval = load(val_idx)
xf = xtr.float() / 255.0
mean = xf.mean(dim=(0, 2, 3)).view(1, 12, 1, 1)
std = xf.std(dim=(0, 2, 3)).view(1, 12, 1, 1).clamp(min=1e-6)
del xf
counts = np.bincount(ytr, minlength=len(CLASSES)).astype(np.float64)
w = np.where(counts > 0, 1.0 / np.sqrt(np.maximum(counts, 1)), 0.0)
label_w = np.array([
    events[i]['consensus_frac']
    if events[i]['provenance'] == 'volunteer_weak_majority' else 1.0
    for i in train_idx])
sample_w = w[ytr] * label_w
sample_w = sample_w / sample_w.sum()

seed_results, models = {}, {}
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
    val_probs = predict(model, xval, mean, std)
    val_m = metrics(yval, val_probs.argmax(1))
    path = os.path.join(BASE, f'model-masodlagos-seed{seed}.pt')
    torch.save({'state_dict': best_state, 'classes': CLASSES,
                'mean': mean.numpy(), 'std': std.numpy(),
                'best_epoch': best[1], 'val_macro_f1': best[0][0],
                'val_accuracy': best[0][1], 'run': 'O4', 'seed': seed,
                'stage': 'masodlagos',
                'provenance': 'volunteer_consensus+weak_majority'}, path)
    models[seed] = model
    seed_results[seed] = {
        'best_epoch': best[1], 'history': hist,
        'validation': summary(val_m),
        'validation_per_class': val_m['per_class']}
    print('SEED', seed, 'VAL', val_m['accuracy'],
          val_m['macro_f1_present'], 'best epoch', best[1], flush=True)

chosen = max(SEEDS, key=lambda s: (
    seed_results[s]['validation']['macro_f1_present'],
    seed_results[s]['validation']['accuracy']))
print('KIVALASZTOTT SEED (csak validacio):', chosen, flush=True)
shutil.copyfile(os.path.join(BASE, f'model-masodlagos-seed{chosen}.pt'),
                os.path.join(BASE, 'model-masodlagos.pt'))

# --- egyetlen meresi menet ---
xtest, ytest = load(test_idx)
xmeas, ymeas = load(meas_idx)
xsec, ysec = load(sec_idx)
primary_mask = np.array([events[i]['label'] in PRIMARY9
                         for i in test_idx])
weak_mask = np.array([
    events[i]['provenance'] == 'volunteer_weak_majority'
    for i in test_idx])

for seed in SEEDS:
    probs = predict(models[seed], xtest, mean, std)
    pred = probs.argmax(1)
    mprobs = predict(models[seed], xmeas, mean, std)
    mpred = mprobs.argmax(1)
    seed_results[seed]['test_summary'] = summary(metrics(ytest, pred))
    seed_results[seed]['test_primary9'] = summary(
        metrics(ytest[primary_mask], pred[primary_mask]))
    seed_results[seed]['measurement'] = detail(
        meas_idx, ymeas, mpred, mprobs)
    if seed == chosen:
        chosen_probs, chosen_pred = probs, pred
        chosen_mprobs, chosen_mpred = mprobs, mpred

# elsodleges v9 modell ugyanazon a merohalmazon (osszehasonlitas)
ck = torch.load(os.path.join(TS, 'o4-v9/model-O4-v9.pt'),
                map_location='cpu', weights_only=False)
v9 = Net(); v9.load_state_dict(ck['state_dict']); v9.eval()
v9_mean = torch.from_numpy(np.asarray(ck['mean'], dtype=np.float32))
v9_std = torch.from_numpy(np.asarray(ck['std'], dtype=np.float32))
v9_mprobs = predict(v9, xmeas, v9_mean, v9_std)
v9_mpred = v9_mprobs.argmax(1)

np.savez_compressed(os.path.join(BASE, 'measurement-predictions.npz'),
                    probs=chosen_mprobs.astype(np.float32), y=ymeas,
                    pred=chosen_mpred,
                    ids=np.array([events[i]['gravityspy_id']
                                  for i in meas_idx]),
                    classes=np.array(CLASSES), chosen_seed=chosen)
np.savez_compressed(os.path.join(BASE, 'test-predictions.npz'),
                    probs=chosen_probs.astype(np.float32), y=ytest,
                    pred=chosen_pred,
                    ids=np.array([events[i]['gravityspy_id']
                                  for i in test_idx]),
                    classes=np.array(CLASSES), chosen_seed=chosen)

test_m = metrics(ytest, chosen_pred)
result = {
    'chosen_seed': chosen,
    'seeds': {str(s): seed_results[s] for s in SEEDS},
    'train_n': len(train_idx), 'val_n': len(val_idx),
    'test_n': len(test_idx), 'measurement_n': len(meas_idx),
    'validation': seed_results[chosen]['validation'],
    'validation_per_class':
        seed_results[chosen]['validation_per_class'],
    'test_all': test_m,
    'test_primary9': summary(
        metrics(ytest[primary_mask], chosen_pred[primary_mask])),
    'test_primary9_per_class':
        metrics(ytest[primary_mask],
                chosen_pred[primary_mask])['per_class'],
    'test_weak': detail(
        [test_idx[i] for i in range(len(test_idx)) if weak_mask[i]],
        ytest[weak_mask], chosen_pred[weak_mask],
        chosen_probs[weak_mask]),
    'measurement': detail(meas_idx, ymeas, chosen_mpred, chosen_mprobs),
    'measurement_v9_primary': detail(
        meas_idx, ymeas, v9_mpred, v9_mprobs),
    'leakage_checks': {k: v for k, v in leak.items()
                       if k != 'excluded_indices'},
}
json.dump(result, open(RESULT, 'w'), indent=1)
print(json.dumps({
    'chosen_seed': chosen,
    'validation': result['validation'],
    'test_all': summary(test_m),
    'test_primary9': result['test_primary9'],
    'test_weak': result['test_weak'],
    'measurement': result['measurement'],
    'measurement_v9_primary': result['measurement_v9_primary'],
}, indent=1, ensure_ascii=False))

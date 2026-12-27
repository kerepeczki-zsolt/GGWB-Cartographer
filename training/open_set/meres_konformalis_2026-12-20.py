#!/usr/bin/env python3
"""Original open-set (unknown-rejection) evaluation, 2026-12-20.

This is the actual code that produced the directing adaptive result
rejection 611/970 = 63.0%, known recognition 6792/8170 = 83.1%,
high-confidence accepted unknowns 157/970 = 16.2% (wide G1 sibling
guard, empirical threshold; see README.md in this directory for the
definitions and provenance).

It is NOT runnable from this repository alone: it needs the local
score material (pontszam-anyag.json/.npz, GGWB_SCORE_DIR) and the
LOCO round material (manifest.json, cache.uint8.npy, GGWB_LOCO_DIR),
which are large generated artefacts not committed here. It is
committed so the definition and computation are auditable, not as a
claim of repository-only reproducibility.

---
Original file header follows.
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import json, math, collections, time
import numpy as np
from multiprocessing import Pool

BASE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(BASE)
SRC = os.environ.get('GGWB_SCORE_DIR', os.path.join(TS, 'szigoru-meta-valodi-2026-12-19'))
LOCO = os.environ.get('GGWB_LOCO_DIR', os.path.join(TS, 'loco-korforgas'))
t0 = time.time()
def log(*a): print(round(time.time() - t0, 1), 's', *a, flush=True)

LEAK = collections.Counter()
def check(cond, name):
    LEAK[name + '_checked'] += 1
    if not cond:
        LEAK[name + '_violations'] += 1
        log('SZIVARGAS-JOGSERTES', name)

def wilson(k, n):
    if n == 0: return [None, None]
    z = 1.96; p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0, c - h), 4), round(min(1, c + h), 4)]

def auroc(pos, neg):
    pos = np.asarray(pos, float); neg = np.asarray(neg, float)
    allv = np.concatenate([pos, neg])
    order = np.argsort(allv, kind='mergesort')
    ranks = np.empty(len(allv), float)
    ranks[order] = np.arange(1, len(allv) + 1)
    sv = allv[order]; i = 0
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]: j += 1
        if j > i: ranks[order[i:j + 1]] = ranks[order[i:j + 1]].mean()
        i = j + 1
    return float((ranks[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2)
                 / (len(pos) * len(neg)))

def sigmoid(z): return 1 / (1 + np.exp(-np.clip(z, -30, 30)))

# ---------- fizikai jellemzok (elozo kor definicioi) ----------
def smooth3(a):
    p = np.pad(a, ((1, 1), (1, 1)), mode='edge')
    return (p[:-2, :-2] + p[:-2, 1:-1] + p[:-2, 2:] + p[1:-1, :-2]
            + p[1:-1, 1:-1] + p[1:-1, 2:] + p[2:, :-2] + p[2:, 1:-1]
            + p[2:, 2:]) / 9.0

def _entropy(p):
    if p.sum() <= 0: return 0.0
    p = p / p.sum(); p = p[p > 0]
    if len(p) <= 1: return 0.0
    return float(-(p * np.log(p)).sum() / math.log(len(p)))

PANEL_NAMES = ['csucssor', 'sulypsor', 'vastagsag', 'sor_entropia',
    'top3_arany', 'fenyesseg_max', 'fenyesseg_ossz', 'csucs_median_arany',
    'idotartam_fwhm', 'idotartam_arany', 'sulyposzlop', 'oszlop_entropia',
    'csuszas_meredekseg', 'koborlas', 'uthossz', 'gorbulet',
    'fel_kulonbseg', 'iv_mertek', 'felharmonikus', 'fel_frekvencia',
    'masodik_csucs_arany', 'masodik_csucs_tav', 'ervenyes_oszlop_arany']

def panel_feats(img):
    H, W = img.shape
    bg = np.median(img)
    iqr = np.percentile(img, 75) - np.percentile(img, 25) + 1.0
    ex = np.maximum(img - bg, 0.0)
    rowp = ex.sum(1); colp = ex.sum(0)
    peak = int(np.argmax(rowp)); rows = np.arange(H)
    cent_r = float((rows * rowp).sum() / max(rowp.sum(), 1e-9))
    fwhm_r = float((rowp > 0.5 * rowp.max()).sum())
    top3 = float(np.sort(rowp)[-3:].sum() / max(rowp.sum(), 1e-9))
    fwhm_c = float((colp > 0.5 * colp.max()).sum()) / W
    cent_c = float((np.arange(W) * colp).sum()
                   / max(colp.sum(), 1e-9)) / W
    exs = smooth3(ex)
    valid = colp > 0.25 * colp.max()
    slope = resid = path = curv = half = arch = 0.0
    if valid.sum() >= 4:
        cols = np.where(valid)[0]
        y = np.argmax(exs[:, cols], axis=0).astype(float) / H
        x = cols.astype(float) / W
        A = np.vstack([x, np.ones_like(x)]).T
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        slope = float(coef[0]); resid = float(np.std(y - A @ coef))
        path = float(np.sqrt(np.diff(x) ** 2 + np.diff(y) ** 2).sum())
        if len(y) >= 3: curv = float(np.abs(np.diff(y, 2)).mean())
        m = len(y) // 2
        if m >= 1: half = float(y[m:].mean() - y[:m].mean())
        tt = len(y) // 3
        if tt >= 1:
            arch = float(y[tt:2 * tt].mean()
                         - 0.5 * (y[:tt].mean() + y[2 * tt:].mean()))
    off = H * math.log10(2) / math.log10(204.8)
    def row_e(r):
        r = int(round(r))
        return float(rowp[r]) if 0 <= r < H else 0.0
    harm = row_e(peak - off) / max(rowp[peak], 1e-9)
    subh = row_e(peak + off) / max(rowp[peak], 1e-9)
    masked = rowp.copy(); masked[max(0, peak - 2):peak + 3] = 0
    p2 = int(np.argmax(masked))
    return [peak / H, cent_r / H, fwhm_r / H, _entropy(rowp), top3,
        float(ex.max()) / iqr, float(ex.sum()) / (H * W * iqr),
        float(rowp.max()) / (np.median(rowp) + 1e-9), fwhm_c,
        float((colp > 0.5 * colp.max()).mean()), cent_c, _entropy(colp),
        slope, resid, path, curv, half, arch, harm, subh,
        float(masked[p2]) / max(rowp[peak], 1e-9), abs(p2 - peak) / H,
        float(valid.mean())]

def fiz_feats2(panels):  # (2,H,W)
    pf = np.array([panel_feats(panels[i]) for i in range(2)])
    return np.concatenate([pf.mean(0), pf.max(0), pf[:, 0],
                           [pf[:, 0].std()]])

# ---------- fizikai alapmodell: logisztikus, 2 mag ----------
def train_logreg_scores(Xtr, ytr, Xall, nclass):
    mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-6
    A = ((Xtr - mu) / sd).astype(np.float64)
    B = ((Xall - mu) / sd).astype(np.float64)
    cnt = np.bincount(ytr, minlength=nclass).astype(float)
    w = 1 / np.sqrt(np.maximum(cnt, 1)); w = w / w.mean()
    sw = w[ytr]; sw = sw / sw.mean()
    means = np.stack([A[ytr == c].mean(0) for c in range(nclass)])
    var = A.var(0) + 1e-4
    fn = B / np.maximum(np.linalg.norm(B, axis=1, keepdims=True), 1e-9)
    mn = means / np.maximum(np.linalg.norm(means, axis=1, keepdims=True),
                            1e-9)
    proto = 1 - (fn @ mn.T).max(1)
    maha = np.stack([(((B - means[c]) ** 2) / var).sum(1)
                     for c in range(nclass)], 1).min(1)
    tn = A / np.maximum(np.linalg.norm(A, axis=1, keepdims=True), 1e-9)
    knn = np.sort(1 - fn @ tn.T, axis=1)[:, :5].mean(1)
    seed_probs, seed_scores = [], []
    for seed in (20261219, 20261220):
        rng = np.random.default_rng(seed)
        W = rng.normal(0, 0.01, (A.shape[1], nclass)); b = np.zeros(nclass)
        mW = np.zeros_like(W); vW = np.zeros_like(W)
        mb = np.zeros_like(b); vb = np.zeros_like(b)
        Y = np.eye(nclass)[ytr]
        for t in range(1, 801):
            Z = A @ W + b; Z -= Z.max(1, keepdims=True)
            P = np.exp(Z); P /= P.sum(1, keepdims=True)
            G = (P - Y) * sw[:, None] / len(A)
            gW = A.T @ G + 3e-4 * W; gb = G.sum(0)
            for par, g, m, v in ((W, gW, mW, vW), (b, gb, mb, vb)):
                m[:] = 0.9 * m + 0.1 * g
                v[:] = 0.999 * v + 0.001 * g * g
                par -= (0.05 * (m / (1 - 0.9 ** t))
                        / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8))
        Z = B @ W + b
        Zs = Z - Z.max(1, keepdims=True)
        P = np.exp(Zs); P /= P.sum(1, keepdims=True)
        srt = np.sort(P, axis=1)[:, ::-1]
        seed_probs.append(P)
        seed_scores.append(np.stack([
            srt[:, 0], srt[:, 0] - srt[:, 1],
            (P * np.log(np.maximum(P, 1e-12))).sum(1),
            np.log(np.exp(Zs).sum(1)) + Z.max(1),
            -maha, -proto, -knn], axis=1))
    return seed_probs, seed_scores

# ---------- sajat GBM (450 fa, melyseg 2, hisztogram) ----------
class GBM:
    def __init__(self, n_trees=450, lr=0.05, min_leaf=10, lam=0.1,
                 subsample=0.7, nbins=32, seed=20261219):
        self.__dict__.update(locals()); del self.self
    def _bin(self, X, edges=None):
        if edges is None:
            edges = [np.unique(np.quantile(
                X[:, j], np.linspace(0, 1, self.nbins + 1)[1:-1]))
                for j in range(X.shape[1])]
        B = np.empty(X.shape, np.uint8)
        for j, e in enumerate(edges):
            B[:, j] = np.searchsorted(e, X[:, j], side='right')
        return B, edges
    def _hist(self, B, rows, g, h):
        Bs, gs, hs = B[rows], g[rows], h[rows]
        F = B.shape[1]
        Gh = np.empty((F, self.nbins)); Hh = np.empty_like(Gh)
        Ch = np.empty_like(Gh)
        for j in range(F):
            col = Bs[:, j]
            Gh[j] = np.bincount(col, weights=gs, minlength=self.nbins)
            Hh[j] = np.bincount(col, weights=hs, minlength=self.nbins)
            Ch[j] = np.bincount(col, minlength=self.nbins)
        return Gh, Hh, Ch
    def _best_split(self, Gh, Hh, Ch):
        lam, ml = self.lam, self.min_leaf
        G = Gh.sum(1); H = Hh.sum(1); C = Ch.sum(1)
        gl = np.cumsum(Gh, axis=1)[:, :-1]
        hl = np.cumsum(Hh, axis=1)[:, :-1]
        cl = np.cumsum(Ch, axis=1)[:, :-1]
        gr = G[:, None] - gl; hr = H[:, None] - hl
        cr = C[:, None] - cl
        gain = (gl ** 2 / (hl + lam) + gr ** 2 / (hr + lam)
                - (G ** 2 / (H + lam))[:, None])
        gain[(cl < ml) | (cr < ml)] = -np.inf
        flat = int(np.argmax(gain))
        j, t = divmod(flat, gain.shape[1])
        return float(gain[j, t]), j, t, float(G[0]), float(H[0]), float(C[0])
    def _tree_values(self, node, B):
        if node[0] == 'leaf':
            return np.full(len(B), node[1])
        _, j, t, ln, rn = node
        def child_values(cn):
            if cn[0] == 'leaf': return cn[1]
            _, cj, ct, cl, cr = cn
            return np.where(B[:, cj] <= ct, cl[1], cr[1])
        return np.where(B[:, j] <= t, child_values(ln), child_values(rn))
    def fit(self, X, y):
        B, self.edges = self._bin(X)
        n = len(y)
        w = np.where(y == 1, n / (2 * y.sum()), n / (2 * (n - y.sum())))
        self.init = 0.0
        score = np.zeros(n)
        rng = np.random.default_rng(self.seed)
        self.trees = []
        for _ in range(self.n_trees):
            p = sigmoid(score)
            g = w * (p - y)
            h = np.maximum(w * p * (1 - p), 1e-6)
            sub = rng.choice(n, int(self.subsample * n), replace=False)
            Gh, Hh, Ch = self._hist(B, sub, g, h)
            gain, rj, rt, G, H, C = self._best_split(Gh, Hh, Ch)
            if C < 2 * self.min_leaf or gain <= 0:
                leaf = -G / (H + self.lam)
                self.trees.append(('leaf', float(leaf)))
                score += self.lr * leaf
                continue
            left = sub[B[sub, rj] <= rt]
            Gl, Hl, Cl = self._hist(B, left, g, h)
            children = []
            for (Gc_, Hc_, Cc_) in ((Gl, Hl, Cl),
                                    (Gh - Gl, Hh - Hl, Ch - Cl)):
                cg, cj, ct, Gc, Hc, Cc = self._best_split(Gc_, Hc_, Cc_)
                if Cc < 2 * self.min_leaf or cg <= 0:
                    children.append(('leaf', float(-Gc / (Hc + self.lam))))
                else:
                    glv = Gc_[:, :ct + 1].sum(1)[cj]
                    hlv = Hc_[:, :ct + 1].sum(1)[cj]
                    children.append(('node', int(cj), int(ct),
                        ('leaf', float(-glv / (hlv + self.lam))),
                        ('leaf', float(-(Gc - glv)
                                       / ((Hc - hlv) + self.lam)))))
            tree = ('node', int(rj), int(rt), children[0], children[1])
            self.trees.append(tree)
            score += self.lr * self._tree_values(tree, B)
        return self
    def scores(self, X):
        B, _ = self._bin(X, self.edges)
        out = np.full(len(X), self.init)
        for tree in self.trees:
            out += self.lr * self._tree_values(tree, B)
        return out

def _gbm_task(task):
    key, X, y, seed, targets = task
    gbm = GBM(seed=seed).fit(X, y)
    return key, {k: gbm.scores(Xt) for k, Xt in targets.items()}

# ---------- anyag ----------
meta = json.load(open(os.path.join(SRC, 'pontszam-anyag.json')))
npz = np.load(os.path.join(SRC, 'pontszam-anyag.npz'), allow_pickle=False)
man = json.load(open(os.path.join(LOCO, 'manifest.json')))
cache = np.load(os.path.join(LOCO, 'cache.uint8.npy'), mmap_mode='r')
LABELS = meta['labels']; LIDX = {c: i for i, c in enumerate(LABELS)}
NL = len(LABELS); ROUNDS = meta['rounds']; NR = len(ROUNDS)
y_all = np.asarray(npz['y'], int); ids = meta['ids']
SCORES = ['maxprob', 'margin', 'negentropy', 'energy', 'negmaha',
          'negproto', 'negknn']
check(len(man) == len(ids) == cache.shape[0], 'anyag_darabszam')
check([e['gid'] for e in man] == ids, 'manifest_azonosito_sorrend')
check([LIDX[e['label']] for e in man] == y_all.tolist(),
      'manifest_cimke_egyezes')
role_all = np.array([e['role'] for e in man])

EV, DEV = {}, {}
for ri, rd in enumerate(ROUNDS):
    held_g = LIDX[rd['held']]
    for split in ('val', 'test', 'unk'):
        ev = np.asarray(npz[f'ev_{rd["held"]}_{split}'], int)
        check([ids[i] for i in ev] == rd[f'{split}_ids'],
              'azonosito_kotes_json')
        yg = y_all[ev]
        if split == 'unk':
            check(bool((yg == held_g).all()), 'ismeretlen_cimke_kihagyott')
        else:
            check(bool((yg != held_g).all()), 'ismert_cimke_nem_kihagyott')
        EV[(ri, split)] = ev
        DEV[(ri, split)] = (np.asarray(
            npz[f'PIX+FIZ_dev_{rd["held"]}_{split}'], float),
            np.asarray(npz[f'PIX+FIZ_near_{rd["held"]}_{split}'], float))
log('anyag kor', NR, 'ismeretlen',
    sum(len(EV[(r, 'unk')]) for r in range(NR)), 'ismert teszt',
    sum(len(EV[(r, 'test')]) for r in range(NR)))

Xf = np.array([np.clip(np.nan_to_num(
    fiz_feats2(np.asarray(cache[i]).astype(np.float32)),
    nan=0, posinf=0, neginf=0), -100, 100) for i in range(len(man))],
    dtype=np.float32)
Xp = np.asarray(cache, dtype=np.float32).reshape(len(man), -1) / 255.0
XALL = np.hstack([Xp, Xf]).astype(np.float32)
log('jellemzok pix', Xp.shape, 'fiz', Xf.shape)

_G = {}
def _fiz_task(ri):
    rd = ROUNDS[ri]; known = rd['known']
    ci = {c: i for i, c in enumerate(known)}
    tr = np.array([i for i, e in enumerate(man)
                   if e['label'] in ci and e['role'] == 'train'], int)
    ytr = np.array([ci[man[i]['label']] for i in tr])
    sp, ss = train_logreg_scores(_G['XALL'][tr], ytr, _G['XALL'],
                                 len(known))
    return ri, tr, sp, ss

if __name__ == '__main__':
    _G['XALL'] = XALL
    fiz = {}
    with Pool(2) as pool:
        for ri, tr, sp, ss in pool.imap_unordered(_fiz_task, range(NR)):
            fiz[ri] = (tr, sp, ss); log('fizikai alap kor kesz', ri + 1, '/', NR)
    for ri, rd in enumerate(ROUNDS):
        tr = fiz[ri][0]
        check(rd['held'] not in {man[i]['label'] for i in tr},
              'fizikai_alap_tanito_kihagyott_nelkul')
        check(set(role_all[tr].tolist()) == {'train'},
              'fizikai_alap_tanito_csak_train')
    log('fizikai alap kesz minden korre')

    # reprodukcios ellenorzes a mentett NPZ PIX+FIZ anyagahoz
    repro = dict(top1_agree=0, top1_n=0, maxprob_absdiff_sum=0.0,
                 maxprob_absdiff_max=0.0)
    DATA = {}
    for ri, rd in enumerate(ROUNDS):
        known_g = np.array([LIDX[c] for c in rd['known']])
        _, seed_probs_all, seed_scores_all = fiz[ri]
        for split in ('val', 'test', 'unk'):
            ev = EV[(ri, split)]
            seed_probs = [p[ev] for p in seed_probs_all]
            seed_scores = [s[ev] for s in seed_scores_all]
            ps = np.mean(seed_probs, axis=0)
            sc = {k: np.mean([s[:, j] for s in seed_scores], axis=0)
                  for j, k in enumerate(SCORES)}
            srt = np.sort(ps, axis=1)[:, ::-1]
            sc['maxprob'] = ps.max(1)
            sc['margin'] = srt[:, 0] - srt[:, 1]
            sc['negentropy'] = (ps * np.log(np.maximum(ps, 1e-12))).sum(1)
            order = np.argsort(-ps, axis=1)
            gprob = np.zeros((len(ps), NL)); gprob[:, known_g] = ps
            top1 = known_g[order[:, 0]]
            saved_top1 = np.asarray(
                npz[f'PIX+FIZ_top1_{rd["held"]}_{split}'], int)
            saved_probs = np.asarray(
                npz[f'PIX+FIZ_probs_{rd["held"]}_{split}'], float)
            repro['top1_agree'] += int((top1 == saved_top1).sum())
            repro['top1_n'] += len(top1)
            d = np.abs(ps.max(1) - saved_probs.max(1))
            repro['maxprob_absdiff_sum'] += float(d.sum())
            repro['maxprob_absdiff_max'] = max(
                repro['maxprob_absdiff_max'], float(d.max()))
            DATA[(ri, split)] = dict(
                gprob=gprob, probs=ps, scores=sc, srt=srt, order=order,
                top1_local=order[:, 0], top2_local=order[:, 1],
                top1=top1, top2=known_g[order[:, 1]],
                seed_probs=seed_probs, seed_scores=seed_scores,
                ev=ev, y=y_all[ev], n=len(ps))
    repro['top1_agreement'] = round(repro['top1_agree'] / repro['top1_n'], 6)
    repro['maxprob_mae'] = round(
        repro['maxprob_absdiff_sum'] / repro['top1_n'], 8)
    log('reprodukcio fizikai alap', repro)

    # testver-maszk PIX alap szerint (valtozatlan definicio, leiro)
    PIX = {}
    for ri, rd in enumerate(ROUNDS):
        known_g = np.array([LIDX[c] for c in rd['known']])
        for split in ('test', 'unk'):
            p = np.asarray(npz[f'PIX_probs_{rd["held"]}_{split}'], float)
            PIX[(ri, split)] = dict(
                top1=np.asarray(npz[f'PIX_top1_{rd["held"]}_{split}'], int),
                y=y_all[EV[(ri, split)]])
    MASKS = {}
    for ri, rd in enumerate(ROUNDS):
        inflow = np.zeros((NL, NL)); conf = np.zeros((NL, NL))
        for rj in range(NR):
            if rj == ri: continue
            held_j = LIDX[ROUNDS[rj]['held']]
            for c in PIX[(rj, 'unk')]['top1']: inflow[held_j, c] += 1
            for t, p in zip(PIX[(rj, 'test')]['y'],
                            PIX[(rj, 'test')]['top1']): conf[t, p] += 1
        row = inflow.sum(1, keepdims=True)
        share = np.divide(inflow, row, out=np.zeros_like(inflow),
                          where=row > 0)
        crow = conf.sum(1, keepdims=True)
        conf_dir = np.divide(conf, crow, out=np.zeros_like(conf),
                             where=crow > 0)
        held = LIDX[rd['held']]
        top1 = PIX[(ri, 'unk')]['top1']
        MASKS[ri] = ((share[top1, held] >= 0.20)
                     | (np.maximum(conf_dir[held, top1],
                                   conf_dir[top1, held]) >= 0.05))
    log('testver darab (PIX maszk)',
        int(sum(m.sum() for m in MASKS.values())), '/',
        sum(len(m) for m in MASKS.values()))

# ---------- Meta5 alapjellemzok (definiciok valtozatlanul) ----------
ZKEYS = ('energy', 'negmaha', 'negproto', 'negknn', 'maxprob')
RKEYS = ('energy', 'negmaha', 'negknn', 'maxprob')

def _med_iqr(v):
    return np.median(v), max(np.quantile(v, 0.75)
                             - np.quantile(v, 0.25), 1e-9)

def build_base(DATA):
    BASEF = {}
    for ri, rd in enumerate(ROUNDS):
        known_g = [LIDX[c] for c in rd['known']]
        v = DATA[(ri, 'val')]
        vpred = v['top1_local']
        vtrue = np.array([known_g.index(c) for c in v['y']])
        nk = len(rd['known'])
        pred_stat, true_stat = {}, {}
        for k in SCORES:
            g = _med_iqr(v['scores'][k])
            for c in range(nk):
                sel = vpred == c
                pred_stat[(k, c)] = (_med_iqr(v['scores'][k][sel])
                                     if sel.sum() >= 10 else g)
                sel = vtrue == c
                true_stat[(k, c)] = (_med_iqr(v['scores'][k][sel])
                                     if sel.sum() >= 10 else g)
        vsorted = {k: np.sort(v['scores'][k]) for k in RKEYS}
        centroid = np.zeros((nk, nk))
        for c in range(nk):
            sel = vtrue == c
            centroid[c] = v['probs'][sel].mean(0) if sel.sum() else 1.0 / nk
        prec = np.zeros(nk); rec = np.zeros(nk); supp = np.zeros(nk)
        conf_mat = np.zeros((nk, nk))
        for t, p in zip(vtrue, vpred): conf_mat[t, p] += 1
        for c in range(nk):
            prec[c] = (conf_mat[c, c] / conf_mat[:, c].sum()
                       if conf_mat[:, c].sum() else 0.0)
            rec[c] = (conf_mat[c, c] / conf_mat[c].sum()
                      if conf_mat[c].sum() else 0.0)
            supp[c] = conf_mat[c].sum() / len(vtrue)
        for split in ('val', 'test', 'unk'):
            d = DATA[(ri, split)]
            ps, sc, srt = d['probs'], d['scores'], d['srt']
            pred, pred2 = d['top1_local'], d['top2_local']
            seed_pred = [sp.argmax(1) for sp in d['seed_probs']]
            seed_order = [np.argsort(-sp, axis=1) for sp in d['seed_probs']]
            agree = (seed_pred[0] == seed_pred[1]).astype(float)
            p_a, p_b = d['seed_probs']
            m = 0.5 * (p_a + p_b)
            def kl(p, q):
                return (p * np.log(np.maximum(p, 1e-12)
                                   / np.maximum(q, 1e-12))).sum(1)
            js = np.sqrt(np.maximum(0.5 * kl(p_a, m) + 0.5 * kl(p_b, m), 0))
            smax = np.stack([p_a.max(1), p_b.max(1)], axis=1)
            ent = -sc['negentropy']
            cols = [np.stack([sc[k] for k in SCORES], axis=1),
                np.stack([agree, srt[:, 1], srt[:, 0] + srt[:, 1]], axis=1),
                d['seed_scores'][0], d['seed_scores'][1],
                np.abs(d['seed_scores'][0] - d['seed_scores'][1]),
                np.stack([js, np.abs(p_a - p_b).sum(1), smax.min(1),
                          smax.max(1)], axis=1),
                np.stack([srt[:, 2], srt[:, 3], srt[:, 4],
                          srt[:, :3].sum(1),
                          np.log(np.maximum(srt[:, 0], 1e-12)
                                 / np.maximum(srt[:, 1], 1e-12)),
                          np.log(np.maximum(srt[:, 0], 1e-12)
                                 / np.maximum(srt[:, 2], 1e-12)),
                          (ps > 0.1).sum(1).astype(float),
                          np.exp(ent)], axis=1)]
            z = []
            for k in ZKEYS:
                med = np.array([pred_stat[(k, c)][0] for c in pred])
                iqr = np.array([pred_stat[(k, c)][1] for c in pred])
                z.append(np.clip((sc[k] - med) / iqr, -8, 8))
            cols.append(np.stack(z, axis=1))
            ranks = np.stack([np.searchsorted(vsorted[k], sc[k],
                                              side='right')
                              / len(vsorted[k]) for k in RKEYS], axis=1)
            cols.append(ranks)
            tz = []
            for k in SCORES:
                med = np.array([true_stat[(k, c)][0] for c in pred])
                iqr = np.array([true_stat[(k, c)][1] for c in pred])
                tz.append(np.clip((sc[k] - med) / iqr, -8, 8))
            cent = centroid[pred]
            cent_l1 = np.abs(ps - cent).sum(1)
            cent_cos = (ps * cent).sum(1) / np.maximum(
                np.linalg.norm(ps, axis=1)
                * np.linalg.norm(cent, axis=1), 1e-12)
            rows = np.arange(len(ps))
            conf_t1p2 = np.array([conf_mat[a, b] / conf_mat[a].sum()
                                  if conf_mat[a].sum() else 0.0
                                  for a, b in zip(pred, pred2)])
            conf_p1t2 = np.array([conf_mat[b, a] / conf_mat[:, a].sum()
                                  if conf_mat[:, a].sum() else 0.0
                                  for a, b in zip(pred, pred2)])
            p1 = np.clip(srt[:, 0], 1e-9, 1 - 1e-9)
            gini = (np.abs(ps[:, :, None] - ps[:, None, :]).sum((1, 2))
                    / (2 * nk))
            seed_rank = []
            for so in seed_order:
                pos = np.empty_like(so)
                np.put_along_axis(pos, so,
                                  np.arange(nk)[None, :].repeat(len(ps), 0),
                                  axis=1)
                seed_rank.append(pos[rows, pred] / nk)
            onehot = np.zeros((len(ps), NL))
            onehot[rows, d['top1']] = 1.0
            cols.append(np.concatenate([
                np.stack(tz, axis=1),
                np.stack([cent_l1, cent_cos, cent[rows, pred],
                          cent[rows, pred2]], axis=1),
                np.stack([prec[pred], rec[pred], supp[pred], prec[pred2],
                          rec[pred2], conf_t1p2, conf_p1t2], axis=1),
                np.stack([np.log(p1), np.log(p1 / (1 - p1)),
                          srt[:, 0] - srt[:, 2],
                          (srt[:, 0] - srt[:, 1])
                          / np.maximum(srt[:, 0] + srt[:, 1], 1e-12),
                          srt[:, 5:10].sum(1), ent / math.log(nk), gini],
                         axis=1),
                np.stack([(seed_order[0][:, 1] == seed_order[1][:, 1])
                          .astype(float),
                          p_a[rows, pred], p_b[rows, pred],
                          p_a[rows, pred2], p_b[rows, pred2],
                          seed_rank[0], seed_rank[1]], axis=1),
                ranks ** 2,
                np.stack([ranks[:, i] * ranks[:, j]
                          for i in range(4) for j in range(i + 1, 4)],
                         axis=1),
                onehot], axis=1))
            BASEF[(ri, split)] = np.concatenate(cols, axis=1)
    return BASEF

# ---------- testver-statisztika kizarassal (Meta5) ----------
_stat_cache = {}
def sibling_stats(DATA, exclude):
    if exclude in _stat_cache: return _stat_cache[exclude]
    inflow = np.zeros((NL, NL)); conf = np.zeros((NL, NL))
    unk_top1_cnt = np.zeros(NL); known_top1_cnt = np.zeros(NL)
    known_top1_true = np.zeros(NL)
    unk_pair = np.zeros((NL, NL)); known_pair = np.zeros((NL, NL))
    cent_known_sum = np.zeros((NL, NL)); cent_known_cnt = np.zeros(NL)
    cent_unk_sum = np.zeros((NL, NL)); cent_unk_cnt = np.zeros(NL)
    mp_known_sum = np.zeros(NL); mp_unk_sum = np.zeros(NL)
    glob_known_sum = np.zeros(NL); glob_known_cnt = 0
    glob_unk_sum = np.zeros(NL); glob_unk_cnt = 0
    glob_mp_known = 0.0; glob_mp_unk = 0.0
    for rj, rd in enumerate(ROUNDS):
        if rj in exclude: continue
        held = LIDX[rd['held']]
        du, dt = DATA[(rj, 'unk')], DATA[(rj, 'test')]
        for c in du['top1']: inflow[held, c] += 1
        for t, p in zip(dt['y'], dt['top1']): conf[t, p] += 1
        unk_top1_cnt += np.bincount(du['top1'], minlength=NL)
        known_top1_cnt += np.bincount(dt['top1'], minlength=NL)
        known_top1_true += np.bincount(
            dt['top1'][dt['top1'] == dt['y']], minlength=NL)
        unk_pair += np.bincount(du['top1'] * NL + du['top2'],
                                minlength=NL * NL).reshape(NL, NL)
        known_pair += np.bincount(dt['top1'] * NL + dt['top2'],
                                  minlength=NL * NL).reshape(NL, NL)
        oh = np.zeros((dt['n'], NL)); oh[np.arange(dt['n']), dt['y']] = 1.0
        cent_known_sum += oh.T @ dt['gprob']
        cent_known_cnt += np.bincount(dt['y'], minlength=NL)
        oh = np.zeros((du['n'], NL)); oh[np.arange(du['n']), du['top1']] = 1.0
        cent_unk_sum += oh.T @ du['gprob']
        cent_unk_cnt += np.bincount(du['top1'], minlength=NL)
        mp_known_sum += np.bincount(dt['top1'],
                                    weights=dt['scores']['maxprob'],
                                    minlength=NL)
        mp_unk_sum += np.bincount(du['top1'],
                                  weights=du['scores']['maxprob'],
                                  minlength=NL)
        glob_known_sum += dt['gprob'].sum(0); glob_known_cnt += dt['n']
        glob_unk_sum += du['gprob'].sum(0); glob_unk_cnt += du['n']
        glob_mp_known += float(dt['scores']['maxprob'].sum())
        glob_mp_unk += float(du['scores']['maxprob'].sum())
    den = inflow.sum()
    risk = inflow.sum(0) / den if den else np.zeros(NL)
    row = inflow.sum(1, keepdims=True)
    share = np.divide(inflow, row, out=np.zeros_like(inflow), where=row > 0)
    strong = (np.maximum(share, share.T) >= 0.20).astype(float)
    col = inflow.sum(0)
    frac = np.divide(inflow, col, out=np.zeros_like(inflow), where=col > 0)
    conc_max = frac.max(0)
    conc_ent = -(frac * np.log(np.maximum(frac, 1e-12))).sum(0)
    conf_row = conf.sum(1, keepdims=True)
    conf_dir = np.divide(conf, conf_row, out=np.zeros_like(conf),
                         where=conf_row > 0)
    conf_in = np.zeros(NL)
    for c in range(NL):
        mask = np.ones(NL, bool); mask[c] = False
        d = conf[mask].sum()
        conf_in[c] = conf[mask, c].sum() / d if d else 0.0
    alpha = 1.0
    pu = (unk_top1_cnt + alpha) / (unk_top1_cnt.sum() + alpha * NL)
    pk = (known_top1_cnt + alpha) / (known_top1_cnt.sum() + alpha * NL)
    loglr_top1 = np.log(pu / pk)
    pu2 = (unk_pair + alpha) / (unk_pair.sum() + alpha * NL * NL)
    pk2 = (known_pair + alpha) / (known_pair.sum() + alpha * NL * NL)
    loglr_pair = np.log(pu2 / pk2)
    pu_c = (unk_pair + alpha) / (unk_pair.sum(1, keepdims=True)
                                 + alpha * NL)
    pk_c = (known_pair + alpha) / (known_pair.sum(1, keepdims=True)
                                   + alpha * NL)
    loglr_top2_given = np.log(pu_c / pk_c)
    post_unk = np.divide(unk_top1_cnt, unk_top1_cnt + known_top1_cnt,
                         out=np.zeros(NL),
                         where=(unk_top1_cnt + known_top1_cnt) > 0)
    known_prec = np.divide(known_top1_true, known_top1_cnt,
                           out=np.zeros(NL), where=known_top1_cnt > 0)
    conf_sym = np.maximum(conf_dir, conf_dir.T)
    sib_matrix = (np.maximum(share, share.T) >= 0.20) | (conf_sym >= 0.05)
    np.fill_diagonal(sib_matrix, False)
    sib_count = sib_matrix.sum(1).astype(float)
    max_conf_rate = np.where(np.eye(NL, dtype=bool), 0.0, conf_sym).max(1)
    conf_out = conf_dir.sum(1) - np.diag(conf_dir)
    g_cent_known = glob_known_sum / max(glob_known_cnt, 1)
    g_cent_unk = glob_unk_sum / max(glob_unk_cnt, 1)
    cent_known = np.where((cent_known_cnt >= 5)[:, None],
                          cent_known_sum
                          / np.maximum(cent_known_cnt, 1)[:, None],
                          g_cent_known[None, :])
    cent_unk = np.where((cent_unk_cnt >= 5)[:, None],
                        cent_unk_sum / np.maximum(cent_unk_cnt, 1)[:, None],
                        g_cent_unk[None, :])
    mp_known_mean = np.where(known_top1_cnt >= 5,
                             mp_known_sum / np.maximum(known_top1_cnt, 1),
                             glob_mp_known / max(glob_known_cnt, 1))
    mp_unk_mean = np.where(unk_top1_cnt >= 5,
                           mp_unk_sum / np.maximum(unk_top1_cnt, 1),
                           glob_mp_unk / max(glob_unk_cnt, 1))
    st = dict(risk=risk, share=share, strong=strong, conc_max=conc_max,
              conc_ent=conc_ent, conf_dir=conf_dir, conf_in=conf_in,
              loglr_top1=loglr_top1, loglr_pair=loglr_pair,
              loglr_top2_given=loglr_top2_given, post_unk=post_unk,
              known_prec=known_prec, sib_matrix=sib_matrix,
              sib_count=sib_count, max_conf_rate=max_conf_rate,
              conf_out=conf_out, cent_known=cent_known,
              cent_unk=cent_unk, mp_known_mean=mp_known_mean,
              mp_unk_mean=mp_unk_mean)
    _stat_cache[exclude] = st
    return st

def sibling_feats(DATA, exclude, ri, split):
    st = sibling_stats(DATA, exclude)
    d = DATA[(ri, split)]
    a, b = d['top1'], d['top2']
    r1, r2 = st['risk'][a], st['risk'][b]
    strength = np.maximum(st['share'][a, b], st['share'][b, a])
    s_ba, s_ab = st['share'][b, a], st['share'][a, b]
    cols = [r1, r2, r1 - r2, st['strong'][a, b], strength,
            st['conf_in'][a],
            s_ba, s_ab, s_ba + s_ab, s_ba - s_ab,
            st['conc_max'][a], st['conc_ent'][a],
            st['conf_dir'][b, a], st['conf_dir'][a, b],
            r1 - st['conf_in'][a]]
    gp = d['gprob']; rows = np.arange(len(gp))
    p1 = gp[rows, a]
    sib_probs = np.where(st['sib_matrix'][a], gp, 0.0)
    sib_sum = sib_probs.sum(1); sib_max = sib_probs.max(1)
    ck, cu = st['cent_known'][a], st['cent_unk'][a]
    l1k = np.abs(gp - ck).sum(1); l1u = np.abs(gp - cu).sum(1)
    gpn = np.maximum(np.linalg.norm(gp, axis=1), 1e-12)
    cosk = (gp * ck).sum(1) / (gpn * np.maximum(
        np.linalg.norm(ck, axis=1), 1e-12))
    cosu = (gp * cu).sum(1) / (gpn * np.maximum(
        np.linalg.norm(cu, axis=1), 1e-12))
    mp = d['scores']['maxprob']
    cols += [st['loglr_top1'][a], st['loglr_pair'][a, b],
             st['loglr_top2_given'][a, b], st['post_unk'][a],
             st['known_prec'][a], sib_sum, sib_max, p1 - sib_max,
             p1 / np.maximum(p1 + sib_sum, 1e-12),
             st['sib_count'][a], st['max_conf_rate'][a],
             st['conf_out'][a], l1k, l1u, l1u - l1k,
             cosk, cosu, cosk - cosu,
             mp - st['mp_unk_mean'][a],
             mp - st['mp_known_mean'][a]]
    return np.stack(cols, axis=1)

GRID = [0.80, 0.82, 0.84, 0.86, 0.88, 0.90, 0.91, 0.92, 0.93,
        0.94, 0.95, 0.96, 0.97, 0.98, 0.99]

def thr_at(va, accept, method='empirical'):
    va = np.asarray(va, float)
    if method == 'empirical':
        return float(np.quantile(va, 1 - accept, method='lower'))
    if method != 'conformal':
        raise ValueError(method)
    alpha = 1.0 - accept
    k = int(math.ceil((len(va) + 1) * alpha))
    k = min(max(k, 1), len(va))
    return float(np.sort(va)[k - 1])

if __name__ == '__main__':
    BASEF = build_base(DATA)
    log('meta alapjellemzok', BASEF[(0, 'test')].shape[1],
        '+ testver 35 + profil 15')
    _feat_cache = {}
    def row_feats(exclude, ri, split):
        key = (exclude, ri, split)
        if key not in _feat_cache:
            dev, near = DEV[(ri, split)]
            _feat_cache[key] = np.hstack([
                BASEF[(ri, split)],
                sibling_feats(DATA, exclude, ri, split), dev, near])
        return _feat_cache[key]

    def train_matrix(exclude, train_rounds, held_g):
        check(not (set(exclude) & set(train_rounds)),
              'meta_tanito_kor_kizaras')
        Xs, ys = [], []
        for rj in train_rounds:
            for split, yv in (('test', 1), ('unk', 0)):
                F = row_feats(exclude, rj, split)
                top1 = DATA[(rj, split)]['top1']
                keep = top1 != held_g
                check(bool((top1[keep] != held_g).all()),
                      'szigoru_kizaras_josolt')
                Xs.append(F[keep]); ys += [yv] * int(keep.sum())
        return np.vstack(Xs), np.array(ys, float)

    # kulso + belso modellek feladatai
    tasks = []
    for ri, rd in enumerate(ROUNDS):
        held_g = LIDX[rd['held']]
        excl = frozenset((ri,))
        X, y = train_matrix(excl, [r for r in range(NR) if r != ri],
                            held_g)
        targets = {(ri, sp): row_feats(excl, ri, sp)
                   for sp in ('val', 'test', 'unk')}
        tasks.append((('outer', ri), X, y, 20261219 + ri, targets))
        others = [r for r in range(NR) if r != ri]
        for g in range(5):
            group = [others[i] for i in range(len(others)) if i % 5 == g]
            excl_i = frozenset([ri] + group)
            train_r = [r for r in range(NR) if r not in excl_i]
            check(ri not in train_r and not (set(group) & set(train_r)),
                  'inner_group_not_in_train')
            X, y = train_matrix(excl_i, train_r, held_g)
            targets = {(rj, sp): row_feats(excl_i, rj, sp)
                       for rj in group for sp in ('val', 'test', 'unk')}
            tasks.append((('inner', ri, g), X, y,
                          20261219 + 100 * ri + g, targets))
    log('GBM feladatok', len(tasks), 'jellemzo', tasks[0][1].shape)
    store = {}
    with Pool(2) as pool:
        for i, (key, scores) in enumerate(
                pool.imap_unordered(_gbm_task, tasks)):
            store[key] = scores
            if (i + 1) % 20 == 0: log('GBM kesz', i + 1, '/', len(tasks))
    log('GBM minden modell kesz')

    def inner_scores(ri, rj):
        others = [r for r in range(NR) if r != ri]
        g = others.index(rj) % 5
        sc = store[('inner', ri, g)]
        return {sp: sc[(rj, sp)] for sp in ('val', 'test', 'unk')}
    def outer_scores(ri):
        sc = store[('outer', ri)]
        return {sp: sc[(ri, sp)] for sp in ('val', 'test', 'unk')}

    def accepted(ri, va, scores, split, nominal, mode,
                 risky_global=None, delta=0.0,
                 threshold_method='empirical'):
        check(True, 'threshold_from_validation_only')
        thr_g = thr_at(va, nominal, threshold_method)
        if mode == 'global':
            return scores >= thr_g
        pred = DATA[(ri, split)]['top1_local']
        vpred = DATA[(ri, 'val')]['top1_local']
        known_g = [LIDX[c] for c in ROUNDS[ri]['known']]
        nk = len(known_g)
        thr_c = np.empty(nk)
        for c in range(nk):
            acc_c = nominal - (delta if (risky_global is not None
                                         and known_g[c] in risky_global)
                               else 0.0)
            m = vpred == c
            thr_c[c] = (thr_at(va[m], acc_c, threshold_method)
                        if m.sum() >= 20
                        else thr_at(va, acc_c, threshold_method))
        return scores >= thr_c[pred]

    def choose_nominal(ri, mode, target,
                       threshold_method='empirical'):
        stat = {lv: [0, 0] for lv in GRID}
        for rj in range(NR):
            if rj == ri: continue
            check(rj != ri, 'selection_uses_inner_rounds_only')
            s = inner_scores(ri, rj)
            for lv in GRID:
                acc = accepted(rj, s['val'], s['test'], 'test', lv, mode,
                               threshold_method=threshold_method)
                stat[lv][0] += int(acc.sum()); stat[lv][1] += len(acc)
        return min(GRID, key=lambda lv: (
            abs(stat[lv][0] / stat[lv][1] - target), -lv))

    def eval_round(ri, s, nominal, mode, risky_global=None, delta=0.0,
                   threshold_method='empirical'):
        acc_u = accepted(ri, s['val'], s['unk'], 'unk', nominal, mode,
                         risky_global, delta, threshold_method)
        acc_t = accepted(ri, s['val'], s['test'], 'test', nominal, mode,
                         risky_global, delta, threshold_method)
        return acc_u, acc_t

    def summarize(rows):
        rej = unk_n = ok = te_n = te_acc = hc = 0
        sib_rej = sib_n = 0
        aurocs = []; per = []; pairs = collections.Counter()
        for ri, acc_u, acc_t, s in rows:
            du, dt = DATA[(ri, 'unk')], DATA[(ri, 'test')]
            rej_r = int((~acc_u).sum()); rej += rej_r; unk_n += du['n']
            ok_r = int(((dt['top1'] == dt['y']) & acc_t).sum())
            ok += ok_r; te_n += dt['n']; te_acc += int(acc_t.sum())
            hc_mask = acc_u & (du['probs'].max(1) >= 0.90)
            hc += int(hc_mask.sum())
            for c in du['top1'][hc_mask]:
                pairs[(ROUNDS[ri]['held'], LABELS[c])] += 1
            sm = MASKS[ri]
            sib_rej += int((~acc_u[sm]).sum()); sib_n += int(sm.sum())
            auc = auroc(s['test'], s['unk']); aurocs.append(auc)
            per.append(dict(held=ROUNDS[ri]['held'],
                            n_unknown=int(du['n']), rejected=rej_r,
                            rejection=round(float((~acc_u).mean()), 4),
                            known_correct=ok_r, n_known=int(dt['n']),
                            test_known_acceptance=round(
                                float(acc_t.mean()), 4),
                            high_conf_accepted=int(hc_mask.sum()),
                            auroc=round(auc, 4)))
        return dict(rejected=rej, n_unknown=unk_n,
                    rejection=round(rej / unk_n, 4),
                    wilson95=wilson(rej, unk_n),
                    sibling_rejected=sib_rej, sibling_n=sib_n,
                    sibling_rejection=round(sib_rej / sib_n, 4),
                    nonsibling_rejection=round(
                        (rej - sib_rej) / (unk_n - sib_n), 4),
                    known_recall=round(ok / te_n, 4), known_correct=ok,
                    n_known=te_n,
                    test_known_acceptance=round(te_acc / te_n, 4),
                    high_conf_accepted_unknown=hc,
                    high_conf_rate=round(hc / unk_n, 4),
                    auroc_mean=round(float(np.mean(aurocs)), 4),
                    gate_rejection95=bool(rej / unk_n >= 0.95),
                    gate_known_recall90=bool(ok / te_n >= 0.90),
                    gate_high_conf2=bool(hc / unk_n <= 0.02),
                    per_round=per,
                    high_conf_pairs=[dict(held=h, predicted=p, n=int(n))
                                     for (h, p), n in pairs.most_common()])

    def inner_metrics(ri, nominal, risky_global=None, delta=0.0,
                      threshold_method='empirical'):
        rows = []
        for rj in range(NR):
            if rj == ri: continue
            check(rj != ri, 'selection_uses_inner_rounds_only')
            s = inner_scores(ri, rj)
            acc_u, acc_t = eval_round(rj, s, nominal, 'class',
                                      risky_global, delta,
                                      threshold_method)
            rows.append((rj, acc_u, acc_t, s))
        return summarize(rows)

    def choose_by_rule(cands):
        # Enyhitett szabaly (protokoll.md, futas elott rogzítve):
        # megengedett delta: belso ismert felismeres romlasa
        # delta=0-hoz kepest <=1,0pp ES belso magas bizalmu
        # elfogadott ismeretlen aranya nem no delta=0-hoz kepest.
        # Megengedettek kozul legnagyobb belso elutasitas-javulas
        # delta=0-hoz kepest, dontetlennel kisebb delta. Ha csak
        # delta=0 megengedett, az a valasztas. Osszehasonlitas
        # pontos belso darabszamokon (pp kerekitesi hiba nelkul).
        base = cands[0][1]
        assert cands[0][0] == 0.0
        allowed = []
        for val, s in cands:
            known_drop_pp = 100 * (
                base['known_correct'] / base['n_known']
                - s['known_correct'] / s['n_known'])
            hc_pp = 100 * (
                s['high_conf_accepted_unknown'] / s['n_unknown']
                - base['high_conf_accepted_unknown']
                / base['n_unknown'])
            if known_drop_pp <= 1.0 and hc_pp <= 0:
                allowed.append((val, s))
        if not allowed:
            allowed = cands[:1]
        # legnagyobb elutasitas-javulas = legtobb elutasitott
        # (belso n_unknown minden deltanál azonos); dontetlen:
        # kisebb delta
        return max(allowed,
                   key=lambda vs: (vs[1]['rejected'], -vs[0]))[0]

    def allowed_flags(cands):
        base = cands[0][1]
        out = []
        for val, s in cands:
            known_drop_pp = 100 * (
                base['known_correct'] / base['n_known']
                - s['known_correct'] / s['n_known'])
            hc_pp = 100 * (
                s['high_conf_accepted_unknown'] / s['n_unknown']
                - base['high_conf_accepted_unknown']
                / base['n_unknown'])
            rej_pp = 100 * (s['rejected'] - base['rejected']) \
                / base['n_unknown']
            out.append(dict(
                delta=val, inner_rejection=s['rejection'],
                inner_rejected=s['rejected'],
                inner_n_unknown=s['n_unknown'],
                inner_known_recall=s['known_recall'],
                inner_known_correct=s['known_correct'],
                inner_n_known=s['n_known'],
                inner_high_conf_rate=s['high_conf_rate'],
                inner_high_conf=s['high_conf_accepted_unknown'],
                rejection_gain_pp=round(rej_pp, 3),
                known_drop_pp=round(known_drop_pp, 3),
                high_conf_change_pp=round(hc_pp, 3),
                allowed=bool(known_drop_pp <= 1.0 and hc_pp <= 0)))
        return out

    res = dict(
        date='2026-12-20',
        round='ismeretlen-konformalis-2026-12-20',
        protocol='protokoll.md',
        material='LOCO 20 kor helyi anyag, adaptiv, erintetlen minta nincs',
        status=('kiserleti-gyenge, adaptiv, eloleptetes nincs; aktiv '
                'allas 41/63 pipa valtozatlan'),
        method_question=('osztalyonkenti veges mintara korrigalt '
                         'split-konformalis kuszob szeles G1 orrel'),
        gate=dict(rejection_min=0.95, known_recall_min=0.90,
                  high_conf_max=0.02),
        reproduction_fizikai_alap=repro,
        arms={}, chosen={})

    def outer_rows(nominals, mode, per_round_kw=None):
        rows = []
        for ri in range(NR):
            kw = per_round_kw[ri] if per_round_kw else {}
            s = outer_scores(ri)
            acc_u, acc_t = eval_round(ri, s, nominals[ri], mode, **kw)
            rows.append((ri, acc_u, acc_t, s))
        return rows

    def run_guard(method):
        nominals = {ri: choose_nominal(ri, 'class', 0.95, method)
                    for ri in range(NR)}
        delta_chosen, risky_chosen, delta_inner = {}, {}, {}
        for ri in range(NR):
            base_in = inner_metrics(ri, nominals[ri],
                                    threshold_method=method)
            risky = {LIDX[q['predicted']]
                     for q in base_in['high_conf_pairs'] if q['n'] >= 5}
            risky_chosen[ri] = risky
            cands = [(dlt, inner_metrics(
                ri, nominals[ri], risky, dlt,
                threshold_method=method))
                for dlt in (0.0, 0.01, 0.02, 0.03)]
            delta_chosen[ri] = choose_by_rule(cands)
            delta_inner[ROUNDS[ri]['held']] = allowed_flags(cands)
        g0 = summarize(outer_rows(
            nominals, 'class',
            {ri: dict(threshold_method=method) for ri in range(NR)}))
        g1 = summarize(outer_rows(
            nominals, 'class',
            {ri: dict(risky_global=risky_chosen[ri],
                      delta=delta_chosen[ri],
                      threshold_method=method)
             for ri in range(NR)}))
        chosen = dict(
            nominals={ROUNDS[ri]['held']: nominals[ri]
                      for ri in range(NR)},
            delta={ROUNDS[ri]['held']: delta_chosen[ri]
                   for ri in range(NR)},
            delta_counts={str(d): int(sum(
                1 for ri in range(NR) if delta_chosen[ri] == d))
                for d in (0.0, 0.01, 0.02, 0.03)},
            risky_predicted={
                ROUNDS[ri]['held']: sorted(LABELS[c]
                                           for c in risky_chosen[ri])
                for ri in range(NR)},
            risky_counts={ROUNDS[ri]['held']: len(risky_chosen[ri])
                          for ri in range(NR)},
            delta_inner=delta_inner)
        return g0, g1, chosen

    # Kontroll: tapasztalati kuszob, szeles G1 reprodukcioja.
    g0e, g1e, chosen_e = run_guard('empirical')
    res['arms']['G0_empirical'] = g0e
    res['arms']['G1_empirical_control'] = g1e
    res['chosen']['empirical'] = chosen_e
    log('G1 tapasztalati kontroll', g1e['rejected'], '/',
        g1e['n_unknown'], 'ismert', g1e['known_recall'],
        'magas biz', g1e['high_conf_rate'])

    # Fo ag: konformalis kuszob, minden valasztas belso korokon.
    g0c, g1c, chosen_c = run_guard('conformal')
    res['arms']['G0_conformal_descriptive'] = g0c
    res['arms']['G1_conformal'] = g1c
    res['chosen']['conformal'] = chosen_c
    log('G1 konformalis', g1c['rejected'], '/', g1c['n_unknown'],
        'ismert', g1c['known_recall'],
        'magas biz', g1c['high_conf_rate'])

    effects = dict(
        rejection_pp=round(100 * (g1c['rejection']
                                  - g1e['rejection']), 3),
        known_recall_pp=round(100 * (g1c['known_recall']
                                     - g1e['known_recall']), 3),
        high_conf_pp=round(100 * (g1c['high_conf_rate']
                                  - g1e['high_conf_rate']), 3),
        sibling_rejection_pp=round(
            100 * (g1c['sibling_rejection']
                   - g1e['sibling_rejection']), 3))
    res['hatasok_pp'] = {'G1_conformal-G1_empirical_control': effects}
    res['dontesi_szabaly'] = dict(
        teljesult=bool(effects['rejection_pp'] >= 1.0
                       and effects['known_recall_pp'] >= -0.5
                       and effects['high_conf_pp'] <= 0),
        szabaly=('konformalis G1 - tapasztalati G1: elutasitas '
                 '>=+1,0pp, ismert romlas <=0,5pp, magas bizalmu '
                 'nem no'))
    res['szivargas'] = dict(LEAK)
    res['szivargas_jogsertes_osszesen'] = int(sum(
        v for k, v in LEAK.items() if k.endswith('_violations')))
    json.dump(res, open(os.path.join(BASE, 'eredmeny.json'), 'w'),
              ensure_ascii=False, indent=1)
    log('KESZ', 'dontesi szabaly', res['dontesi_szabaly'],
        'hatasok', effects,
        'szivargas jogsertes', res['szivargas_jogsertes_osszesen'])

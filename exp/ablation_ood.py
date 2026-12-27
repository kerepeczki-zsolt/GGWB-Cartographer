#!/usr/bin/env python3
"""Controlled OOD ablation on the recorded LOCO score material.

Same backbone for every arm: the recorded PIX+FIZ probabilities of
the 2026-12-20 LOCO rounds (20 rounds, 970 unknown and 8,170 known
test decisions, hash-identified in the published
archive-2026-12-27 release). No retraining and no torch: the arms
differ only in the rejection head applied to the same recorded
scores, which is exactly the ablation question.

Arms (thresholds from validation known scores only):
  A_raw   closed softmax, reject below max-probability threshold
  A_temp  temperature-scaled closed softmax (temperature fitted on
          validation known NLL), reject below scaled max-probability
  B_ood   open-set head: per-predicted-class Gaussian density on the
          recorded profile-deviation features (Mahalanobis distance,
          fitted on validation known only), reject above distance

Improvement criterion fixed in advance: an arm improves on the
directing setup only if high-confidence accepted unknowns fall
below the recorded 16.2% without known recognition falling below
the recorded 83.1%. The directing setup itself (wide G1 sibling
guard, meta-model score) is not re-run here; its recorded numbers
are the comparison line.

Usage: GGWB_SCORE_DIR=<dir with pontszam-anyag.npz/.json> \
       python3 exp/ablation_ood.py [output.json]
Seed: deterministic, no sampling (recorded for the protocol).
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize_scalar

SEED = 20261230
QUANTILES = [0.01, 0.02, 0.03, 0.05, 0.10, 0.20]


def map19(held, true20):
    return np.where(true20 < held, true20,
                    np.where(true20 > held, true20 - 1, -1))


def run(score_dir):
    z = np.load(os.path.join(score_dir, "pontszam-anyag.npz"),
                allow_pickle=False)
    with open(os.path.join(score_dir, "pontszam-anyag.json"),
              encoding="utf-8") as fh:
        labels = json.load(fh)["labels"]
    y = z["y"]
    rounds = [k[14:-4] for k in z.files
              if k.startswith("PIX+FIZ_probs_") and k.endswith("_val")]
    totals = {}
    per_round = {}
    for name in rounds:
        held = labels.index(name)
        pv = z[f"PIX+FIZ_probs_{name}_val"]
        pt = z[f"PIX+FIZ_probs_{name}_test"]
        pu = z[f"PIX+FIZ_probs_{name}_unk"]
        yv = map19(held, y[z[f"ev_{name}_val"]])
        yt = map19(held, y[z[f"ev_{name}_test"]])
        assert (y[z[f"ev_{name}_unk"]] == held).all()

        lv = np.log(np.clip(pv, 1e-12, 1))

        def nll(temp):
            a = lv / temp
            a = a - a.max(1, keepdims=True)
            p = np.exp(a)
            p /= p.sum(1, keepdims=True)
            return -np.log(np.clip(
                p[np.arange(len(yv)), yv], 1e-12, 1)).mean()

        temp = float(minimize_scalar(
            nll, bounds=(0.2, 5), method="bounded").x)

        def scaled(p):
            a = np.log(np.clip(p, 1e-12, 1)) / temp
            a = a - a.max(1, keepdims=True)
            q = np.exp(a)
            return q / q.sum(1, keepdims=True)

        dv = z[f"PIX+FIZ_dev_{name}_val"]
        dt = z[f"PIX+FIZ_dev_{name}_test"]
        du = z[f"PIX+FIZ_dev_{name}_unk"]
        mu, sd = dv.mean(0), dv.std(0) + 1e-9

        def maha(d, pred):
            x = (d - mu) / sd
            out = np.empty(len(d))
            for c in range(pv.shape[1]):
                m = pv.argmax(1) == c
                if m.sum() < 10:
                    cen = np.zeros(d.shape[1])
                    cov = np.eye(d.shape[1])
                else:
                    xv = (dv[m] - mu) / sd
                    cen = xv.mean(0)
                    cov = np.cov(xv.T) + 0.1 * np.eye(d.shape[1])
                inv = np.linalg.pinv(cov)
                sel = pred == c
                diff = x[sel] - cen
                out[sel] = np.einsum("ij,jk,ik->i", diff, inv, diff)
            return out

        arms = {
            "A_raw": (pv.max(1), pt.max(1), pu.max(1)),
            "A_temp": (scaled(pv).max(1), scaled(pt).max(1),
                       scaled(pu).max(1)),
            "B_ood": (-maha(dv, pv.argmax(1)),
                      -maha(dt, pt.argmax(1)),
                      -maha(du, pu.argmax(1))),
        }
        per_round[name] = {"temperature": temp,
                           "n_unknown": int(len(pu))}
        for arm, (sv, st, su) in arms.items():
            for q in QUANTILES:
                thr = np.quantile(sv, q)
                acc_t, acc_u = st >= thr, su >= thr
                d = totals.setdefault((arm, q), dict(
                    unk=0, rej=0, known=0, known_ok=0, hc=0,
                    closed_ok=0))
                d["unk"] += len(pu)
                d["rej"] += int((~acc_u).sum())
                d["known"] += len(pt)
                d["known_ok"] += int(
                    (acc_t & (pt.argmax(1) == yt)).sum())
                d["closed_ok"] += int((pt.argmax(1) == yt).sum())
                d["hc"] += int(
                    (acc_u & (pu.max(1) >= 0.90)).sum())
    rows = []
    for (arm, q), d in sorted(totals.items()):
        rows.append({
            "arm": arm, "validation_quantile": q,
            "n_unknown": d["unk"], "rejected": d["rej"],
            "rejection": d["rej"] / d["unk"],
            "n_known": d["known"],
            "known_recognition": d["known_ok"] / d["known"],
            "closed_accuracy": d["closed_ok"] / d["known"],
            "high_confidence_accepted_unknown": d["hc"],
            "high_confidence_error": d["hc"] / d["unk"],
        })
    return {"seed": SEED, "rounds": per_round, "rows": rows,
            "directing_recorded": {
                "rejection": 611 / 970,
                "known_recognition": 6792 / 8170,
                "high_confidence_error": 157 / 970}}


if __name__ == "__main__":
    score_dir = os.environ.get("GGWB_SCORE_DIR")
    if not score_dir:
        raise SystemExit("set GGWB_SCORE_DIR to the score material")
    result = run(score_dir)
    out = sys.argv[1] if len(sys.argv) > 1 else "-"
    text = json.dumps(result, indent=1)
    if out == "-":
        print(text)
    else:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")

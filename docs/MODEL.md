# Trained models and training pipeline

**Experimental research system — not finished, not final, not an official
LIGO product.** Current honest standing: 41/63 active classes passing
(main types 19/23: 8 proven, 11 experimental; subpopulations 22/40, all
experimental), known recognition 83.1%, unknown rejection 63.0%
(gate 95% — not met), high-confidence error 16.2% (gate at most 2% —
not met).

## Models in `models/`

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `model-A_kozos_O3.pt` | O3 common model | 996765 | `4242f4b46a42935f55164f3a159e0d2c2198a50318db6a822104bb1981b001c1` |
| `model-B_O3a.pt` | O3a model | 996625 | `136edc8d898bb73dd79e68c87410b9cccaa8a519d8cc3adff063ca5c903a328d` |
| `model-B_O3b.pt` | O3b model | 996625 | `19bd36290271ce4ca8ad6a0112c922ca859cbf722e376c1c40d15ea99d2acc4c` |
| `model-O4.pt` | O4 model (v8) | 996605 | `05a9aaf171a4d4ab569a1988b6f944936a76663266c9dd15e19feb3f9b9737d7` |
| `model-O4-v9.pt` | O4 model v9 | 997181 | `9f42c1dea3e2a3c39239900874ea24a5f7e29435833a20b78e56d5362c6d57f3` |
| `model-masodlagos.pt` | O4 secondary model | 997321 | `a37f443ff8bc5bc22d4976cf19b31c0ba04cd318dcc5820cb613a422bb0555f5` |

Weights are stored as base64 text (`models/*.pt.b64`) because the upload
path accepts UTF-8 text only. Restore and verify byte-for-byte:

```bash
python models/restore_models.py
```

The script checks every SHA-256 against `models/manifest.json` before
writing the `.pt` file. Loading a `.pt` checkpoint with PyTorch can
execute code contained in it; only load weights from a source you trust,
preferably with `weights_only=True` where the format allows it.

## Training pipeline in `training/`

Per stage (`o3-v5`, `o4-v8`, `o4-v9`, `o4-masodlagos`): dataset builder,
download/fetch scripts, the pre-registered protocol, leakage checks,
training/evaluation code, training log, and test results
(`test-result.json`, per-class and confusion-matrix CSVs where present).

The large spectrogram archive itself is not in this repository; it is
linked verifiably in [../DATA.md](../DATA.md) with a SHA-256 manifest.
Dataset manifests and caches that are large generated artefacts are not
duplicated here; the builders in `training/` regenerate them from the
public sources named in the protocols.

## What is still missing

- The local HU/EN web interface (unfinished; Frame reading unverified,
  Q view approximate).
- Live LIGO connection and stochastic-background search: not present.
- Unknown rejection is far from its gate (63.0% vs 95%).

# GGWB-Cartographer

**Experimental research system — not a finished or validated production system.**

GGWB-Cartographer classifies gravitational-wave detector glitches (instrumental noise artefacts) by detector and observing run, with subpopulation diagnostics. It is built from public labels and public data sources. Its long-term goal is a transparent, reproducible noise-cartography layer that can support later searches for correlated unknown signals. It does **not** currently perform a stochastic gravitational-wave background (SGWB) search and has **no live LIGO connection**.

Magyar leírás: [README.hu.md](README.hu.md) · Status and evidence: [docs/STATUS.md](docs/STATUS.md) · Reproducibility: [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md)

## Honest status (2026-12-25)

| Measure | Result | Gate | Status |
|---|---:|---:|---|
| Active classes passing | 41/63 | — | experimental |
| Main classes | 19/23 (8 proven, 11 experimental) | — | partial |
| Active subpopulations | 22/40 (all experimental, 0 proven) | — | partial |
| Known-class recognition (adaptive local set) | 83.1% | 90% | gate not met |
| Unknown-signal rejection (adaptive local set) | 63.0% | 95% | gate not met |
| High-confidence accepted unknowns | 16.2% | ≤2% | gate not met |

Eight additional rows are closed as "insufficient material" and are **not** counted as passes. Denominator changes from class-definition work are not model improvements. No class level is granted without a fresh, untouched test sample; adaptive-set numbers are development diagnostics, not final proof.

## What is in this repository

- `ggwb/core_functions.py` — signal-processing core: zero-phase Butterworth band-pass filtering, spectral whitening (Welch PSD), and H1/L1 cross-correlation.
- `tests/test_core_functions.py` — unit tests on synthetic signals (no detector data required).
- `docs/STATUS.md` — measured status, evidence levels, and explicit non-claims.
- `docs/REPRODUCIBILITY.md` — how to run the code and tests, data policy, and evaluation protocol.

Training spectrograms (31,868 PNGs, 22 classes) are too large for Git, so the compressed, class-organised archive is linked verifiably in [DATA.md](DATA.md) (magyarul: [DATA.hu.md](DATA.hu.md)): author's copy on Google Drive (anyone-with-link, read-only), canonical public source on Zenodo (DOI 10.5281/zenodo.1476551, CC BY 4.0), and a SHA-256 manifest of every spectrogram in [`data/spectrogram-manifest.csv`](data/spectrogram-manifest.csv).

## Quick start

```bash
python -m pip install -r requirements.txt
python -m pytest tests/ -q
```

## Method in brief

1. Detector- and run-specific classification of glitch main classes and subpopulations.
2. Only certain labels are used for training; expert-collection labels are checked, machine pseudo-labels are never treated as proven labels.
3. Every class carries an evidence level: proven (fresh untouched sample, all seeds pass the gate), experimental, insufficient material, or failing.
4. Unknown-signal rejection is measured separately from known-class recognition, including the high-confidence error rate.
5. Technosignature templates are reported with percentages and uncertainty; no extraterrestrial origin is claimed.

## Known limitations

- Unknown rejection (63.0%) is far below the 95% gate; the model was trained in a closed-set representation, so morphologically similar unknowns are often confidently absorbed into known classes.
- Rare subpopulations lack enough certain material for untouched proof.
- Auxiliary-channel data publicly available (O3/O4 subsets) do not overlap in time with the older local labelled material, so they could not yet be integrated.
- Frame/Q handling in the private web interface is approximate and not validated on real samples.

## Author

Kerepeczki Zsolt. Volunteer contributor to Gravity Spy (Zooniverse user `soltere11`, ~47,000 classifications, level 3). No official new glitch-class discovery or co-authorship is claimed.

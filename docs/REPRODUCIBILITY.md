# Reproducibility / Reprodukálhatóság

## Run the code and tests

```bash
python -m pip install -r requirements.txt
python -m pytest -q   # pyproject.toml selects the real test files
                      # (37 tests; the golden-inference test skips
                      # without torch, an optional extra, and runs
                      # locally where torch is installed)
```

Environment: Python 3.11 or 3.12 (CI matrix), dependencies pinned by
lower bounds in `requirements.txt` / `pyproject.toml` (numpy, scipy,
pytest; gwpy/matplotlib and torch/pillow are optional extras).
Tests use synthetic signals only; no detector data, account, or network access is required. Randomness in tests is seeded (`numpy.random.default_rng(42)`).

## Data policy

- Training data are not distributed in this repository; the archive
  is linked verifiably with a SHA-256 manifest (see DATA.md). Trained
  model weights are not yet released, so classifier results are
  reported with full protocol and numbers but are not yet end-to-end
  reproducible from this repository alone (see docs/ROADMAP.md).
- The open-set score inputs and stage manifests behind the reported
  63.0% unknown rejection / 16.2% high-confidence error are published
  in the
  [score and manifest archive release](https://github.com/kerepeczki-zsolt/GGWB-Cartographer/releases/tag/archive-2026-12-27)
  (`ggwb-release-archive-2026-12-27.zip`, 24,174,122 bytes, SHA-256
  `34fb7ce68588621bf13b642bf84bfb723433a293b958dafa4b56551d9b810f30`).
  Verify the ZIP digest, then each file against
  `audit_log/2026-12-27-score-and-manifest-archive.json`; see
  `audit_log/2026-12-27-release-archive-published.md`. This makes the
  reported numbers reproducible from their inputs; it is not a blind
  test, and no untouched blind-test set exists yet.
- Public inputs come from Gravity Spy / Zooniverse public collections and GWOSC public data, under their original terms.
- Only certain labels are used for training. Expert-collection labels are verified; machine pseudo-labels are never treated as proven labels.
- Deduplication and leakage checks (subject ID, URL, image hash) precede every measurement.

## Evaluation protocol

1. Protocol and decision rule are fixed before measurement.
2. Thresholds are chosen on calibration data only, never on the test set.
3. A class level requires a fresh, untouched sample and the gate passed with every seed; where material allows, the target is at least 500, preferably 1000 fresh test events per class.
4. Adaptive-set results are reported as development diagnostics, never as final proof.
5. Unknown rejection, known recognition, and high-confidence accepted unknowns are always reported together.
6. Failed variants are reported with numbers and are not adopted.

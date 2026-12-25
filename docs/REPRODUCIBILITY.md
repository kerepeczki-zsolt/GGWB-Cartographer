# Reproducibility / Reprodukálhatóság

## Run the code and tests

```bash
python -m pip install -r requirements.txt
python -m pytest tests/ -q
```

Tests use synthetic signals only; no detector data, account, or network access is required. Randomness in tests is seeded (`numpy.random.default_rng(42)`).

## Data policy

- Training data are not distributed in this repository.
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

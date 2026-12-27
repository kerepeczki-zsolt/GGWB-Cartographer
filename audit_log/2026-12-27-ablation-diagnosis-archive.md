# Audit entry — CI sanity, OOD ablation, confusion diagnosis, archive consistency (2026-12-27)

Experimental work on branch `exp/ablation-ood`. The published
`archive-2026-12-27` release and every recorded number are
untouched. Nothing here is adopted into the directing setup.

## 1. Torch-free CI sanity gate

`tests/test_ci_sanity.py` (in CI `testpaths`): label_map agreement
across the golden fixture, both stage manifests and the model
manifest; frozen spectrogram constants (windows, frange, qrange,
clim, sample frequency, block time); frozen golden-input scaling
(shape, uint8 range, mean/std, per-channel means); model digest
against the encoded weights. A silent label_map swap or scaling
change fails CI without torch. The torch golden-inference test
still skips in CI (torch is an optional extra); a separate torch
workflow job was not added because workflow files cannot be
written through the current connector (recorded 403 earlier), so
that part is honestly open, not silently dropped.

## 2. Controlled OOD ablation (recorded scores, same backbone)

`exp/ablation_ood.py`, result `exp/ablation-ood-result.json`.
Material: recorded PIX+FIZ LOCO probabilities behind the directing
numbers (20 rounds, 970 unknown, 8,170 known; hash-identified in
the published archive). Deterministic, seed 20261230 recorded,
thresholds from validation known scores only. Improvement
criterion fixed before the run: high-confidence accepted unknowns
below the recorded 16.2% without known recognition below the
recorded 83.1%.

| Arm | Val. quantile | Rejection | Known recog. | High-conf. err |
|---|---:|---:|---:|---:|
| Directing recorded (meta + G1 guard) | — | 63.0% | 83.1% | 16.2% |
| A_raw closed softmax threshold | 0.03 | 16.0% | 83.2% | 34.2% |
| A_temp temperature-scaled | 0.03 | 15.7% | 83.2% | 34.2% |
| B_ood Gaussian density head | 0.03 | 40.9% | 74.8% | 14.5% |
| A_temp | 0.05 | 21.4% | 81.6% | 34.2% |
| B_ood | 0.05 | 42.2% | 73.7% | 14.1% |

Closed accuracy of the shared backbone: 86.0% (7028/8170).
Measurement slice: not part of this material; its recorded
behaviour stays 0/75 unseen-class, reported separately.

Verdict against the fixed criterion: **no arm improves.** At
equal known recognition the closed arms reject far less and their
high-confidence error (34.2%) is worse than the directing 16.2%;
temperature scaling changes almost nothing (fitted T about
1.14–1.29 per round). The density head cuts high-confidence
error to about 14% but only by giving up about 8 points of known
recognition. The directing meta-model score plus sibling guard
remains the best recorded setup; the ablation shows the gain
comes from that meta layer, not from threshold choice. Gate
(95% / 90% / at most 2%) remains far from met by every arm.

## 3. Confusion diagnosis

Recorded o4-v9 errors: test Power_Line 12/13 (1 to
Scattered_Light), secondary Power_Line 37/43 (3 to No_Glitch,
3 to Scattered_Light), test Repeating_Blips 41/44 (3 to Blip).

Tested hypothesis (preprocessing/detector factor): secondary
Power_Line errors concentrate by detector — H1 13/18 correct,
L1 24/25 correct (Fisher exact p = 0.067, small counts, not
significant at 0.05). Era is partly confounded (secondary:
H1/O4a 15, H1/O4b 3, L1/O4a 10, L1/O4b 15), and the test split
Power_Line is L1-only (13/13), so detector, era and split cannot
be separated on this material. Conclusion: a detector/PSD
contribution is plausible but unproven; it needs H1 test material
before any notch/PSD-normalisation change is justified.
Repeating_Blips to Blip (3/44) has no detector concentration
available in the recorded tables and is consistent with a
time-frequency resolution limit (single vs repeated short
impulses in the 0.5 s window); class/threshold handling, not
filtering, is the indicated lever. Label consensus means are
similar across splits (Power_Line 0.84–0.89), so a pure labelling
explanation is not supported either.

## 4. Archive consistency and independent slice

`audit_log/2026-12-27-archive-consistency.json`: every checked
repository file (o4-v9 and o4-masodlagos test-result, manifests,
cache metadata, leakage checks) matches the hash-identified
archive inventory by byte length and SHA-256. The eye-check HTML
cards carry the seed but no version identifier; that gap is
recorded in the registry, not papered over. Independent
in-scope slice: **none exists** — no untouched time-window
material is available; the measurement slice is unseen-class,
not an independent in-scope check.

## Unchanged gates

Rejection 63.0%, high-confidence error 16.2% against 95% / at
most 2%: unchanged, gate not met, no level claimed. 41/63
internal bookkeeping, 0 proven subpopulations, no blind test.

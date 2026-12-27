# Audit entry — CI manifest-integrity test, uncertain/error eye-check sample (2026-12-27)

## CI manifest-integrity test

`tests/test_manifest_integrity.py` (3 tests, in CI `testpaths`)
verifies from the repository alone that:

- the committed o4-v8, o4-v9 and o4-masodlagos
  `dataset_manifest.json` / `cache_meta.json` files are byte-identical
  (byte length and SHA-256) to
  `audit_log/2026-12-27-score-and-manifest-archive.json`;
- kept split overlaps recomputed from the committed manifests,
  `cache_meta.json` image hashes and `leakage_checks.json` excluded
  indices are zero for every split pair (event-id and image-hash
  intersections separately) in all three stages;
- the o3-v5 manifests remain outside the repository (size limit) and
  stay hash-identified in the inventory; o3-v5 kept overlap remains
  `MISSING_SOURCE`.

Test count is now 36 (was 33 locally, with stale "30" in the
readmes, corrected in this round).

## Uncertain/error eye-check sample pack (not a blind test)

45 events, deliberately sampled from the system's boundary, not a
blind test and not a performance measurement:

- o4-v9 test split (382 kept events, already measured, shares 369
  event ids with o4-v8): all 9 errors plus the 11 lowest-confidence
  correct predictions;
- o4-v9 secondary Power_Line split (43 kept events): all 6 errors
  plus the 4 lowest-confidence correct predictions;
- o4-masodlagos measurement slice (75 events): 15 events, stratified
  by class (seed 20261228). These classes (1080Lines, 1400Ripples,
  Air_Compressor, Light_Modulation, Scratchy, Violin_Mode,
  Wandering_Line) never appeared in o4-v9 training data, so this is
  an unseen-class slice for the o4-v9 model, not an untouched
  blind-test set with in-scope labels.

Predictions from the restored `model-O4-v9.pt` (verified restore,
`weights_only=True` load with a narrow numpy safe-globals allowlist
for the mean/std arrays). Full-pool reference numbers from the same
run: o4-v9 test 373/382 correct (9 errors), secondary 37/43
(6 errors), measurement slice 0/75 (unseen classes).

Result in the targeted sample: **15/45 correct (33.3%)** — by
construction far below the full-split numbers, because errors and
low-confidence cases were selected on purpose. Recurring confusions
in the sample: Power_Line predicted as Scattered_Light (4) or
No_Glitch (3); Repeating_Blips predicted as Blip (3). The sample
pack with spectrogram images is kept outside the repository;
per-event ids, labels, predictions and confidences are reproducible
from the committed manifests, the recorded seed and the restored
model.

## Unchanged gates

Open-set rejection 63.0%, high-confidence error 16.2% against the
95% / at most 2% gate: unchanged, gate far from met, no level
claimed. 41/63 remains internal bookkeeping; 0 proven
subpopulations; no untouched blind-test material exists yet. The
release archive package remains unpublished; publishing it is the
project owner's decision.

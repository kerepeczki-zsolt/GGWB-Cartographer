# Audit entry — golden inference, random calibration sample, ablation plan (2026-12-27)

## Golden-inference regression test

`tests/test_golden_inference.py` with fixture
`tests/golden_inference.json`: 4 fixed o4-v9 kept-test spectrograms
(first kept test event of four distinct classes: Blip,
Blip_Low_Frequency, Extremely_Loud, Koi_Fish; uint8, zlib+base64,
about 107k characters), run through the verified-restored
`model-O4-v9.pt` (digest and byte length checked against
`models/manifest.json` before a `weights_only=True` load; fixed
seed 20261229, eval mode). Top-1, top-3 and all 23 logits per event
must match the recorded values (logit tolerance 1e-3).

Honest CI scope: PyTorch is an optional extra and is not installed
in CI, so the test **skips there with a stated reason** instead of
pretending to run. It passes locally where torch is available
(verified 2026-12-27). Local suite: 36 passed, 1 skipped without
torch; the golden test passes with torch.

## Random unfiltered calibration sample (not a blind test)

40 events drawn at random (seed 20261229, no filtering) from the
o4-v9 kept test + secondary pool (382 + 43 = 425 events, already
measured; not a blind test), predicted with the restored o4-v9
model. The sample pack with spectrogram images is kept outside the
repository; it is reproducible from the committed manifests, the
recorded seed and the restored model.

- Accuracy in sample: **39/40 (97.5%)**
- Confidence: mean 0.967, median 0.990
- Confidence distribution vs accuracy:

| Confidence band | n | Accuracy |
|---|---:|---:|
| 0.00–0.50 | 0 | — |
| 0.50–0.80 | 2 | 0.50 |
| 0.80–0.90 | 0 | — |
| 0.90–0.99 | 18 | 1.00 |
| 0.99–1.00 | 20 | 1.00 |

Reading: on already-measured in-scope material the model is both
accurate and confident; the single error sits in the lowest
occupied confidence band. This says nothing about unknown-class
behaviour, where rejection remains 63.0% with 16.2%
high-confidence error against the 95% / at most 2% gate.

## Class-list consistency check

Checked 2026-12-27, exact results:

- o4-v9 and o4-masodlagos `classes23` lists are identical
  (23 classes, same order).
- The `model-O4-v9.pt` checkpoint class list equals `classes23`
  exactly.
- `training/o4-v9/test-result.json` per-class table covers the
  9 classes present in the kept test split (Blip,
  Blip_Low_Frequency, Extremely_Loud, Koi_Fish,
  Low_Frequency_Burst, No_Glitch, Power_Line, Repeating_Blips,
  Scattered_Light).
- The o4-masodlagos measurement slice (75 events) carries 7 labels
  (1080Lines, 1400Ripples, Air_Compressor, Light_Modulation,
  Scratchy, Violin_Mode, Wandering_Line). None of the 7 appears in
  the o4-v9 test per-class table, and none appeared in o4-v9
  training data: for the o4-v9 model these are unseen classes, so
  the measurement result (0/75) is an open-set result, not an
  in-scope classification failure. See
  `docs/DISSERTATION_BLOCKS.md` for the reporting block.

## Controlled ablation plan (protocol only, not run)

Planned, not executed; execution waits for the project owner's
decision. Question: does an open-set (OOD) head on the same
backbone beat the current closed softmax plus rejection threshold
on unknown rejection at equal known recognition?

- Arms, same backbone, same training data, same seeds:
  A) closed 23-class softmax + rejection threshold (current
  directing setup, baseline 63.0% / 83.1% / 16.2%);
  B) same backbone + OOD head (energy score or per-class density
  on the embedding), threshold chosen on calibration data only.
- Material: the recorded LOCO adaptive pool behind the current
  numbers, hash-identified in the published archive; no new
  material, no threshold tuning on the evaluation split.
- Metrics reported together, per the standing protocol: unknown
  rejection, known recognition, high-confidence accepted unknowns,
  with per-class and detector breakdowns and Wilson intervals
  where counts allow.
- Adoption gate fixed in advance: B replaces A only if rejection
  improves at equal or better known recognition and
  high-confidence error does not worsen, on every seed. Failed
  arms are reported with numbers and not adopted.
- Every run records command, seed, environment, input digests and
  split manifests under `audit_log/`, per the stage-manifest rule.

## Unchanged gates

Open-set rejection 63.0%, high-confidence error 16.2% against the
95% / at most 2% gate: unchanged, gate far from met, no level
claimed. 41/63 remains internal bookkeeping; 0 proven
subpopulations; no untouched blind-test material exists yet.

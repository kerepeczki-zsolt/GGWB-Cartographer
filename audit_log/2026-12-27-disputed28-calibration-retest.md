# Disputed 28, calibration gate, retest status (2026-12-27)

Experimental branch `exp/ablation-ood`. The published
`archive-2026-12-27` release and all recorded numbers are untouched.
Machine-readable summary: `exp/disputed28-summary.json`.

## Blind expert labelling result

- 88 H1 candidates, volunteer majority 0.50-0.69 (below the
  consensus bar of at least 5 classifications and at least 0.70
  majority). This is a blind expert band, **not** consensus
  ground truth, and must never be merged with official consensus.
- Expert labels: Power_Line 88/88, Scattered_Light 0, No_Glitch 0,
  other 0, uncertain 0. Era: O4a 84, O4b 4, all H1.
- Expert caveat recorded with every label: all candidates look
  line-like, but a 70 Hz line may also be present among them and
  Power_Line (60 Hz) versus 70 Hz line separation from the image
  alone is difficult.
- Model (o4-v9) agreement with the expert label: 60/88 (68.2%).
  Disputed: 28, all O4a; O4b agrees 4/4.

## Disputed 28 breakdown

| Model top-1 | n | top-1 prob >=0.99 | 0.90-0.99 | 0.50-0.90 | <0.50 | Power_Line prob median | Power_Line in top-3 |
|---|---|---|---|---|---|---|---|
| Scattered_Light | 20 | 9 | 7 | 4 | 0 | 0.0011 | 10/20 |
| No_Glitch | 8 | 0 | 1 | 6 | 1 | 0.0714 | 8/8 |

- High-confidence disputes (model top-1 probability at least
  0.90): 17/28. All 28 disputed rows have Power_Line
  probability below 0.50.
- The Scattered_Light disputes are mostly confident model calls
  with near-zero Power_Line probability; the No_Glitch disputes
  are mostly mid-confidence with Power_Line usually second.
  These are two different dispute shapes and must not be pooled
  into one error number.

## Why this does not by itself prove model error

1. **Degenerate labels.** 88/88 in one category cannot measure
   discrimination. It shows the candidate set and/or the visual
   decision threshold is shifted one way; it does not show the
   labeller would separate true Scattered_Light or No_Glitch
   cases placed in the same sheet. Sensitivity can be read,
   specificity cannot.
2. **70 Hz / mixed-noise ambiguity.** A single visual
   Power_Line label does not exclude a 70 Hz line, broadband or
   mixed noise, and the expert caveat says exactly this
   separation is hard from the image. The 20 Scattered_Light and
   8 No_Glitch model calls are a disputed zone to inspect, not
   automatically wrong model calls.
3. **Downscaled-image preprocessing.** The model was run on the
   labelling-sheet JPEGs (420x315, training crop scaled by
   0.525, resized 56x48), not the original 800x600 views. Part
   of the 28 disagreements may come from this preprocessing
   difference. The disagreement pattern matches the known
   confusion pairs, but the size of the effect is not measured.
4. **Label band.** Volunteer majority 0.50-0.69 means the
   original crowd itself was split on these candidates; neither
   the crowd, the expert, nor the model is ground truth here.

Honest verdict: the disputed 28 are documented as a disputed
zone. "Power_Line confusion on H1" remains a hypothesis with
supporting pattern evidence, not a measured error rate.

## Calibration gate on a disjoint split (prepared, not run)

Frozen before any run; thresholds must not be adjusted to the
60/88 result afterwards.

- Split: identifier- and image-hash-disjoint from every stage
  manifest (o3-v5, o4-v8, o4-v9, o4-masodlagos
  train/validation/test/secondary), `kept == 0` checked with
  `training/audit_leakage.py` before measurement; missing source
  is `MISSING_SOURCE`, never 0. Same event in another crop,
  duration or view is still overlap.
- No tuning on the split: threshold, seed or model selection on
  the split reclassifies it as validation and must be logged.
- Acceptance, all together on the same frozen split, reported
  per detector (H1/L1 separately; pooled improvement hiding an
  H1 regression is a fail):
  - high-confidence error strictly below 16.2%, and
  - known-class recognition at least 83.1%, and
  - unknown rejection at least 63.0%.
- Sample size: at least 36 events per class per detector for a
  decisive comparison; 20-35 indicative only, below 20 small
  sample. Denominator and selection rule fixed in advance;
  Wilson 95% intervals beside every rate.
- Measurement 0/75 stays a separate open-set block, never merged
  into closed-set metrics.
- Era and detector reported separately (O4a/O4b/O4c, H1/L1).

**Not run.** No disjoint calibration material meeting the label
bar is available: unused H1 consensus material is 0, the 88
candidates are below the consensus bar with degenerate expert
labels, and fitting on already-measured material would break
validation discipline. No number was invented. The gate runs
only when disjoint material exists.

## Retest status (13 items)

- Retest sheet prepared: 13 candidates (O4a 11, O4b 2), new
  random order, model prediction and consensus ratio hidden,
  separate storage key. Selection key kept outside the sheet.
- Completion is pending a break of a few days; not yet filled.
- Reporting fixed in advance: agreement count out of 13,
  category distribution (variance check: 13/13 identical is
  consistent but the 88/88 homogeneity must still be flagged),
  uncertain/other rate, and per-item changes. 11-13 identical =
  strong consistency, below 8 = decision-rule revision.

## Open gates

1. Retest result (13 items) after the break.
2. Per-detector calibration on a disjoint split with the frozen
   thresholds above, once material exists.
3. GPS absence stays an open limitation until an O4 GPS
   catalogue exists; GitHub Pages stays a separate decision
   after licence clarification.

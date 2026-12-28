# Isolated experiment: 70 Hz line class, No_Glitch and H1 O3 supplement

Date: 2026-12-27. Branch: `exp/ablation-ood`. Published archive
(`archive-2026-12-27`) and the main o4-v9 model are untouched; the
experiment fine-tunes a copy in a separate version
(`model-exp-70hz-v1`, weights SHA-256 in
`exp/experiment-70hz-result.json`, not committed as binary).
Script: `exp/experiment_70hz.py`, seed 20261234, 25 epochs,
class-weighted cross-entropy, horizontal-flip augmentation.
Calibration thresholds were not retuned on any result below.

## Material and disjointness

Reference 160: Power_Line L1 40, 70Hz_Line 40, Scattered_Light H1
30, No_Glitch H1 O4 30, Power_Line H1 O3 supplement 20.
Blind test 105: 25 / 25 / 20 / 20 / 15 in the same order.
ID overlap reference/blind/measurement: 0 / 0 / 0, computed in the
run. Era, detector and q_value distributions per class and split
are tabulated in the result JSON (`era_detector_q_table`); the O3
supplement is detector-gap filling only, not O4 evidence.
Frequency-window and whitening identity is not proven from
metadata.

## Results (baseline o4-v9 -> experiment)

Blind 105, per class correct:
- Power_Line L1: 21/25 -> 25/25
- 70Hz_Line: 0/25 (class absent in baseline; 22 forced
  Power_Line, 3 No_Glitch) -> 23/25
- Scattered_Light H1: 18/20 -> 18/20
- No_Glitch H1: 20/20 -> 19/20
- Power_Line H1 O3: 15/15 -> 14/15
- Known-class accuracy: 74/80 (92.5%, 70 Hz excluded as unseen)
  -> 99/105 (94.3%)

Measurement slice (75 unseen-class events): top-1 in true label
0/75 -> 0/75. Mean max probability 0.828 -> 0.843; fraction with
max probability >= 0.90: 53.3% -> 49.3%. Unknown-class rejection
is not solved by this experiment.

Disputed 88 (blind expert band, all labelled Power_Line):
agreement 60/88 -> 59/88. Baseline reproduces the recorded
60/88 exactly (Scattered_Light 20, No_Glitch 8), which validates
the preprocessing path. Experiment predictions: Power_Line 59,
Scattered_Light 21, 70Hz_Line 5, No_Glitch 3; high-confidence
(>=0.90) disagreement 17 -> 23.

Recorded open-set baseline is unchanged and was not recomputed:
unknown rejection 63.0% (gate 95%), known recognition 83.1%
(gate 90%), high-confidence error 16.2% (gate at most 2%).
Gate not met. Main type 19/23 (8 proven, 11 experimental),
subpopulations 22/40 (0 proven), unchanged.

## Detector and era bias, explicit

- Power_Line reference/blind material is all L1;
  Scattered_Light control is all H1. Detector identity and class
  are confounded in this selection.
- Power_Line H1 supplement is O3 era; O4 H1 Power_Line disjoint
  consensus material remains 0.
- No_Glitch control is H1 O4a/ER15, no O4b in the selection.

## Not closable from the image

- O4 H1 Power_Line = 0 disjoint consensus material.
- GPS time N/A, reason code `missing_in_source`; no public O4
  GPS field to bind.
- 60 Hz vs 70 Hz and mixed/overlapping line noise without
  auxiliary channels (mains/magnetic for lines, seismic/mirror
  motion for scattered light, detector state for No_Glitch).
- Frequency-window and whitening identity unproven.

## Verdict

Line separation was learned on the checked reference/blind
material, but the disputed H1 O4 zone did not improve and
unseen-class behaviour remains forced labelling. The experiment
is not adopted. Next scientific step remains the 13-item retest
after a pause and disjoint-split calibration when qualifying
material exists.

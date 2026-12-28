# Experiment rejection and calibration status

Date: 2026-12-28. Branch: `exp/ablation-ood`.

## Experiment b6937cb: rejected, not merged

The isolated 70 Hz experiment (`model-exp-70hz-v1`) stays rejected
and separately logged. It does not enter the main o4-v9 model, and
the published archive and recorded numbers are unchanged:
unknown rejection 63.0%, known recognition 83.1%, high-confidence
error 16.2%, measurement 0/75, disputed H1 agreement 59/88
(baseline 60/88), blind 105 experiment 99/105.

Why measurement and disputed H1 did not improve despite the learned
line separation: the new class only splits a known line morphology
inside the closed label set, while measurement events belong to
classes the model never saw, so they still receive a forced
known-class label (0/75, high-confidence forced labels 49.3%).
The disputed H1 O4 zone is a detector/era mismatch: reference
Power_Line was all L1, Scattered_Light all H1, the H1 supplement
was O3, and O4 H1 Power_Line material is 0, so the fine-tune could
learn detector/era cues instead of the O4 H1 morphology; agreement
fell from 60/88 to 59/88 and high-confidence disagreement rose
from 17 to 23. Suspected cause: detector/era bias, not line
separation quality.

## Disjoint calibration: N/A, not run

No separate disjoint calibration material meeting the frozen
protocol exists (untouched consensus material 0, O4 H1 Power_Line
0, per-class/per-detector minimum 36 not met). Calibration is
therefore marked N/A / not run. Frozen thresholds stay unchanged
and were not retuned on the disputed 28 or the 60/88 result:
high-confidence error strictly below 16.2%, known recognition at
least 83.1%, unknown rejection at least 63.0%, kept == 0,
measurement reported separately.

## Remaining gates

The 13-item blind retest is the project owner's step after a pause
of a few days and is not run here. The "ready" label at
image/morphology pre-filter and provenance level is not requested
before the retest, calibration material and Pages/licence decision
gates close. GPS and auxiliary channels remain open limitations.

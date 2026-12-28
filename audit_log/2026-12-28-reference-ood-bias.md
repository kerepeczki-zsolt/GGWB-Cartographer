# Reference filtering, OOD and bias diagnosis — 2026-12-28

Diagnostic round on the experimental branch. The main model and the frozen
archive are untouched; the rejected 70 Hz experiment stays rejected.

## Numbers first

- Recorded directing numbers unchanged: unknown rejection 63.0%, known
  recognition 83.1%, high-confidence error 16.2%. Gate (95% / 90% / at most
  2%) not met.
- Measurement slice: 0/75 top-1 in the true label, mean max probability
  0.828, 53.3% at probability at least 0.90.
- Disputed zone: 28 of 88, 17 high-confidence, kept out of sure reference.
- Proven subpopulations: 0/40.

## Reference filtering

Sure reference counts (Power_Line 40, 70Hz_Line 40, Scattered_Light 30,
No_Glitch 30, Power_Line H1 O3 20) stay separate from the disputed band
(28, blind expert band 0.50-0.69, not consensus ground truth) and from
experimental subpopulation labels, which are not promoted to sure
reference. Reference/blind/measurement ID overlap is 0/0/0. The blind
test stays locked; no free labelling of locked items.

## Unknown rejection

No recorded OOD arm meets the pre-registered bar (high-confidence error
below 16.2% at known recognition at least 83.1%): arms at that
recognition level keep a 34.2% high-confidence error, and the density
OOD head lowers it only by dropping known recognition to about 74.8%.
No threshold was retuned on the disputed or measurement slices, and no
arm is adopted. The measurement 0/75 is closed-set forced labelling of
classes unseen in training; high softmax confidence there is not
evidence of membership.

## Detector/era bias

Power_Line reference and blind items are all L1, Scattered_Light and
No_Glitch controls are all H1, and the H1 Power_Line supplement is O3
era. O4 H1 Power_Line disjoint consensus material is 0, so detector/era
effect cannot be separated from morphology with this material.

## Limits unchanged

GPS time N/A with reason code `missing_in_source`, `verified=false`,
`diagnostic_status: unverified_no_aux`, Pages disabled pending licence
clarification. The 13-item retest remains an owner-side checkpoint after
a break and was not run here.

Reproduce: `python3 exp/reference_ood_bias.py` writes
`exp/reference-ood-bias-result.json`.

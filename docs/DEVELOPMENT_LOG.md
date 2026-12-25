[Magyar](DEVELOPMENT_LOG.hu.md) | **English**

# GGWB-Cartographer — development summary

**Status:** 2026-12-20. Experimental research system, **not finished, not final**.
and after going through the verification checklist.

## Update 2026-12-19 — fresh untouched measurement, round 2 (standing; unchanged on 2026-12-20)

**Standing: main types 19/23 good (8 proven, 11 experimental), 3 ❓, 1 ❌; subpopulations 22/48 good (all experimental, none proven), 8 ❓, 18 ❌. Together 41 ✅, 11 ❓, 19 ❌ of 71 rows (41 + 11 + 19 = 71).** One promotion was made; the earlier updates below are historical, this remains the standing on 2026-12-20.


Targeted local repair after the fresh measurement (2026-12-20, local material only, no untouched test, standing unchanged 41/71, no new level): Power_Line new deltas −2.2/−2.8/−2.8 chosen on calibration only; adaptive None_of_the_Above FP ensemble 4.5%, fresh set as report only ensemble 5.0% exactly at gate, one seed still fails at 5.7%, positives 0. violin_downconverted failure is detector transfer (L1 92.2%, H1 0/3), neg_crown FP 7.9% fresh above gate, no recipe candidate. virgo_420 physical rescue decision adaptive recall 86.4% old / 85.4% new, FP unchanged, 90% gate not met. Unknown-rejection calibration in a simplified meta-model: sibling guard has favourable trade-off (+6.7 pp rejection, −1.2 pp known), high-confidence accepted unknown only near 2% at large known-recall cost; T3 59.4%/83.8% remains the reference. Details: `trainingset/celzott-javitas-2026-12-20/jelentes-osszesito.md`.


- **Low_Frequency_Lines ✅ experimental (promotion), not proven:** fresh untouched positives 500, controls 1800; recall 91.0–94.2% per seed, ensemble 464/500 = 92.8%; ensemble false positives 22/1800 = 1.2%, worst label Scattered_Light 9/300 = 3.0%. The gate is met with every seed and the ensemble; the proven-level 95% recall is not met (best seed 94.2%). Limits: the O3b_H1 subpopulation is weak (ensemble 70.8%, n=48), labels are volunteer consensus, no O4 claim.
- **Power_Line ❓ remains, no level:** untouched positives 0, only the false-positive side is measurable on 2300 controls; ensemble FP 18/2300 = 0.8%, line-like FP 1/900 = 0.1%, but ensemble None_of_the_Above FP 16/300 = 5.3% (gate 5%, one event above) and one seed at 6.0% — the per-label FP gate is not met with every seed. Nothing can be said about recall from this round.
- **violin_downconverted ❌ remains:** fresh untouched 54 positives, 230 controls; recall 79.6–90.7% per seed, ensemble 47/54 = 87.0%, ensemble FP 4/230 = 1.7% — the recall gate is not met with every seed. The collections' untouched remainder is practically exhausted.
- **virgo_420hz ❓ diagnostic remains:** fresh untouched 41 positives, 165 controls; recall 34/41 = 82.9% with both seeds and the ensemble, FP 0/165 — gate not met, no level can be granted with n<50, and the neg_line_other control is missing. The virgo_480 verdict is unchanged.
- **Unknown rejection: no fresh scoring took place, a decision is needed.** The T3 reproduction gate is exact: rejection 576/970 = 59.4%, known recall 6845/8170 = 83.8%. Fresh untouched Gold material is only 125 cases in 5 classes, with 0 in 12 of the planned 17 classes — a balanced fresh round cannot be run with this material. Relaxing the exclusion would require explicit new authorisation and honest labelling; such material could not be called untouched.
- Protocol fixed before download, frozen models and thresholds, no tuning, leakage 0 by ID, URL and image hash. The measured fresh sets are adaptive material from now on. No external writing, upload, sharing, human labels or Gemini; nothing was uploaded to GitHub.

## Update 2026-12-19 — physical auxiliary branch in the real recipe (local material only, no untouched test)

In the real merged12 recipe, paired: zeroed auxiliary branch adaptive focus balanced accuracy 71.70%, with physical branch 72.00% (+0.30 pp), validation +0.11 pp. The pre-registered +1 pp rule was not met; not adopted as standing candidate. LFL 91.8%→92.0%, Scattered_Light 95.0%→96.0%, Power_Line 100%, Whistle 0% both. Standing unchanged 40/71, no new level.

## Update 2026-12-19 — second physical-feature test (local material only, no untouched test)

Physical features built into CNN training improved both experiments: A main types (test 327) 83.2% to **86.6%** (+3.4 pp), B line boundary with Violin_Mode (test 648) 83.7% to **88.7%** (+5.0 pp), same direction on calibration. A physical gatekeeper for uncertain cases of the finished CNN did not improve (96.9% unchanged, threshold chosen on calibration only) and was not adopted. Standing unchanged: main types 18/23 good, subpopulations 22/48 good, 40/71 overall; no new level, all numbers adaptive.

## Update 2026-12-19 — first physical-feature measurement (local material only, no untouched test)

Physical features beside image recognition (line path, frequency drift, thickness, brightness, duration, harmonics). Standing unchanged: main types 18/23 good, subpopulations 22/48 good, 40/71 overall; no new level, all numbers adaptive.

- A main types (test 327): image alone 75.9%, physical alone 78.7%, combined **81.6%** balanced accuracy (+5.7 pp) — improvement under the pre-registered rule.
- B line boundary with Violin_Mode (test 648): image 75.0%, physical 77.1%, combined **79.4%** (+4.4 pp) — improvement. Beside the finished CNN (96.9%), a post-hoc stacking layer degraded to 96.1% and was not adopted; next test is features inside CNN training or a physical gatekeeper for uncertain cases.
- C Wandering_Line (test 23, control 600): physical recall 69.6%, FP 1.8%; CNN 78.3%, FP 0.2%; averaging gives FP 0/600 but recall 69.6% — gate not met.
- D subpopulations (test 215): image 84.5%, physical 85.2%, combined 88.5% on test but no calibration improvement, so not a proven improvement under the pre-registered rule.

## Update 2026-12-19 — sixth local repair round (local material only, no untouched test)

Standing unchanged: main types 18/23 good (8 proven, 10 experimental), 4 ❓, 1 ❌; subpopulations 22/48 good, all experimental, 8 ❓, 18 ❌; together 40 ✅, 12 ❓, 19 ❌ of 71 rows. No new level was awarded; all numbers are on adaptive (previously measured) material, promotion requires an untouched test.

- Low_Frequency_Lines ❓: EMA strength / learning-rate 2×2 paired grid, selection on calibration only, selected P2 (EMA 0.995, lr 1e-3). Adaptive ensemble recall 92.0% (460/500, was 91.2%), Scattered_Light FP 4.5% (was 3.5%), overall FP 0.9%; one seed fails recall (89.2%) and one fails Scattered FP (6.5%) — the gate fails for every seed, no level awarded, leakage 0.
- Unknown rejection, experimental-weak, improved: a stronger classifier on sibling features, selected by internal calibration, gives rejection 42.5% (412/970, was 39.7%), sibling rejection 39.0% (was 35.1%), known recall 73.5%; 45.6% with a global threshold. The 1400_Ripple–No_Glitch pair boundary fails its purpose (1400_Ripple still 0/50) and was not adopted. Gate (95% / 90%) not met.
- virgo_420hz ❓: a representative FP proxy from local profiles also confirms the threshold path is exhausted; the selected values remained the old ones. Ensemble 84.7% (50/59), control FP 2.1%, proxy FP 3.9%. virgo_480hz ✅ old method reproduced at 93.3%, verdict unchanged.
- Chirp ❓ / Blip_Low_Frequency ❓ / Wandering_Line ❌: no level change. Chirp local paired material is exhausted, no new measurement ran; Blip_Low_Frequency has 0 human-labelled local events; Wandering_Line new D recipe reaches 90.3% in cross-validation but did not meet the pre-registered switch rule, so A stands (adaptive 78.3%, FP 1/600).

## Update 2026-12-19 — fifth local repair round (local material only, no untouched test)

Standing unchanged: main types 18/23 good (8 proven, 10 experimental), 4 ❓, 1 ❌; subpopulations 22/48 good, all experimental, 8 ❓, 18 ❌; together 40 ✅, 12 ❓, 19 ❌ of 71 rows. No new level was awarded; all numbers are on adaptive (previously measured) material, promotion requires an untouched test. loud_50hz awaits a definition decision and was skipped this round.

- Low_Frequency_Lines ❓: EMA weight averaging (selected on calibration, 6 pre-registered seeds) reduced seed spread (calibration range 8.5 → 3.4 percentage points), ensemble recall 91.2%, Scattered_Light FP 3.5%, but one seed fails recall (88.8%) and one fails Scattered_Light FP (6.0%) — the gate fails for every seed, no level awarded.
- Unknown rejection, experimental-weak: sibling-aware features improved sibling rejection from 31.4% to 35.1%, overall 39.7%, known recall 73.7%; upweighting and risk-proportional threshold allocation made it worse and were not adopted. Gate (95% / 90%) not met.
- virgo_420hz ❓: calibrating the rule's uncertainty thresholds did not help; the selected values remained the old ones. Ensemble 84.7% (50/59), FP 2.1%, recall gate not met. virgo_480hz ✅ old method reproduced at 93.3%, verdict unchanged.
- violin_downconverted ❌: 3 of 4 pre-registered seeds and the ensemble meet the gate numbers (ensemble recall 95.1%, FP 3.9%), but one seed has FP 5.03% (9/179), a single case above the gate — the gate fails for every seed.

## Update 2026-12-19 — fourth local repair round (local material only, no untouched test)

Standing unchanged: main types 18/23 good (8 proven, 10 experimental), 4 ❓, 1 ❌; subpopulations 22/48 good, all experimental, 8 ❓, 18 ❌; together 40 ✅, 12 ❓, 19 ❌ of 71 rows. No new level was awarded; all numbers are on adaptive (previously measured) material, promotion requires an untouched test.

- Low_Frequency_Lines ❓: rearranged training mix (R1, selected on calibration only) brought ensemble Scattered_Light false positives from 5.5% to 2.5%, overall FP 0.8%, but recall fell from 92.8% to 90.8% with one seed at 86.4% — the gate fails for every seed, R1 was not adopted as the standing model.
- Unknown rejection, experimental-weak: internal calibration correction gives 40.3% rejection with per-class thresholds / 42.1% global, known recall 73.9%; with a symmetric sibling definition, sibling rejection 31.4%, non-sibling 58.2%. Gate (95% / 90%) not met.
- virgo_420hz ❓: improved threshold selection gives ensemble 84.7% (50/59), FP 2.1%; the 90% gate is not met. virgo_480hz ✅ old method reproduced at 93.3%, the new threshold is not transferred.
- violin_downconverted ❌: including local controls brought ensemble FP from 9.4% to 4.5% (held-out 179 controls), recall 98.4%, but one seed has FP 6.1% — the gate fails for every seed.
- loud_50hz ❓: definition-based splitting cannot be measured without a decision; no per-event Hz metadata exists locally. A definition decision on the 46–50 Hz neighbour is needed.

## Update 2026-12-19 — third local repair round (local material only, no untouched test)

- **Standing unchanged: main types 18/23 good (8 proven, 10 experimental), subpopulations 22/48 good experimental, 40/71 ticks overall.** No new level; all numbers are on adaptive material.
- **Power_Line ❓:** wider delta grid (−2.5…0.0), selection from OOF calibration only: deltas −1.9/−2.5/−2.5. Adaptive ensemble false positives 0.6% → 0.3%, line-like 0/900, recall unchanged 55/56; the gate now fails only on the None_of_the_Above Wilson upper bound (5/100, 11.2% > 10%).
- **Low_Frequency_Lines ❓:** two-parameter boundary did not help (ensemble Scattered_Light false positives 5.5% → 6.0%), not adopted, standing boundary delta 0; next step is retraining with a rearranged batch.
- **Unknown rejection, experimental-weak:** 95% of the 43.3% → 35.6% drop was leakage (71.5/75 events), not training. With calibration correction rejection is 33.1% at exactly 95.0% acceptance; sibling 23.8%, non-sibling 44.4% (clean reference). Gate (95% / 90%) not met.
- **virgo_420hz_sdb1_line ❓:** probability-based admission made it worse (ensemble 42.4%, false positives 0.6%), not adopted; old narrow gatekeeper 79.7% remains the starting point. virgo_480hz ✅ old method reproduced (93.3%, false positives 1/514), verdict unchanged.

## Update 2026-12-19 — second local repair round (local material only, no untouched test)

- **Standing unchanged: main types 18/23 good (8 proven, 10 experimental), 4 ❓, 1 ❌; subpopulations 22/48 good (all experimental), 8 ❓, 18 ❌. Together 71 rows: 40 ✅, 12 ❓, 19 ❌.** No new level was granted in this round because there was no untouched test; every number below is on adaptive / previously measured material.
- **Power_Line ❓, no level:** new delta −1.0 for every seed, chosen from calibration only. Adaptive ensemble false positives fell from 2.6% to 0.6%, line-like from 3.0% to 0.4%, recognition unchanged at 55/56. The gate still fails on the None_of_the_Above label: ensemble 5.0%, high-confidence false positives 3.0% (gate 2%), Wilson upper bound 11.2% (gate 10%).
- **Low_Frequency_Lines ❓, no level:** delta-only repair proved impossible on calibration (the recognition floor and the per-label false-positive limit cannot be met at the same time), delta unchanged at 0. Numbers unchanged: ensemble recognition 92.8% (464/500), overall false positives 1.4%, Scattered_Light label 5.5% ensemble (7.5% for one seed) — per-label gate fails.
- **Unknown rejection, experimental-weak:** no improvement at the primary operating point. In the cleaner, leakage-free setup the reference branch gave 35.6% rejection (345/970), so the earlier 43.3% must be treated with caution and is not a reliable starting point. Best new branch (D): rejection 33.3% (323/970), known recognition 74.6%, AUROC 0.851. Gate (rejection at least 95%, known recognition at least 90%) not met.
- **violin_downconverted ❌:** ensemble recognition 98.4% (60/61), but false positives 9.4% (39/414) — false-positive gate fails.
- **virgo_420hz_sdb1_line ❓, gate not met in this round:** with the old narrow gatekeeper, ensemble recognition 74.6% (44/59), false positives 0.2% (1/512) — recognition gate fails. The virgo_480hz ✅ experimental judgement refers to the old method and is unchanged; the new merged method made it worse (88.3%) and was not adopted.
- **loud_50hz ❓, gate not met in this round:** on a clean, image-hash-checked test, ensemble recognition 87.5% (14/16, seeds 93.8% / 75.0%), false positives 2.2% (4/184) — recognition gate not met with every seed.
- No download, installation, upload, external writing, sharing, human labels or Gemini. A level still requires a fresh untouched test, which is an authorisation-gated step.

## Update 2026-12-19 — fresh untouched promotion measurement

- **Strict summary: main types 18/23 good (8 proven, 10 experimental), 4 ❓, 1 ❌; subpopulations 22/48 good (all experimental), 8 ❓, 18 ❌. Together 71 rows: 40 ✅, 12 ❓, 19 ❌.** One promotion: pizzicato ✅ experimental.
- **Pizzicato ✅ experimental:** fresh untouched test 182, recognition 96.7% / 95.6%, ensemble 96.2%, false positives 0/293 with every seed. Proven level not granted: expert collection labels.
- **Low_Frequency_Lines ❓, no level:** fresh 500, recognition 90.0% / 95.0%, ensemble 92.8%, overall ensemble false positives 1.4%, but Scattered_Light label 5.5% ensemble (7.5% one seed): per-label FP gate fails.
- **Power_Line ❓, no level:** truly untouched verified material only 56 events (H1 4, L1 52), ensemble recognition 55/56, overall false positives 2.6%, but per label 1080Lines 7.5%, No_Glitch 6.0%, None_of_the_Above 15.0%: gate fails, H1 sample is not evidence.
- **Fairy and emma_gnarly ❓:** collections exhausted, fresh positives 0, no promotion possible. On fresh control (293) fairy ensemble false positives 4.4%; emma ensemble 4.4% but one seed 9.9%.
- Protocol fixed before download, frozen models, no tuning, leakage 0 by ID and image hash.

## Update 2026-12-19 — repair round with local material only

- **Strict summary: main types 18/23 good (8 proven, 10 experimental), 4 ❓, 1 ❌; subpopulations 21/48 good (all experimental), 9 ❓, 18 ❌. Together 71 rows: 39 ✅, 13 ❓, 19 ❌.** Pizzicato and fairy moved from ❌ to ❓ (gate numbers / close on previously measured tests); no ✅ promotion without an untouched test.
- **Low_Frequency_Lines ❓:** 1200 line-like dose chosen on calibration only; on adaptive material recognition 91.6% / 95.8%, ensemble 93.8% (500), ensemble false positives 1.5% (1000). Experimental gate numbers are met; no level can be granted without an untouched test.
- **Power_Line ❓:** delta chosen on calibration only; recognition H1 250/250, L1 250/250; false positives improved 5.9% to 3.2%, line-like 10.3% to 5.1% on adaptive material. Per-label/Wilson gate parts still fail; no untouched control exists locally.
- **Weak subpopulations, longer training:** pizzicato ensemble 94.3%, false positives 0% (re-measured 88); fairy ensemble 94.5%, false positives 3.9%, one seed 5.6%; violin_downconverted ensemble 78.7% ❌; virgo_420hz ensemble 88.3%, false positives 5.8% ❌ (the widened gatekeeper made it worse; keep the old narrow one); emma_gnarly ensemble 92.9% on a small test ❓; loud_50hz ensemble 85.7% ❌, test contaminated by image-hash duplicates.
- **Unknown rejection:** improved 36.4% to 43.3% (420/970), known recognition 72.3% to 73.0%; gate (95% / 90%) still not met, experimental-weak.
- No external download, installation, upload, external writing, human labels or Gemini. Decisive next step for several classes: untouched test from an authorised source, frozen models, no tuning.

## Update 2026-12-18 evening — three authorised rounds

- **Low_Frequency_Lines line-like training expansion + fresh measurement:
  weak, no level, the reverse of before.** False positives on a fresh
  1000-event negative control 1.0% / 0.7%, ensemble 0.8% (gate at most
  5%; previously ensemble 9.7%), but fresh 500-event recognition 91.2% /
  84.8%, ensemble 89.2% — experimental level needs at least 90% for every
  seed and the ensemble. Leakage 0, sample O1–O3, no O4 claim.
- **Power_Line expanded material + new untouched control: gate not met,
  experimental-weak.** Fresh recognition H1 250/250 and L1 250/250 = 100%
  everywhere, held-out Scratchy false positives 0/252 (one exception
  1/252), but false positives moved to line-like types: fresh
  non-Power_Line 100/1700 = 5.9%, line-like 72/700 = 10.3% (ensemble,
  delta rule); veto improves (71/1700), gate still fails. Leakage 0.
- **Chirp two-detector coincidence test: gate met on this sample,
  experimental level, not proven.** Noise false positives 0/20; glitch
  false positives total 1/80 = 1.25%, per type blip 0/20, scattered 0/20,
  lf_burst 0/20, line 1/20 = 5.0% just inside the gate. Recognition at
  rho=12: BBH 60/60 = 100%, BNS 39/40 = 97.5%; at rho=16: 100%; rho=8
  total 72%. Limitations: small sample (20 test pairs), synthetic
  glitches, equal detector strength, Virgo not measured.
- **Strict summary unchanged:** main types 18/23 good (8 proven, 10
  experimental), 4 ❓, 1 ❌; subpopulations 21/48 good (all experimental),
  7 ❓, 20 ❌. The Chirp template experimental gate was not counted as an
  extra good main type in the strict count (small sample, synthetic
  glitches); a larger fresh sample is needed.

## Update 2026-12-18 — strict summary in numbers

- **Main types: 18/23 good** (8 proven, 10 experimental), **4 ❓**
  (Power_Line: H1 94.4% with both seeds, false-positive gate fails;
  Low_Frequency_Lines: ensemble 95.8%, false positives 9.7%, gate fails;
  Chirp: injected BBH 97.2%, BNS 100% at rho=12, but glitch false
  positives 8.3% per type, gate fails; Blip_Low_Frequency:
  experimental-weak, ensemble 99.1% and false positives 1.3% measured
  only as agreement with machine pseudo-labels, no human-labelled test),
  **1 ❌** (Wandering_Line: ensemble 78.3%, adaptive test 23, false positives 1/600, 2026-12-19).
- **Tomte is proven** on a fresh O1–O3 sample (500 tests): 99.4% and
  99.6%, ensemble 99.4%. This is not O4 evidence.
- **Subpopulations: 21/48 good, all at experimental level** (none
  proven), **7 ❓** close/to continue, **20 ❌**. Of the 28 classes in
  the 2026-12-18 weak round, 1 passed at experimental level:
  virgo_480hz_ssfs_line 93.3% with every seed, false positives 0.2%,
  untouched test 60, only with the combined CNN gatekeeper + measured
  frequency method. Labels are expert collection labels and several
  runs were undertrained: some weak results are lower bounds.
  Honest note: the weak-round report headline wrote 9 ❓ / 18 ❌, but
  its per-row judgements give 7 ❓ / 20 ❌; this package follows the
  per-row judgements.
- **Technosignature template branches (5 branches): 2 passed the gate
  at experimental level** (RAMAcraft 100% at rho=12, false positives
  0/24; unknown correlated burst 91.7%, P1 alert for human review),
  **3 did not pass** (warp analogue 52.9%, Messenger analogue 0/96,
  GW-transmitter analogue 4.2%). No branch claims alien origin; there
  is no proven artificial gravitational-wave signal.
- **The private web system is built**, with no public sharing.
  
## What is this, in simple terms?

GGWB-Cartographer classifies noise faults, called glitches, in
gravitational-wave detectors (Hanford H1, Livingston L1, Virgo V1) from
four-window spectrogram images (0.5 / 1 / 2 / 4 second windows). The system
does not just name one class: it gives the first three possibilities with a
confidence percentage, marks uncertain cases separately and directs them to
human review, and adds an explanation from the internal knowledge base: why
this shape, and what would decide the hard boundary. It does not claim a
cause without auxiliary channels and an engineering log; coincidence is
correlation, not proof of cause.

Long-term goal: classification with subpopulations per detector and per run,
with diagnostics, and eventually a search for correlated unknown signals
between detectors and for the stochastic gravitational-wave background.
**Honest limit: the system is not yet able to search for a stochastic
background.** The classifier is the first step.

## Working method and quality bar

- We train only on confident labels; uncertain labels are honestly discarded.
  Machine pseudo-labels do not enter primary training.
- We verify every source, including experienced collection curators; they
  are human too and can be wrong. A collection label alone is not evidence:
  purity checks, deduplication, negative controls and a gate are required.
- The gate is fixed in advance and cannot be relaxed afterwards: recall at
  least 90% at experimental level and at least 95% at proven level; false
  positives at most 5%; false positives with at least 90% confidence at most
  2%; Wilson 95% upper bound at most 10%; and it must hold for every
  training seed and for the ensemble decision as well.
- We do not tune thresholds after seeing results, do not swap a model or a
  seed for a prettier number, and do not drop events afterwards.
- The goal is near-errorless recognition approaching 100% for every main
  class and subpopulation. We honestly do not promise 100%; we approach it
  with gates and uncertainty flagging. Where the sample is small, we say so
  and do not claim certainty.
- Leakage check on every evaluation: identifier and image-hash overlap
  between the training / validation / test / control sets must be 0.

## Proven part (primary model)

O4 v9 model, 9 classes, with volunteer-consensus labels:

- Test: 382 events, accuracy **97.64%** (373/382), balanced accuracy
  0.975, macro F1 0.977, 95% interval 96.1–99.0%.
- H1 98.03% (n=203), L1 97.21% (n=179). Calibration ECE 0.021.
  At at least 90% confidence, coverage is 92.1% and accuracy 99.15%.
- Per-class recall: Extremely_Loud 100% (n=47),
  Low_Frequency_Burst 100% (n=39), Blip 98.3%, No_Glitch 98.3%,
  Scattered_Light 98.3%, Koi_Fish 96.7%, Repeating_Blips 93.2%
  (the weakest proven class), Power_Line 92.3% (n=13, L1 only),
  Blip_Low_Frequency was n=1 in the 2026-12-17 model (not evidence); on 2026-12-18 ensemble 99.1% on machine pseudo-labels (test 220), experimental-weak.
- **Large fresh O4 sample (2026-12-17):** Blip 96.2% (993 tests),
  Koi_Fish 95.3% (984), Scattered_Light 99.6% (469); overall
  accuracy 96.46%. All three classes pass both the 90% and the 95% gate.
  Limit: the sample is almost entirely O4a and Scattered_Light is almost
  only H1, so it is not equally valid for the whole O4 run.
- Limits: the label is volunteer consensus, not expert ground truth;
  a 369-event part of the 382-event test was already measured in an earlier
  stage; 11 O4 classes are still missing at proven level from this model.
  For comparison, the Gravity Spy O4 classifier (Wu et al. 2025) reached
  94.1% accuracy over 23 classes — our 97.64% over 9 classes is not
  directly comparable with it.

## Experimental part (passes the gate, usable with labelling)

- **Missing main classes from raw volunteer material** (not O4 evidence,
  era/detector transfer not proven): Paired_Doves 95.0% (n=40),
  1400Ripples 100% (n=100), Whistle 95.9–99.3% (n=145),
  Fast_Scattering/CROWN 97.0–98.0% (n=99), Helix 100% with both seeds
  (50/50, control false positives 0.49% / 1.97%), Light_Modulation
  97.5% with both seeds (39/40, control false positives 0.33% / 1.15%),
  Tomte proven on a fresh O1–O3 sample (500 tests) 99.4% / 99.6%, ensemble 99.4%, at
  experimental level (not O4 evidence). They pass the gate with both
  seeds, at experimental level.
- **Rare classes, secondary model:** 1080Lines 34/34, Scratchy
  18/18, Air_Compressor 11/11, Wandering_Line ensemble 73.9% on 2026-12-18, 78.3% after local repair on 2026-12-19 (adaptive test 23, FP 1/600), gate no, ❌, Violin_Mode on a fresh
  sample 94.4–95.6% with collection labels (not consensus). The sample is
  small and there is seed spread (82.7–93.3% on the 75-event evaluation
  set).
- **Subpopulations (2026-12-18):** 21/48 good, all experimental (none proven), 7 ❓, 20 ❌; new pass: virgo_480hz_ssfs_line 93.3% with every seed, false positives 0.2%, untouched test 60, combined CNN gatekeeper + measured frequency only (among others
  beam_jitter, 589 Hz, Fairy/tall fireball, neoTomte, Virgo Cone,
  Fireball flock repaired to 92–96% on a fresh sample, 9 Virgo/L1 subtypes,
  ecc_crown_h, ub_fountains, virgo_left_slanting_blip and
  trumpetfish_blip repaired). A subtype does not replace a main class.
  Recall is weak for several subtypes (neoTomte 76.3–88.8%, Virgo Cone
  71.4–92.9%, violin_downconverted 54.5%) and their tests are small
  (typically 11–15 events), so they are indicative, not proof.
- **Chirp (real signal):** only the ensemble decision + the fixed 0.86
  threshold may be used. On fresh noise, false positives are 4/288 = 1.39%
  (Wilson upper bound 3.52%); recall of injected moderate BBH signals is
  72.9–75.0%. A single seed on its own can be above the gate (5.56%), Virgo (V1) is not
  proven, and real Chirp recall is low (22/61). BNS recognition has
  improved, but false alarms on noise block it, gate no. The GW
  template branch's earlier 29/30 result is not evidence because of a
  noise-level error. Julio's GW150914 check: Chirp H1 94.13%, L1
  95.26%, with the trained-example limit, not fresh evidence. An
  earlier flawed Chirp conclusion (learning the white-strip feature)
  has been retracted; that model is not usable.
- **Line-class boundary** (1400Ripples / Whistle / Violin_Mode / 1080Lines /
  Pizzicato): ensemble balanced accuracy 98.25%; Violin_Mode and Pizzicato
  do not yet pass the gate with every seed. Uncertainty flagging highlights
  the hard cases: accuracy of flagged cases is 70.5%, of unflagged cases
  99.0%.

## Weak or rejected part (stated honestly)

- **Helix and Light_Modulation:** after retraining they pass the
  experimental gate (Helix 50/50 with both seeds, control false
  positives 0.49% / 1.97%; Light_Modulation 39/40 with both seeds,
  control false positives 0.33% / 1.15%). Not O4 evidence, and
  era/detector transfer is not proven.
- **Power_Line H1:** the false positives disappeared when the rare
  classes were included, but H1 recall was 72–83% earlier and
  94.4% with both seeds (H1 test 18) on 2026-12-18, but the false-positive gate fails; earlier (2026-12-17) 77.8–88.9%; the block is the shortage of
  material.
- **Tomte as a main class ✅ proven** on a fresh O1–O3 sample (500 tests): 99.4% / 99.6%, ensemble 99.4%, in the adaptive O1–O3
  measurement, experimental level, not O4 evidence; earlier
  era-transfer recall 40.6% on the 1000-event sample.
- **Low_Frequency_Lines as a main class ❓:** fresh 500 tests, ensemble 95.8%, false positives 9.7%, gate fails; earlier 79.7% / 88.2%;
  earlier era-transfer recall 10.0% on the 1000-event sample. Measured
  at experimental level as a subtype (lfl_sans_cap), but a subtype
  does not replace a main type.
- **Unknown / none-of-these handling:** experimental protection exists
  (probability threshold), but there is no gate-level proof: rejection
  was 22–23% earlier, high-confidence accepted unknowns 12.9% instead
  of the 2% gate; unknown rejection is 36.4% (2026-12-18; earlier 18.8%), gate no.
- **Strict summary (2026-12-18):** main types 18/23 good (8 proven, 10 experimental), 4 ❓, 1 ❌; subpopulations 21/48 good (all experimental), 7 ❓, 20 ❌.
- **Rejected subtypes** for gate or purity reasons, not recommended as
  standalone classes: agriculture_fast_scattering, scratchy_to_drenched,
  loud_50hz, virgo_meadow, virgo_west_end_roll, virgo_420hz_sdb1_line,
  fireball_kulso (virgo_480hz_ssfs_line passed experimentally on 2026-12-18; emma_gnarly_whistles ❓ close/to continue),
  lion_virgo_peanuts, lion_line_256hz, and more in the table.

## Large-sample evaluation

- Fresh samples of 500, then 1000 events per class where confident material
  existed; 13,174 usable events in total in the 1000-event O1–O3
  era-transfer evaluation (accuracy 54.80% with the O4 v9 model — this is
  transfer, not O4 evidence; recall of untrained classes is 0%, as
  expected). In era transfer, Extremely_Loud 94.1%,
  Low_Frequency_Burst 91.5% and Scattered_Light 99.3% pass the gate.
- A 1000-event fresh test is available at pool level for 12 classes; for
  9 rare classes not even 500, because confident material is scarce or the
  fresh pool has run out. For subtypes, a 500-event fresh test does not
  currently exist.
- A stricter leakage check found 38 not-fully-fresh events in the 500-event
  sample; after exclusion n=6962, and the gate verdicts are unchanged.
  The reports include this correction.

## Diagnostics and knowledge base

- Own spectrogram production and Q determination proven with a gate:
  agreement of our own Q is 93.0% (66/71), and class agreement on a fresh
  sample is 94.3% (33/35) against the Gravity Spy images. Limit: the sample
  is small and O3-era, from the 4096 Hz GWOSC release, with no information
  above 2048 Hz.
- GPS-based diagnostics prepared: GPS + detector input, a 64 s raw block,
  our own Q, a four-window spectrogram, top-3 with uncertainty flagging,
  and linking of auxiliary channels and the engineering log (aLOG) only as
  correlation, with human confirmation of the log. Tried end to end on one
  event (GW231123_135430 H1: reflected-light channel ratio 1.79, robust
  z=2.22, a weak-to-moderate witness signal, not proof of cause; the event
  is not named in aLOG).
- Internal knowledge base from the public Gravity Spy Talk/Wiki
  descriptions, with our own Hungarian summaries and source- and
  evidence-level labels: **there is a description for 26/26 main classes**,
  and sheets for 38 subpopulations/candidates. Numeric Q data in the
  sources: 0/26 — we do not invent Q thresholds; we measure them on fresh
  samples. Text explanation alone gives 0 percentage points of accuracy
  improvement; its value is helping human review. Measurable rules (peak
  frequency, bandwidth, duration, Q) could by estimate add +10–15
  percentage points on hard cases — an estimate, not a measurement, to be
  checked against the gate.
- The top-3 explanation module is built and tested (25/25 checks);
  as a first step it will be integrated only into the command-line
  recognizer, by the owner's decision; the web interface is unchanged.
- The first trial of a correlated signal and the preparation of the GW
  alert procedure have been done; preparation and a first trial, not a
  proven correlated-signal search.

## Live test

Four-window spectrograms presented by the owner, with human judgement:
6 cases, **3 confirmed correct** (Blip 97.9%, Scattered_Light 99.0%,
Extremely_Loud 99.0%), **3 hard boundary cases** with uncertainty flagging
and multiple candidates (line-like point; Power_Line 80.6%; Tomte 49.4% /
Koi_Fish 44.5%), **0 confirmed wrong**. With a single image, accuracy drops
sharply (Blip with one image 82.1% with an uncertainty flag, with four
windows 97.9% correct), so four-window mode is mandatory.

## What still remains

1. O4 evidence for Helix and Light_Modulation, and proof of their
   era/detector transfer on a larger fresh sample (the experimental
   gate is already passed).
2. Joint improvement of the Power_Line false-positive gate (H1 94.4% with both seeds,
   material-shortage block) and the rare-class control;
   Low_Frequency_Lines false positives (9.7%) and Chirp glitch false positives (8.3% per type).
3. A proven gate for unknown / none-of-these handling (rejection 36.4%).
4. Integrating the diagnostics and experimental classes into the interface
   by the owner's decision, with evidence-level labelling.
5. An O4 end-to-end trial on raw data; fresh O4 samples for more classes as
   soon as public labels are available.
6. Strengthening Chirp BNS/Virgo (BNS block: noise false alarms; GW
   template branch 29/30 not evidence); long V1 material only by owner
   decision. Proof of the correlated signal and GW alert procedure.
7. Rule measurement with event counts for hard boundaries, on a fresh
   sample, with the unchanged gate.
8. The GitHub upload plan and the owner's permission (see the separate plan).

## Data sources and licences (summary)

- Gravity Spy volunteer consensus (Zenodo releases): use under the release
  licence and with citation; the latest volunteer release is 13904422
  (2024-11-19), CC BY-NC-ND 4.0. There is currently no new volunteer
  release.
- GWOSC raw strain and event catalogue: CC BY 4.0, with citation.
- Zngbadi's collections: the curator previously permitted their use; the
  owner's own collection is likewise permitted.
- External collections (EcceruElme, GreyJedi1918, Nicm25, liongw,
  emma.charlton, UnbiasedBrigade): no usage permission is in hand, so these
  remain internal experimental material and may not be shared externally.
  The Zooniverse terms grant a licence from the contributor to Zooniverse
  and its collaborators; this is not an automatic licence to a third party.
- Talk/Wiki texts: our own summaries, with source attribution, without
  verbatim copying.
- Detailed upload plan: `github-feltoltesi-terv.md`.

## No_Glitch gatekeeper round 2 (2026-12-19, adaptive)
Ready 7-class CNN ensemble on B test: No_Glitch recall 100% (60/60), glitch→confident No_Glitch 0% (0/588). Profile-deviation gatekeeper lowered recall to 96.7% without reducing errors, not adopted. Background-profile deviation as diagnostic: AUC 0.995 (B), 0.936 (A, detector/run profile); 1080Lines is background-like, frequency-position branch AUC 0.697. Status unchanged 40/71, no new level without untouched test.


## No_Glitch noise-budget knowledge (2026-12-20)
The Livingston ASD plot is not a No_Glitch spectrogram. Verified knowledge added: the raw background is frequency-dependent and varies by detector/run; seismic/control, coating thermal and quantum noise can dominate different bands, sharp peaks can mark persistent lines, and whitening can make a weak line or arc look background-like. Background-profile deviation remains diagnostic only (adaptive AUC 0.936–0.995), not an adopted gatekeeper. No unverified claim, standing or level change was added. Details: `trainingset/no-glitch-zajkoltsegvetes-2026-12-20/jegyzet.md`.

## Physical features for unknown sibling pairs (2026-12-19)

In an adaptive weak measurement model, PIX+FIZ rejection was 19.3% vs PIX 11.9% (+7.4 pp), known recognition 87.8%. 1400Ripples did not improve. Gate not met, status 40/71, no upload.

## Physical features in the unknown meta-model (2026-12-19)

In an adaptive weak measurement model on identified image
material with two-fold cross-fitting: meta-model with score +
physical features rejected 3.0% (12/404) vs 6.7% (27/404) for
score features only (−3.7 pp), AUROC 0.378, below chance. The
pre-registered decision rule was not met; this direction is
dropped in this form. Cause: in the rotation the held-out
class's physical profile appears as known in meta-training.
Physical features belong in the base model: PIX+FIZ base 29.7%
vs PIX base 21.3% with class thresholds. Gate not met, status
40/71, no upload.

## Profile-deviation physical features at meta level (2026-12-19)

In an adaptive weak measurement model on identified image
material with two-fold cross-fitting: meta-model with score +
profile-deviation features (deviation from the predicted
class's training physical profile, without class identity)
rejected 16.1% (65/404) vs 6.7% (27/404) for score features
only (+9.4 pp), known recognition 83.2% vs 80.9%, AUROC 0.700
vs 0.575. The pre-registered decision rule was met. With strict
meta-training 17.6%, with nearest known profile distance 23.0%.
Gate not met, status 40/71, no upload.

- Profile deviation in the real meta structure with physical base model (2026-12-19, adaptive, identified image material, S1/S2 internal selection, sibling features): combined arm (PIX+FIZ + meta with profile deviation) rejection 18.3% (74/404) vs 21.5% (87/404) for PIX-based meta with profile deviation — pre-registered decision rule not met, the two directions do not add up; known recognition 88.3% for the combined arm. With strict meta-training (rows predicting the measured class excluded) 26.0% (105/404), AUROC 0.759, strongest meta arm. Gate not met, status unchanged 40/71.

- Strict meta-training + profile deviation + physical base model on identified local material (2026-12-19, adaptive, identified score material built): main arm S3 rejection 26.0% (105/404), exceeds every baseline by at least 1 pp (S0 11.4%, S1 22.8%, S2 12.6%, S4 non-strict 18.3%) — pre-registered decision rule met; known recognition 87.4%, AUROC 0.759. 1400Ripples 7.1% did not improve. Gate not met, status unchanged 40/71.
- Strict meta form on real unknown meta material with identified score material (2026-12-19, adaptive, 20-class LOCO, 970 unknowns): main arm T3 (strict + profile deviation + physical base model) rejection 59.4% (576/970), exceeds every baseline by at least 1 pp (T0 real meta 42.1%, T1 strict PIX 39.5%, T2 strict PIX+profile 43.2%, T4 non-strict 57.0%) — pre-registered decision rule met; known recognition 83.8%, AUROC 0.908. 1400_Ripple 32.0% (0/50 on PIX arms), No_Glitch 32.0%. Gate not met (high-confidence accepted unknowns 17.8%), status unchanged 40/71.
- Unknown rejection with finer physical features (2026-12-19, adaptive, 970 unknowns): U1 rejection 38.9% (377/970), within-round T3 baseline 38.4%, decision rule not met (+0.5 pp, at least +1 pp required), known recognition 84.7%, AUROC 0.818. 1400_Ripple 0/50 on every arm, No_Glitch 22.0%. Honest limit: own GBM and simplified meta features mean this round's T3 is not comparable to the previous round's 59.4%, which remains the reference. Gate not met, status unchanged 40/71.
- Finer physical features with strong meta features (2026-12-19, adaptive, 970 unknowns): V1 (fine base + fine profile, strong Meta5 meta) rejection 54.9% (533/970) vs V0 baseline 59.4% (576/970, T3 exactly reproduced), −4.4 pp — decision rule not met, direction rejected in this form; known recognition 84.2%, AUROC 0.883. Fine profile alone −2.2 pp, fine base alone −2.4 pp; improves on No_Glitch round (56.0%), worsens on 1400_Ripple round (24.0%). Gate not met, status unchanged 40/71.

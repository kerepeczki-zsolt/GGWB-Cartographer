# Status table — every main type and subpopulation

Standing 2026-12-25: **41/63 ticks**; main types 19/23 (8 proven, 11 experimental); active subpopulations 22/40 experimental, proven 0; known recognition 83.1%, unknown rejection 63.0%, high-confidence error 16.2%, gate not met. Experimental system, not finished.

## Main types: training count, test, recognition, false positives, gate

The training count comes from the strongest model for that class. Where several models exist, the table shows the model that reaches the proven or experimental level. Where data is missing: no data.

**2026-12-18 evening rounds:** Low_Frequency_Lines fresh recognition 91.2% / 84.8%, ensemble 89.2%, false positives on fresh control ensemble 0.8% — weak, no level. Power_Line fresh recognition H1 250/250, L1 250/250, false positives fresh non-Power_Line 5.9% — experimental-weak, gate no. Chirp two-detector test gate met at experimental level on a small sample (BBH 100%, BNS 97.5% at rho=12, glitch false positives 1.25%), not counted in the strict main-type count. Summary at the time: 18/23 and 21/48. *(This 2026-12-18 summary is superseded/archived as of 2026-12-27; current standing 41/63, see audit_log/2026-12-27-p0-cleanup.md.)*

| Name | Main type or subpopulation | Training count | Test sample | Recognition | False positives | Gate |
|---|---|---:|---:|---:|---:|---|
| Extremely_Loud | main type | 222 | 47, fresh O4 8, 1000-sample 934 | 100%, fresh O4 100%, 1000-sample 94.1% | 0%, fresh O4 0.91% | yes |
| Low_Frequency_Burst | main type | 185 | 39, 1000-sample 998 | 100%, 1000-sample 91.5% | no data in the O4 test, 1000-sample 2.21% | yes |
| Blip | main type | 280 | 60, fresh O4 993, 1000-sample 992 | 98.3%, fresh O4 96.2%, 1000-sample 86.2% | fresh O4 0.24%, 1000-sample 3.45% | yes |
| No_Glitch | main type | 280 | 58, fresh O4 3, 1000-sample 949 | 98.3%, 1000-sample 99.9% | 1000-sample 26.09% due to classes not trained on | yes in the O4 test, no in era transfer |
| Scattered_Light | main type | 280 | 60, fresh O4 469, 1000-sample 996 | 98.3%, fresh O4 99.6%, 1000-sample 99.3% | fresh O4 0.74%, 1000-sample 3.54% | yes |
| Koi_Fish | main type | 280 | 60, fresh O4 984, 1000-sample 963 | 96.7%, fresh O4 95.3%, 1000-sample 89.1% | fresh O4 1.69%, 1000-sample 0.67% | yes |
| Repeating_Blips | main type | 205 | 44, fresh O3 194, 1000-sample 945 | 93.2%, fresh 97.4%, 1000-sample 90.2% | 1000-sample 6.21% | yes on fresh O3, no on the 1000-sample |
| Power_Line | main type | 83 new events (o4-v9: train 58, validation 12, test 13) | test n=13 | 12/13 correct (92.3%), secondary 37/43 (H1 13/18, L1 24/25) | ensemble 0.8% (18/2300), None_of_the_Above 5.3% (16/300) | ❓ no, no level: small test sample (n=13), per-label FP gate not met; larger untouched sample needed |
| Blip_Low_Frequency | main type | 335 machine pseudo-labels (only 27 strong human, no images) | 220 machine pseudo-labels | ensemble 99.1% | 1.3% | ✓* closed, insufficient material — experimental-weak, machine agreement only, no human-labelled test |
| 1080Lines | main type | 21 | 34, 1000-sample 996 in a model not trained on it | 34/34 experimental | no data | yes, experimental, small sample |
| Scratchy | main type | 36 | 18, 1000-sample 841 in a model not trained on it | 18/18 experimental | no data | yes, experimental, small sample |
| Air_Compressor | main type | 54 | 11, fresh pool 15 | 11/11 experimental | no data | yes, experimental, small sample |
| Wandering_Line | main type | 24 human/expert | 23 human/expert, not fresh (adaptive) | ensemble 78.3% (18/23, 2026-12-19) | 1/600 | ✓* closed, insufficient material — no, recognition gate fails |
| Violin_Mode | main type | 6, corrected with collection material | 8, fresh 90, 1000-sample 515 in a model not trained on it | 62.5%, fresh, corrected 94.4–95.6% | fresh 0% | yes, experimental, with collection labels, not consensus |
| Paired_Doves | main type | 81 | 40 | 95.0% | 0% | yes, experimental, O1/O2 material |
| 1400Ripples | main type | 400 | 100 | 100% | 0% | yes, experimental, O1, L1-skewed |
| Whistle | main type | 400 | 145, 1000-sample 976 in a model not trained on it | 95.9–99.3% | 0.3–1.7% | yes, experimental |
| Fast_Scattering | main type | 400 | 99, fresh pool 70 | 97.0–98.0% | 0.7–3.2% | yes, experimental, O3, L1-skewed |
| Helix | main type | no data (strict material 234) | 50 | 100% with both seeds (50/50) | control 0.49% / 1.97% | yes experimental, not O4 evidence, era/detector transfer not proven |
| Light_Modulation | main type | no data (strict material 223) | 40 | 97.5% with both seeds (39/40) | control 0.33% / 1.15% | yes experimental, not O4 evidence, era/detector transfer not proven |
| Tomte | main type | originally 2 as main type, neoTomte 804 as subtype | fresh O1–O3 500 | 99.4% / 99.6%, ensemble 99.4% | gate passed | ✅ yes proven on fresh O1–O3 sample, not O4 evidence |
| Low_Frequency_Lines | main type | 7, lfl_sans_cap 554 as subtype | fresh untouched 500, controls 1800 | 91.0–94.2% per seed, ensemble 92.8% (464/500) | ensemble 1.2% (22/1800), Scattered_Light 3.0% (9/300) | ✅ yes experimental, gate met with every seed; not proven (95% recall not met) |
| Chirp | main type, real signal | 291 detector samples, 116 events | injected BBH and BNS in real noise | BBH 97.2%, BNS 100% at rho=12 | glitch false positives 8.3% per type | ❓ no, gate fails, two-detector coincidence test needed |

## Subpopulations: training count, test, recognition, false positives, gate

| Name | Main type or subpopulation | Training count | Test sample | Recognition | False positives | Gate |
|---|---|---:|---:|---:|---:|---|
| beam_jitter | subpopulation | 179 | 35 | 100% | fresh control 0–0.9% | yes, experimental |
| hz589 / 589 Hz | subpopulation | 192 | 41 | 95.1–100% | fresh control 0% | yes, experimental |
| fairy / Fairy tall fireball | subpopulation | 72 (2026-12-18 run) | fresh 55 | ensemble 76.4% | 0.5–1.0% | ❌ no, mixed label, separation needed |
| neotomte / neoTomte | subpopulation | 300 (2026-12-18 run) | fresh 0 | no fresh measurement | 0% | ❓ collection exhausted, new episode/fresh test needed |
| virgo_cone / Virgo Cone | subpopulation | 300 (2026-12-18 run) | fresh 100, unvalidated remainder | 0.0% | 0% | ❌ no, label noise + undertraining |
| fireball_flock | subpopulation | 168 | 36, fresh 50 | 44.4–58.3%, fresh, corrected 92–96% | fresh 0% | yes, experimental, corrected |
| damped_crown | subpopulation | 66 | 14 | 100% | 0.09–0.26% | yes, experimental |
| steam_whistle | subpopulation | 50 | 11 | 100% | 0.77–1.54% | yes, experimental |
| mf_ripple_comb | subpopulation | 54 | 12 | 100% | 1.03–1.28% | yes, experimental |
| bird_call | subpopulation | 158 | 34 | 97.1% | 1.28–2.57% | yes, experimental |
| lfl_sans_cap | subpopulation | 300 (2026-12-18 run) | fresh 0 | no fresh measurement | 0% | ❓ no fresh test, cap-ratio feature to continue |
| pizzicato | subpopulation | 124 (2026-12-18 run, +44 new) | fresh 88 | ensemble 1.1% (54.5% without threshold) | 0% | ❌ no, undertrained run, longer training needed |
| violin_downconverted | subpopulation | 104 + local controls | fresh untouched 54, controls 230 | 79.6–90.7% per seed, ensemble 87.0% (47/54) | ensemble 1.7% (4/230) | ❌ no, recall gate not met with every seed; collection remainder exhausted |
| virgo_33hz_line | subpopulation | 62 | 13 | 100% | 2.57–2.83% | yes, experimental |
| virgo_willow | subpopulation | 65 | 14 | 100% | 0.77–0.86% | yes, experimental |
| virgo_knotted_rope_50hz | subpopulation | 67 | 14 | 100% | 0.43–0.68% | yes, experimental |
| virgo_72hz_ripple | subpopulation | 62 | 13 | 100% | 0.94–1.11% | yes, experimental |
| virgo_angel | subpopulation | 52 | 11 | 100% | 0.34% | yes, experimental |
| virgo_braid_19hz | subpopulation | 71 | 15 | 100% | 0.51–0.60% | yes, experimental |
| virgo_mushroom | subpopulation | 58 | 12 | 100% | 0.09–0.17% | yes, experimental |
| cairn_l1 | subpopulation | 60 | 13 | 92.3% | 1.37–3.51% | yes, experimental |
| l1_045hz_scattering | subpopulation | 73 | 15 | 100% | 0–0.09% | yes, experimental |
| ecc_crown_h | subpopulation | 114 | 24 | 95.8% | 0.43–0.68% | yes, experimental |
| ub_fountains | subpopulation | 51 | 11 | 100% | 1.54–4.45% | yes, experimental |
| virgo_left_slanting_blip | subpopulation | 32, with fresh expansion | fresh 60 | fresh 91.7–96.7% | fresh 2.26–3.85% | yes, experimental, corrected |
| trumpetfish_blip | subpopulation | 55, with fresh expansion | fresh 60 | fresh 91.7–96.7% | fresh 2.38–2.60% | yes, experimental, corrected |
| ecc_sparrows | subpopulation | 166 | fresh 0 | no fresh measurement | 0% | ❓ no fresh test, definition cleanup + new material needed |
| virgo_420hz_sdb1_line | subpopulation | 212 (+14 validation) | fresh untouched 41, controls 165 | 82.9% (34/41) with every variant | 0/165 | ❓ diagnostic, gate not met, n<50, neg_line_other control missing |
| virgo_480hz_ssfs_line | subpopulation | 166 (2026-12-18 run, +49 new) | untouched 60 | combined CNN gatekeeper + measured frequency 93.3% with every seed | 0.2% | ✅ yes experimental, combined method only |
| virgo_bird_chorus | subpopulation | 32 | untouched 0 (old 6/7, 7/7) | no untouched measurement | CNN 7.8% | ▣ B applied: complex/subtype flag, archived evidence row |
| virgo_meadow | subpopulation | 72 (2026-12-18 run) | 6 | 5/6, old 26/53 | 0.6% | ▣ B applied: uncertain complex, archived evidence row |
| virgo_west_end_roll | subpopulation | 111 (2026-12-18 run) | untouched 0 | old CNN 0/70 | 0% | ✓* closed, insufficient material — no, no test |
| agriculture_fast_scattering | subpopulation | 29 (2026-12-18 run) | 9 | 0% | 1.3% | ◐ A applied: Fast_Scattering episode flag, not an active row |
| scratchy_to_drenched | subpopulation | 46 (2026-12-18 run) | 14 | ensemble 79% | 7.3% | ▣ B applied: transitional/diagnostic flag, archived evidence row |
| loud_50hz | subpopulation | 50 H1 (2026-12-18 run; +126 hard negative/control images) | 14 | ensemble 79% | 8.0%, 0/72 on new lines | ❓ close, CNN with hard negatives to continue |
| ecc_1sec512 | subpopulation | 47 | 4 | ensemble 75% | 4.5% | ❌ no, small test, mixture |
| lion_line_100hz | subpopulation | 39 (2026-12-18 run) | 11 | ensemble 91% | 12.2% | ❌ no, line/dotted do not separate |
| ub_o3_longship | subpopulation | not trained | 0 | no measurement | — | ▣ B applied: archived evidence row until defined |
| fireball_kulso | subpopulation | 45 (2026-12-18 run, definition-filtered 70/154) | 14 | ensemble 7% | 2.9% | ❌ no, two populations |
| emma_gnarly_whistles | subpopulation | 47 (2026-12-18 run) | 14, not untouched | ensemble 100% | 3.3% (Wilson upper 8.2%) | ❓ most promising, definition + untouched test needed |
| lion_virgo_peanuts | subpopulation | 44 (2026-12-18 run) | 13 | ensemble 54% | 4.7% | ✓* closed, insufficient material — rejection proposed |
| lion_line_256hz | subpopulation | 35 (2026-12-18 run) | 12 + fresh 4 | ensemble 83.3% / fresh 4/4 | control 5.6%, hard negatives 45.1% | ✓* closed, insufficient material — no, bike_chain practically identical |
| ecc_tuningforks | subpopulation | 24 (2026-12-18 run) | 12 + fresh 4 | ensemble 83.3% / fresh 2/4 | 3.4% | ✓* closed, insufficient material — no, little material |
| hz589_kulso | subpopulation | 192 (2026-12-18 run) | 41 + external 6 | 100% / 6/6 | 3.1%, hard negatives 53% | ◐ A applied: hz589 check set, not an active row |
| ub_lowfreq_wanderers | subpopulation | 32 (2026-12-18 run) | 16 + fresh 1 | 100% | 29.4% | ▣ B applied: transitional/diagnostic flag, archived evidence row |
| coil_driver | subpopulation | not trained separately | — | no separate measurement | — | ◐ A applied: violin_downconverted sublabel, not an active row |
| line_1075_1120hz | subpopulation | 6 in total | — | LOO prototype 3/6 | — | ✓* closed, insufficient material — material shortage |
| wandering_harmonics | subpopulation | 14 (2026-12-18 run) | 7 | 71.4% | 1.9% | ✓* closed, insufficient material — gate no, diagnostics as subtype |

## Failures and open problems (honestly)

### Unknown rejection — the weakest point
A closed-set classifier can force an unknown signal into a known class.
Best directing result on local adaptive material: **rejection 63.0%,
known recognition 83.1%, high-confidence error 16.2%**. The gate
(95% / 90% / at most 2%) is **far from met**; no level is claimed.

Four targeted rounds on 2026-12-25, **none adopted**:
| Round | Rejection | Known recognition | High-confidence error |
|---|---:|---:|---:|
| Narrower sibling guard | 59.8% | 83.5% | 18.0% |
| Neighbour agreement | 60.3% | 83.5% | 18.3% |
| Double veto (physical distance + energy) | 64.0% | 82.5% | 16.1% |
| Training-side leave-one-family-out counterexamples | 55.3% | 82.8% | 17.6% |
| **Best directing (unchanged)** | **63.0%** | **83.1%** | **16.2%** |

Auxiliary-channel round (2026-12-25): 0 common usable samples — local
material is O1/O2 era (2015–2017), public auxiliary data is O3/O4 era;
they do not meet in time. This is a data-availability limit, not a
refutation of the method.

### Further honest limits
- **Power_Line:** o4-v9 test n=13, 12/13 correct; secondary 37/43; small sample, no level; false-positive side
  is measurable (2300 controls, ensemble 0.8%, but None_of_the_Above 5.3%).
- **violin_downconverted:** 87.0% on 54 fresh positives; detector-transfer
  failure (L1 92.2%, H1 0/3), 0 untouched H1 positives locally.
- **virgo_420hz:** 82.9% on 41 fresh positives, false positives 0/165;
  n<50, no level can be given.
- **Chirp:** small-sample experimental gate (BBH 100%, BNS 97.5%, glitch
  false positives 1.25%); not proven, Virgo not measured.
- **Fairy, emma_gnarly:** 0/0 untouched local positives.
- **Loud_50hz:** core boundary (46–50 Hz) awaits a definition decision.
- 8 rows closed as ✓* "closed, low material" (not ticks):
  Blip_Low_Frequency, Wandering_Line, virgo_west_end_roll,
  lion_virgo_peanuts, lion_line_256hz, ecc_tuningforks,
  line_1075_1120hz, wandering_harmonics.
- No stochastic-background (SGWB) search and no live LIGO connection.
  The web interface's Frame reading is unverified on real samples and
  its Q view is approximate, so its code is not in this repository.


## Historical measurements

## Fresh O4 measurement, primary O4 v9 model

Overall accuracy on labelled O4 events is 96.46%. This is the strongest new evidence: Blip, Koi_Fish and Scattered_Light pass the gate at the proven level even on a large fresh O4 sample.

| Name | Main type or subpopulation | Test sample | Recognition | Wilson 95% uncertainty interval | False positives | High-confidence FP | Gate 90% | Gate 95% |
|---|---|---:|---:|---|---:|---:|---|---|
| 1080Lines | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| 1400Ripples | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Air_Compressor | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Blip | main type | 993 | 96.2% | 94.8–97.2% | 0.24% (4/1648) | 0.00% | yes | yes |
| Blip_Low_Frequency | main type | 0 | no data | no data | 0.19% (5/2641) | 0.04% | no | no |
| Chirp | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Extremely_Loud | main type | 8 | 100.0% | 67.6–100.0% | 0.91% (24/2633) | 0.46% | yes | yes |
| Fast_Scattering | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Helix | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Koi_Fish | main type | 984 | 95.3% | 93.8–96.5% | 1.69% (28/1657) | 0.48% | yes | yes |
| Light_Modulation | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Low_Frequency_Burst | main type | 0 | no data | no data | 0.04% (1/2641) | 0.00% | no | no |
| Low_Frequency_Lines | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| No_Glitch | main type | 3 | 100.0% | 43.8–100.0% | 1.82% (48/2638) | 0.72% | yes | yes |
| Paired_Doves | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Power_Line | main type | 0 | no data | no data | 0.76% (20/2641) | 0.15% | no | no |
| Repeating_Blips | main type | 0 | no data | no data | 4.32% (114/2641) | 0.91% | no | no |
| Scattered_Light | main type | 469 | 99.6% | 98.5–99.9% | 0.74% (16/2172) | 0.14% | yes | yes |
| Scratchy | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Tomte | main type | 2 | 50.0% | 9.5–90.5% | 0.34% (9/2639) | 0.00% | no | no |
| Violin_Mode | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Wandering_Line | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |
| Whistle | main type | 0 | no data | no data | 0.00% (0/2641) | 0.00% | no | no |

Fresh O4 accuracy of the other models on labelled events: secondary experimental 98.05%, old O4 98.70%, O3 98.37%. Blip/Koi_Fish/Scattered_Light pass the gate at both the 90% and 95% levels in all four models. Honest limit: the O4 sample is almost entirely O4a, and Scattered_Light is almost only H1 (510/516 selected), so it does not apply equally to the whole O4 run. The fresh O4 samples for Extremely_Loud (n=8), No_Glitch (n=3) and Tomte (n=2) are small and are not evidence.

## 1000-sample O1–O3 measurement, primary O4 v9 model

Overall accuracy is 54.80%, n=13174. This is an era-transfer measurement, not O4 evidence: the O4 model did not learn all O1–O3 classes, so recognition of classes it was not trained on is 0%. On the same sample, the O3 model reaches 75.38%, the secondary model 57.20%, and the old O4 model 51.66%.

| Name | Main type or subpopulation | Test sample | Recognition | Wilson 95% uncertainty interval | False positives | High-confidence FP | Gate 90% | Gate 95% |
|---|---|---:|---:|---|---:|---:|---|---|
| 1080Lines | main type | 996 | 0.0% | 0.0–0.4% | 0.00% (0/12178) | 0.00% | no | no |
| 1400Ripples | main type | 0 | no data | no data | 0.00% (0/13174) | 0.00% | no | no |
| Air_Compressor | main type | 15 | 0.0% | 0.0–20.4% | 0.00% (0/13159) | 0.00% | no | no |
| Blip | main type | 992 | 86.2% | 83.9–88.2% | 3.45% (420/12182) | 1.02% | no | no |
| Blip_Low_Frequency | main type | 0 | no data | no data | 4.80% (632/13174) | 2.31% | no | no |
| Chirp | main type | 0 | no data | no data | 0.07% (9/13174) | 0.00% | no | no |
| Extremely_Loud | main type | 934 | 94.1% | 92.4–95.4% | 0.92% (112/12240) | 0.16% | yes | no |
| Fast_Scattering | main type | 70 | 0.0% | 0.0–5.2% | 0.00% (0/13104) | 0.00% | no | no |
| Helix | main type | 0 | no data | no data | 0.00% (0/13174) | 0.00% | no | no |
| Koi_Fish | main type | 963 | 89.1% | 87.0–90.9% | 0.67% (82/12211) | 0.16% | no | no |
| Light_Modulation | main type | 0 | no data | no data | 0.00% (0/13174) | 0.00% | no | no |
| Low_Frequency_Burst | main type | 998 | 91.5% | 89.6–93.1% | 2.21% (269/12176) | 0.68% | yes | no |
| Low_Frequency_Lines | main type | 990 | 10.0% | 8.3–12.0% | 0.01% (1/12184) | 0.00% | no | no |
| No_Glitch | main type | 949 | 99.9% | 99.4–100.0% | 26.09% (3190/12225) | 15.00% | no | no |
| Paired_Doves | main type | 0 | no data | no data | 0.00% (0/13174) | 0.00% | no | no |
| Power_Line | main type | 998 | 42.3% | 39.3–45.4% | 0.30% (37/12176) | 0.02% | no | no |
| Repeating_Blips | main type | 945 | 90.2% | 88.1–91.9% | 6.21% (760/12229) | 1.01% | no | no |
| Scattered_Light | main type | 996 | 99.3% | 98.6–99.7% | 3.54% (431/12178) | 1.18% | yes | yes |
| Scratchy | main type | 841 | 0.0% | 0.0–0.5% | 0.00% (0/12333) | 0.00% | no | no |
| Tomte | main type | 996 | 40.6% | 37.6–43.6% | 0.10% (12/12178) | 0.00% | no | no |
| Violin_Mode | main type | 515 | 0.0% | 0.0–0.7% | 0.00% (0/12659) | 0.00% | no | no |
| Wandering_Line | main type | 0 | no data | no data | 0.00% (0/13174) | 0.00% | no | no |
| Whistle | main type | 976 | 0.0% | 0.0–0.4% | 0.00% (0/12198) | 0.00% | no | no |

In era transfer, Extremely_Loud, Low_Frequency_Burst and Scattered_Light pass the gate at the 90% level. At the 95% level, only Scattered_Light passes. Repeating_Blips recognition is 90.2%, but its false-positive rate is 6.21%, so it does not pass the gate. No_Glitch recognition is 99.9%, but its false-positive rate is 26.09%, because it labels classes it was not trained on as No_Glitch.
- Unknown rejection with finer physical features (2026-12-19, adaptive, 970 unknowns): U1 rejection 38.9% (377/970), within-round T3 baseline 38.4%, decision rule not met (+0.5 pp, at least +1 pp required), known recognition 84.7%, AUROC 0.818. 1400_Ripple 0/50 on every arm, No_Glitch 22.0%. Honest limit: own GBM and simplified meta features mean this round's T3 is not comparable to the previous round's 59.4%, which remains the reference. Gate not met, status unchanged 40/71.
- Finer physical features with strong meta features (2026-12-19, adaptive, 970 unknowns): V1 (fine base + fine profile, strong Meta5 meta) rejection 54.9% (533/970) vs V0 baseline 59.4% (576/970, T3 exactly reproduced), −4.4 pp — decision rule not met, direction rejected in this form; known recognition 84.2%, AUROC 0.883. Fine profile alone −2.2 pp, fine base alone −2.4 pp; improves on No_Glitch round (56.0%), worsens on 1400_Ripple round (24.0%). Gate not met, status unchanged 40/71.

> Continuation with local material (2026-12-20, standing unchanged 41/71, no new level, adaptive material): sibling guard in T3 structure did not meet the decision rule (rejection 67.3%, known 81.5%); loud_50hz shoulder uncertain labelling prepared without a definition decision (54 core, 39 shoulders, 2 outliers); fairy/emma untouched local positives 0/0; virgo_420 rescue candidate not adopted due to overfitting in cross-validation. Details: `trainingset/folytatas-2026-12-20/jelentes-osszesito.md`.

> Sibling-guard eased selection rule + audits (2026-12-20, standing unchanged 41/71, no new level, adaptive material): with the eased rule (delta at most 0.03, inner known-recall loss at most 1.0 pp, selection on calibration only, protocol fixed before the run) the sibling guard met the decision rule on adaptive material: rejection 58.5% to 63.0% (+4.5 pp), known recall 83.9% to 83.1% (−0.8 pp), high-confidence accepted unknown 18.0% to 16.2%; the gate (95% / 90% / at most 2%) is far from met, a level needs an untouched sample. Power_Line delta stability audit: the exact s = −0.3 choice is unstable (chosen in 2.0% of 2000 bootstraps), the joint gate of the fixed −2.2/−2.8/−2.8 deltas holds in 45.7% of bootstraps, seed 20261281 is the bottleneck. Violin H1 audit: untouched H1 positives locally 0 (18 H1 total, all with a role), no new untouched neg_crown locally. Details: `trainingset/testver-or-enyhitett-2026-12-20/jelentes-osszesito.md`.

> Ranked adaptive round 2026-12-20 (local adaptive material, standing unchanged 41/71, no new level): lfl_sans_cap measurement did not run (awaiting approval); neotomte FP 18.1% fails gate, no candidate; ecc_sparrows frozen candidate F threshold 0.36 (held 35/35, cross 36/40, FS FP 0/180), no level without untouched test; virgo_west_end_roll 45.8%/FP 5.9%, local route closed. Details: `trainingset/rangsor-adaptiv-2026-12-20/jelentes-osszesito.md`.

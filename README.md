# GGWB-Cartographer

[![CI](https://github.com/kerepeczki-zsolt/GGWB-Cartographer/actions/workflows/ci.yml/badge.svg)](https://github.com/kerepeczki-zsolt/GGWB-Cartographer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)

**English** | [Magyar](README.hu.md)

## Classification, subpopulations and diagnostics of gravitational-wave detector glitches

**Status: 2026-12-25. Experimental research system — not finished, not
final, not an official LIGO product.** Every number below is reported
honestly, including failures.

## Summary in numbers

| Metric | Value |
|---|---|
| Active standing | **41/63 ticks** |
| Main types | **19/23 passing** (8 proven, 11 experimental), 3 ❓, 1 ❌ |
| Active subpopulations | **22/40 passing**, all experimental; proven subpopulations **0** |
| Known recognition (adaptive material) | **83.1%** |
| Unknown rejection (adaptive material) | **63.0%** (gate: 95% — not met) |
| High-confidence error | **16.2%** (gate: at most 2% — not met) |
| Closed low-material rows (✓*, not ticks) | 8 |

The denominator fell from 71 to 63 on 2026-12-20 due to definition
cleanup; ticks stayed at 41. **That is not a model improvement**, only
honest bookkeeping.

## Installation and quickstart

```bash
git clone https://github.com/kerepeczki-zsolt/GGWB-Cartographer.git
cd GGWB-Cartographer
python -m pip install -r requirements.txt
python -m pytest -q          # 36 automated tests
python examples/quickstart.py
```

Optional extras: `pip install -e ".[spectrogram]"` (GWpy, matplotlib),
`pip install -e ".[model]"` (PyTorch, Pillow), `pip install -e ".[dev]"`.

## What is — and is not — in this repository

| In this repository | Not in this repository |
|---|---|
| Signal-processing core (`ggwb/`): spectrogram parameters, diagnostics, unknown-rejection metrics, public-data clients | The local HU/EN web interface (unfinished; Frame reading unverified, Q view approximate) |
| Trained main CNN weights (`models/`, base64 text with SHA-256 manifest and restore script) and the training pipeline (`training/`: builders, protocols, leakage checks, train/evaluate code, logs, test results) — see [docs/MODEL.md](docs/MODEL.md) | Specialist/experimental seed models beyond the six main weights |
| 36 automated tests (`tests/test_*.py`), CI on Python 3.11/3.12 | Live LIGO connection or stochastic-background search |
| Full status tables, methodology, development log with failures | The 5.5 GB training archive (linked verifiably in [DATA.md](DATA.md)) |
| Data manifest with SHA-256 checksums (`data/`) | Any live LIGO connection or stochastic-background search |

> **Legacy material warning.** The 66 legacy text files from the first
> development phase (root exploratory scripts, `scripts/`, `audits/`,
> `pipeline/`, `framework/`, non-automated `tests/` files, early text
> reports) have been moved into
> [`archive/legacy-experiments/`](archive/legacy-experiments/README.md)
> and removed from their original paths. The binary legacy artefacts
> (2,200 simulated `.npy` arrays, `v12_deep_model.pth`, `logs/*.png`;
> 2,203 files) have been collected into a single labelled archive
> package, `ggwb-legacy-archive-2026-12-28.zip` (78,478,805 bytes,
> SHA-256 `5bd75a4515f8500a0af857715fe26a8c166f4ee9dad3fc92807288ba700527e9`, per-file manifest inside, 2,203/2,203 checksums
> verified), built 2026-12-28 for publication as a release asset; see
> [`audit_log/2026-12-28-legacy-archive-package.md`](audit_log/2026-12-28-legacy-archive-package.md).
> Until that asset is published and the single removal commit lands,
> the original files still sit at their original paths — the upload
> path accepts UTF-8 text only and cannot delete 2,203 files in one
> commit. All of this is historical material only: hard-coded local
> paths, synthetic data and superseded claims; **not** part of the
> current system, not covered by the tests, and must not be cited as
> results. See [docs/LEGACY.md](docs/LEGACY.md). The maintained code is
> `ggwb/` with `tests/test_*.py`.

## What the system does

1. **Input:** Gravity Spy spectrograms in four time windows
   (0.5 / 1 / 2 / 4 s), tagged by detector and observing run.
2. **Classification:** convolutional neural networks per type and
   subpopulation, with percentage confidence and top-3 candidates.
3. **Diagnostics:** physical features (line track, frequency drift,
   thickness, brightness, duration, harmonics), background-profile
   deviation, similarity search.
4. **Unknown rejection:** sibling guard and meta-model try to flag
   unknown signals for human review (currently weak, see below).
5. **Output:** type + confidence percentage + diagnostic explanation +
   uncertainty marking.

## Measurement protocol (step by step)

1. Train only on **certain labels**; expert collection labels are not
   consensus, machine pseudo-labels are not proven labels.
2. Purity checks, deduplication (ID, URL, image hash) and negative
   controls in every measurement; leakage must be 0.
3. **Experimental gate:** recognition at least 90%, false positives at
   most 5%, false positives at ≥90% confidence at most 2%, Wilson 95%
   upper bound at most 10% — for every seed and the ensemble.
4. **Proven gate:** recognition at least 95% on fresh, untouched
   samples, every seed. Target at least 500, preferably 1000 fresh
   tests per class; 100–382 samples are not accepted as final proof.
5. Protocol fixed before measurement, models and thresholds frozen,
   no tuning on the test set. A measured fresh set afterwards counts
   as adaptive material.
6. Unknown-rejection gate: 95% rejection, 90% known recognition, at
   most 2% high-confidence error.

## Every main type and subpopulation

Full table with training counts, test samples, recognition, false
positives and gate verdicts:
**[docs/STATUS_TABLE.md](docs/STATUS_TABLE.md)**
(Hungarian: [docs/STATUS_TABLE.hu.md](docs/STATUS_TABLE.hu.md)).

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
The evaluation code and definitions are in
[`training/open_set/`](training/open_set/README.md); the input score
material is not in this repository tree, so the numbers are not
reproducible from the repository tree alone. The inputs are
hash-identified in
[`audit_log/2026-12-27-score-and-manifest-archive.json`](audit_log/2026-12-27-score-and-manifest-archive.json)
and published in the
[score and manifest archive release](https://github.com/kerepeczki-zsolt/GGWB-Cartographer/releases/tag/archive-2026-12-27)
(ZIP SHA-256
`34fb7ce68588621bf13b642bf84bfb723433a293b958dafa4b56551d9b810f30`),
so an external reviewer can download and verify them; see
[`audit_log/2026-12-27-release-archive-published.md`](audit_log/2026-12-27-release-archive-published.md).
This is reproducibility of the reported numbers, not a blind test.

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


## Data

- Training spectrograms: [DATA.md](DATA.md) — 31,868 spectrograms,
  22 classes, Drive link and SHA-256 manifest
  (`data/spectrogram-manifest.csv`).
- Official public source: Zenodo, DOI 10.5281/zenodo.1476551, CC BY 4.0.
- Public data connections: GWOSC, Zooniverse/Gravity Spy, aLOG
  (read-only).

## Code and tests

- `ggwb/` — spectrogram, diagnostics, unknown-rejection and
  public-data client modules.
- `speculative/` — technosignature template thought experiment,
  separated from the classifier; not detector science, not counted
  in the status tables, not evidence. See
  [speculative/README.md](speculative/README.md).
- `tests/test_*.py` — 36 automated tests. Run:
  `pip install -r requirements.txt && python -m pytest -q`
  (`pyproject.toml` runs only the real test files; legacy experimental
  files — `tests/blind_test.py`, `audits/`, `scripts/` — are historical
  material, not tests, and are excluded from the test path).
- Detailed methodology: [docs/METHODOLOGY.md](docs/METHODOLOGY.md),
  references: [docs/REFERENCES.md](docs/REFERENCES.md),
  reproducibility: [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md),
  development log including failures:
  [docs/DEVELOPMENT_LOG.md](docs/DEVELOPMENT_LOG.md).

## What is missing for a finished system?

1. Unknown rejection 63.0% → 95% gate (needs an open-set architecture
   or new O3/O4-era material with auxiliary channels).
2. Main types from experimental to proven level on large fresh samples.
3. Proven subpopulations are currently 0.
4. Auxiliary-channel and engineering-log linkage, probable-cause
   summaries.
5. Stochastic-background search and live connection — only after a
   working classifier.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md): open-set unknown rejection,
proven-level evidence on large fresh samples, auxiliary-channel
linkage on O3/O4-era material, and packaging of the model pipeline.

## Acknowledgements

This work builds on public data and tools from the Gravity Spy project
(Zooniverse), the Gravitational Wave Open Science Center (GWOSC), GWpy
and the LIGO/Virgo/KAGRA detector-characterisation literature; see
[docs/REFERENCES.md](docs/REFERENCES.md). Training data are used under
CC BY 4.0 with attribution (see [DATA.md](DATA.md)). This is an
independent experimental project, not an official LIGO product, and no
endorsement by the LIGO Scientific Collaboration is claimed.

## Citation

If you use this software, please cite it via [CITATION.cff](CITATION.cff)
(GitHub: "Cite this repository").

## License

MIT, see [LICENSE](LICENSE). Contributing: [CONTRIBUTING.md](CONTRIBUTING.md).
Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Security: [SECURITY.md](SECURITY.md). Changelog: [CHANGELOG.md](CHANGELOG.md).

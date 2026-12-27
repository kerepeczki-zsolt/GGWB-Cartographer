# Audit entry — H1 Power_Line sample conditions, meta-layer calibration protocol (2026-12-27)

Experimental branch `exp/ablation-ood`. The published
`archive-2026-12-27` release and every recorded number are
untouched. Nothing here is adopted into the directing setup.

## 1. H1 Power_Line sample: conditions fixed, material searched

Question from the confusion diagnosis: secondary Power_Line errors
concentrate by detector (H1 13/18 correct, L1 24/25, Fisher exact
p = 0.067), but the o4-v9 test Power_Line slice is L1-only
(13/13), so detector, era and split cannot be separated. Before
any PSD-normalisation change, H1 test material is needed.

### Conditions fixed before searching

- Human volunteer consensus label only: consensus_n >= 5 and
  consensus_frac >= 0.70 (same bar as the o4-v9 stage). ML
  pseudo-labels and below-threshold majorities do not count.
- Detector H1, era recorded per event (O4a/O4b/O4c split reported
  separately, never pooled silently).
- Disjoint from every recorded stage manifest (o4-v8, o4-v9,
  o4-masodlagos train/validation/test/secondary) at event-ID
  level; image-hash disjointness to be verified with
  `training/audit_leakage.py` (kept == 0) once images are fetched.
- Minimum size: detecting a 72% vs 96% correct-rate difference
  (the observed H1/L1 secondary rates) at alpha 0.05 with 80%
  power needs about 36 events per detector group
  (two-proportion calculation). Below n = 20 the slice is
  small-sample only; 20-35 is indicative, not decisive.

### Search result: no qualifying unused H1 material

Local candidate pool (Zenodo 13904422 volunteer classifications
plus Panoptes subject metadata, the same source the o4-v9 stage
drew its 83 new Power_Line events from), counted 2026-12-27:

| H1 Power_Line pool | n | Disjoint from manifests | Meets bar |
|---|---:|---:|---|
| Volunteer consensus, new | 33 | 0 (all 33 already in o4-v9) | already used |
| Volunteer majority below threshold | 88 | 88 (O4a 84, O4b 4) | no: consensus_frac 0.50-0.69 |
| ML pseudo-label, no consensus | 190 | 190 (O4a 98, O4b 43, O4c 49) | no: no human consensus |

In the o4-v9 manifest itself, H1 Power_Line totals 51 events
(train 29, validation 4, secondary 18, test 0). Public sources
checked the same day offer no newer labelled O4 release: the
volunteer-classification release (Zenodo 13904422, through
2024-07-20) is the source already exhausted above; older Zenodo
training sets cover O1-O3, a different era and detector state,
so they cannot answer an O4 detector question.

Verdict, honestly: **the H1 test slice cannot be built today
without lowering the label bar.** Lowering it (below-threshold
majority or ML pseudo-labels) would confound label quality with
the detector effect being tested, so it is not done. Missing:
a newer volunteer-consensus release covering O4b/O4c, or expert
labels for the 88 below-threshold H1 candidates. Until then the
detector hypothesis stays plausible but unproven (p = 0.067),
and no PSD-normalisation change is justified. No number was
invented; no kept check was run because no slice exists.

Reproducible count: `exp/h1_powerline_candidates.py` recounts
the table from a candidate-list JSON and the stage manifests.

## 2. Meta-layer per-detector calibration: protocol frozen, not run

The ablation showed the gain sits in the meta layer plus sibling
guard, not in threshold choice. Proposed next experiment:
per-detector calibration inputs to the meta layer. Protocol
fixed before any run:

- Separate validation split for calibration fitting, disjoint
  from the ablation material and from every recorded test split
  (ID + image-hash, kept == 0 via `training/audit_leakage.py`).
  The ablation is not rewritten retrospectively.
- Acceptance thresholds fixed in advance, against the recorded
  directing baseline (rejection 63.0%, known recognition 83.1%,
  high-confidence error 16.2%): high-confidence error strictly
  below 16.2% **and** known recognition not below 83.1% **and**
  rejection not below 63.0%, all on the same frozen split, seed
  recorded. Any arm trading recognition for error rate (as the
  density head did: 14.5% at 74.8%) fails by construction.
- Measurement slice (0/75 unseen-class) stays a separate
  open-set block, never pooled into closed-set metrics.
- Detector-stratified reporting (H1/L1 separately) is mandatory;
  a pooled improvement hiding an H1 regression fails.

Not run: the disjoint calibration split does not exist yet for
the same reason as section 1 (consensus material exhausted), and
fitting calibration on already-measured material would break the
validation discipline. Missing: fresh consensus material or a
pre-registered split carved from future releases.

## 3. HTML sample cards: version stamp added

The eye-check HTML cards carried no version identifier. Fixed:
`exp/stamp_sample_html.py` inserts a machine-readable stamp
(release tag, source commit, model name, generation date) into
sample-pack HTML, idempotently. The three existing local packs
were stamped with `archive-2026-12-27` / main `d991755b` /
`model-O4-v9.pt`. Cards generated from now on must carry the
stamp; unstamped cards are not citable.

## 4. Failed gates, unchanged

Unknown rejection 63.0%, high-confidence error 16.2% against the
95% / 90% / at most 2% gate: far from met. 41/63 internal
bookkeeping, 0 proven subpopulations, no blind-test material,
o3-v5 kept remains MISSING_SOURCE.

# Changelog

All notable changes to this project are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and
this project adheres to [Semantic Versioning](https://semver.org/)
with an `-experimental` suffix while the system is not finished.

## [Unreleased]

### Added
- Channel lexicon descriptive reference layer on the web atlas:
  frozen extract `web/channel-lexicon.json`
  (frozen-2026-12-28), mandatory not-diagnostic-evidence label,
  channel-family hints (lines mains/magnetic, Scattered_Light
  seismic/mirror-motion, No_Glitch detector-state/noise-level),
  annotation export fields `lexicon_ref`,
  `channel_family_hint`, `diagnostic_status: unverified_no_aux`.
  No live wiki dependency in CI.

### Fixed
- Web atlas classifier gates: blind-test locked slices
  (`selected_gallery`, `measurement_open_set`) are excluded from
  free labelling in the instant classifier; annotation export now
  carries `gps_time`, `gps_reason_code`,
  `source_manifest_digest` and `release_tag` beside
  `verified=false`. Pages decision sheet closed with preview-image
  licence explicit N/A (105/105), public image hosting prohibited
  until licence clarification, Pages not enabled.

### Added
- Web atlas interface round on `feat/web-atlas-v2`: visible stop
  banner (no auxiliary-channel/GPS binding, physical
  identification stops), extended filters (epoch, disputed,
  GPS N/A, licence N/A, blind-test locked, Q range) with reset,
  blind-locked instant classifier view (labels hidden until
  annotation, `annotator_id`, `verified=false`, JSONL export),
  model vs human vs previous-run comparison with live coverage
  counter and disputed-28 note, honest access section (static
  page has no server-side authentication; real owner
  login/registration needs a separate auth/backend layer, no
  fake protection claimed), and `web/PAGES_DECISION.md`
  (Pages not enabled pending licence clarification). Published
  archive and recorded numbers untouched.

### Added
- Web atlas GPS/licence round on `feat/web-atlas-v2`: Q value
  recovered for all 105 cards from Panoptes subject metadata
  (committed snapshot `web/panoptes-provenance.json`, verified
  per card against event_id, date and detector). GPS time was
  searched in the same metadata and in the Zenodo
  volunteer-classifications fields (10.5281/zenodo.13904422);
  neither carries GPS time and no public O4 GPS catalogue keyed
  by gravityspy_id was found, so `gps_time` stays explicit
  `N/A` (`missing_in_source`) on 105/105 cards. Licence
  clarified and separated: classifications dataset
  CC BY-NC-ND 4.0, updated training set CC BY 4.0, neither
  asserted for the Panoptes preview images (no licence field in
  subject metadata), so `licence` stays `N/A` with
  `licence_note`. `SHA256SUMS` verified to cover the JSONL
  manifest and all card images without listing itself; export
  hashes are checked in CI tests. GitHub Pages stays off.
  Published archive and recorded numbers untouched.

### Added
- Web atlas provenance round on `feat/web-atlas-v2`: manifest
  calendar date (`event_date`) and stage recovered for all 105
  cards from the o4-v9/o4-masodlagos stage manifests; GPS time,
  Q value, frequency scale and licence remain explicit `N/A`
  with per-field reason codes (`missing_in_source`,
  `not_recorded_at_export`, `schema_gap`) because the manifests
  do not record them. New `web/gallery-manifest.jsonl` and
  `web/SHA256SUMS` (exports + 105 card images); Cite/Archive
  block carries atlas version/commit and CI status. GitHub
  Pages stays off pending licence clarification. Published
  archive and recorded numbers untouched.

### Added
- Web atlas v2 first round on `feat/web-atlas-v2` (`web/`): card
  metadata schema with explicit `N/A` for missing metadata,
  `gallery-index.json` (105 cards from the stamped eye-check
  packs), dependency-free filterable static page with separate
  slice badges and a Cite/Archive block, validator and CI tests
  (`tests/test_web_atlas.py`). Published archive and recorded
  numbers untouched; open limitations stay visible on the page.

### Added
- `tests/test_golden_inference.py` + `tests/golden_inference.json`:
  golden-inference regression test (4 fixed spectrograms, top-1/
  top-3/logit tolerance, verified restore, fixed seed); skips
  honestly in CI without torch, passes locally with torch.
- `audit_log/2026-12-27-golden-random-ablation-plan.md`: random
  unfiltered calibration sample (40 events, seed 20261229, 39/40,
  confidence distribution; already-measured material, not a blind
  test), exact class-list consistency check (measurement 0/75 is
  unseen-class open-set), and a controlled OOD-head ablation
  protocol (planned, not run).
- `docs/DISSERTATION_BLOCKS.md`: fixed reporting blocks —
  measurement 0/75 under out-of-scope/unseen classes (open-set),
  the 45-event pack as selected error and uncertainty gallery
  (not representative).
- Score and manifest archive published as GitHub Release
  `archive-2026-12-27`
  (https://github.com/kerepeczki-zsolt/GGWB-Cartographer/releases/tag/archive-2026-12-27):
  `ggwb-release-archive-2026-12-27.zip`, 24,174,122 bytes, SHA-256
  `34fb7ce68588621bf13b642bf84bfb723433a293b958dafa4b56551d9b810f30`,
  matching the hash-identified inventory. Recorded in
  `audit_log/2026-12-27-release-archive-published.md`; README (EN/HU)
  and `docs/REPRODUCIBILITY.md` updated. Reproducibility of the
  reported 63.0% / 16.2% numbers, not a blind test.
- `tests/test_manifest_integrity.py`: CI test that the committed
  o4-v8/o4-v9/o4-masodlagos manifests stay byte-identical to the
  hash-identified inventory and that kept split overlaps recomputed
  from the repository alone stay zero (36 tests total; stale test
  counts corrected).
- `audit_log/2026-12-27-manifest-ci-and-uncertain-sample.md` and a
  45-event uncertain/error eye-check sample (all o4-v9 test and
  secondary errors, lowest-confidence correct cases, and an
  unseen-class measurement slice; 15/45 in the targeted sample, not
  a blind test). Commit-splitting note added to the previous audit
  entry (413 size limit, 3 commits, 4 approval windows).
### Added
- Stage manifests committed for o4-v8, o4-v9 and o4-masodlagos
  (`dataset_manifest.json`, `cache_meta.json`, byte-identical to the
  hash-identified inventory), so kept-overlap checks rerun from the
  repository alone; o3-v5 manifests remain in the release archive
  package (size limit), kept overlap still `MISSING_SOURCE`.
- `audit_log/2026-12-27-manifests-archive-sample.md`: release archive
  package record (22 items, digest-verified, built locally, not
  published) and a 20-event eye-check sample from the already-measured
  o4-v9 test split (20/20 in sample; not a blind test, not a
  performance measurement).
### Added
- `audit_log/2026-12-27-score-and-manifest-archive.json`:
  hash-identified inventory (byte length, SHA-256, schema version)
  of the open-set score inputs behind 63.0% / 16.2% and of every
  stage manifest, for a release archive built outside this
  repository; `audit_log/2026-12-27-manifest-cross-check.json`:
  kept split overlaps recomputed from local manifests — o4-v8,
  o4-v9 and o4-masodlagos kept overlap 0 (o4-v8 supersedes its
  earlier `MISSING_SOURCE`), o3-v5 kept remains `MISSING_SOURCE`
  because its exclusion list was never recorded.
- Tensor shape/dtype and exact class-order verification in
  `models/restore_models.py` via inert pickle-opcode stack
  simulation (nothing unpickled or executed); expected shapes and
  dtypes recorded in `models/manifest.json`. mean/std numeric
  values remain unverified.
- `audit_log/2026-12-27-archive-and-cross-check.md`.
- `training/open_set/`: the actual 2026-12-20 open-set evaluation
  code, pre-registered protocol and result summary behind the
  63.0% / 83.1% / 16.2% adaptive result, with exact definitions.
  The input score material is not in this repository, so the
  numbers are auditable but not repository-reproducible today;
  the front page says so next to the claim.
- Checkpoint metadata verification in `models/restore_models.py`
  (top-level/state_dict keys, classes, run/stage/seed/provenance
  from `expected_metadata` in `models/manifest.json`, scanned
  read-only without unpickling), with
  `tests/test_restore_models.py`. Unrecorded fields (mean/std
  values; o3-v5 run/stage/seed) are null and reported unverified.
- `training/README.md`: mandatory per-stage event-manifest,
  overlap-record and checkpoint-record rule.
- `audit_log/2026-12-27-p2-open-set-and-metadata.md`.

### Changed
- `training/o4-v9/train_evaluate.py`: placeholder `sys.path.insert`
  removed; kept ID/hash overlap between every pair of kept splits
  is now recomputed from the manifest and hash cache before
  training, exiting non-zero on any overlap or missing hash
  source. Training logic and numbers unchanged.
- Test count 27 to 30.

### Changed
- Technosignature templates separated from the detector classifier:
  `ggwb/technosignature.py` moved to `speculative/technosignature.py`
  with `speculative/README.md` stating plainly that it is a
  speculative thought experiment, not detector science, not counted
  in the status tables and not evidence. Front-page and methodology
  descriptions no longer list it as part of the core; one reference
  line remains. Historical development-log entries unchanged.
- Test count corrected to 27 and `tests/test_audit_leakage.py` added
  to the pytest `testpaths`, so CI actually runs the leakage-audit
  tests.

### Added
- `audit_log/2026-12-27-legacy-npy-manifest.json`: manifest and
  removal plan for the 2,200 uniform-size legacy `.npy` arrays
  (remove from the main branch into a release archive, not a final
  deletion). Status: manifest recorded, removal pending; the files
  still sit at their original paths. See `docs/LEGACY.md`.
- `audit_log/2026-12-27-p1-blind-test-protocol.md`: frozen blind-test
  protocol for the o4-v9 candidate. The test is **not run**: no
  untouched human-consensus material disjoint from earlier stages
  was available, and no old test set is relabelled as blind.

### Removed
- Invalid root artefacts `H1_config_hash.txt` (not a valid SHA-256
  digest), `final_scan_report.txt` (corrupted encoding, pre-protocol
  report) and `L1_environment.json` (placeholder `"3.x"`), recorded in
  `audit_log/2026-12-27-p0-cleanup.md`; they remain in git history.

### Changed
- `configs/default.yaml`: hard-coded absolute Windows path replaced
  with relative paths; repository root documented as the assumed
  working directory.
- Power_Line status row synchronised with the o4-v9 stage (83 new
  events; test n=13, 12/13 correct; secondary 37/43; still no level,
  small sample) in both READMEs and status tables. The dated
  2026-12-18 summary (18/23, 21/48) is marked superseded. Standing
  unchanged: 41/63.

### Added
- `training/audit_leakage.py`: unified leakage audit reporting kept
  hash-based and ID-based overlaps separately; a missing source list
  is `null` / `MISSING_SOURCE`, never 0; non-zero exit on any kept
  overlap. Tests in `tests/test_audit_leakage.py`.
- `audit_log/2026-12-27-p0-leakage-status.json`: per-stage audit
  status (o4-v9 and o4-masodlagos `kept_* = 0` proven; o3-v5 and
  o4-v8 `MISSING_SOURCE`).
- `audit_log/2026-12-27-p0-cleanup.md`: P0 cleanup record.

### Changed
- Repository documentation audit against established gravitational-wave
  software repositories (PyCBC, pygwb, GWpy, Gravity Spy): installation
  and quickstart, explicit in-repository / not-in-repository scope,
  legacy-material warning, roadmap, acknowledgements and citation.
- Removed internal working-note sentences from the development log and
  status table; data provenance is now stated neutrally with attribution.
- Fixed the reproducibility test command and package metadata
  (SciPy dependency, version synchronisation).

### Added
- `archive/legacy-experiments/` catalogue (English and Hungarian)
  separating historical exploratory material from the maintained
  system; physical relocation of the legacy files is still pending.
- `CODE_OF_CONDUCT.md`, `SECURITY.md`, `docs/ROADMAP.md`,
  `docs/LEGACY.md`, `examples/quickstart.py`, issue and pull-request
  templates, CI/license/Python badges.

## [0.3.0-experimental] - 2026-12-25

### Added
- Bilingual (English/Hungarian) README with full main-type and
  subpopulation status tables, measurement protocol and failures.
- `ggwb/` signal-processing core with 15 automated tests; CI green on
  Python 3.11 and 3.12.
- Training-spectrogram provenance: `DATA.md` / `DATA.hu.md`, SHA-256
  manifest in `data/`, canonical Zenodo source (DOI 10.5281/zenodo.1476551).
- Methodology, status, references and reproducibility documents;
  development log including failed experiments.
- MIT license, `CITATION.cff`, `CONTRIBUTING.md`.

### Known limitations
- Experimental system: 41/63 active classes passing (main 19/23:
  8 proven, 11 experimental; subpopulations 22/40, all experimental).
- Unknown rejection 63.0% against a 95% gate (not met); known
  recognition 83.1%; high-confidence error 16.2% (gate at most 2%).
- No stochastic-background search, no live LIGO connection, trained
  model weights and web interface not included.

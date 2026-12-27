# Changelog

All notable changes to this project are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and
this project adheres to [Semantic Versioning](https://semver.org/)
with an `-experimental` suffix while the system is not finished.

## [Unreleased]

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

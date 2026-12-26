# Legacy experiments archive

This directory is the single catalogue for material from the first,
exploratory development phase of GGWB-Cartographer. It is historical
material only and is **not part of the current system**.

> **Physical relocation status:** the legacy files listed below still
> remain at their original repository paths. This archive directory
> currently provides the authoritative catalogue and warning; it does
> not yet contain copies of those files. Do not treat the original
> paths as maintained code or current evidence.

## Legacy material catalogued here

- Root-level exploratory scripts, including `master_audit.py`,
  `deep_hunter.py`, `live_sentinel.py`, `injector.py`, `q_scan.py`,
  `path_fix_audit_v19.py`, `TOTAL_SYSTEM_AUDIT_v26.py` and similar
  audit, scan, sentinel, injector, reporter and visualiser scripts.
- Exploratory code in `scripts/`, `audits/`, `pipeline/` and
  `framework/`.
- Non-automated exploratory files in `tests/`: `blind_test.py`,
  `injection_test.py` and `total_blind_test.py`. These are not part of
  the 15 automated tests run by CI.
- `LIGO_Gold_Standard/` and `LIGO_VALIDATED_DATA/`: 2,200 `.npy`
  arrays from early simulation and validation experiments. Despite
  their directory names, these arrays are **not official LIGO data**,
  are not a validated gold standard, and are not evidence for any
  current result.
- Early report artefacts, including `L1_FINAL_REPORT.md`, `L1_*.json`,
  `GGWB_Anomaly_Report.csv`, `final_scan_report.txt`,
  `hiteles_jegyzokonyv_22.csv`, `v12_deep_model.pth` and `logs/*.png`.

## Why this material is separated

- Some files contain hard-coded local paths from the original
  development machine.
- Some data are synthetic or simulated and use superseded, inflated
  naming.
- Claims and numbers in these files predate the current measurement
  protocol and gates and must not be cited as current results.
- The material is not covered by the automated tests or CI and may not
  run as-is.

## Current system

The maintained code is `ggwb/`, with automated tests in
`tests/test_*.py`. Current status remains experimental: 41/63 active
classes passing (main types 19/23; subpopulations 22/40), known
recognition 83.1%, unknown rejection 63.0%, and high-confidence error
16.2%. The unknown-rejection gate is not met.

See [../../docs/LEGACY.md](../../docs/LEGACY.md) and the repository
[README](../../README.md).

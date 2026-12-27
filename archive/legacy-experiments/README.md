# Legacy experiments archive

This directory is the single catalogue for material from the first,
exploratory development phase of GGWB-Cartographer. It is historical
material only and is **not part of the current system**.

> **Physical relocation status:** the 66 legacy text files listed below
> (root exploratory scripts, `scripts/`, `audits/`, `pipeline/`,
> `framework/`, the non-automated `tests/` files and early text reports)
> have been moved into this archive directory and removed from their
> original paths. The binary legacy artefacts — the 2,200 `.npy` arrays
> in `LIGO_Gold_Standard/` and `LIGO_VALIDATED_DATA/`,
> `v12_deep_model.pth` and `logs/*.png` — still remain at their
> original paths,
> because the repository upload path accepts UTF-8 text only and cannot
> move binary files in bulk. They are historical material only, not
> maintained code and not current evidence.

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
  `GGWB_Anomaly_Report.csv`, `final_scan_report.txt` (removed from the root 2026-12-27, see `audit_log/2026-12-27-p0-cleanup.md`),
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

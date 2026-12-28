# Legacy material / Régi anyag

This repository grew out of an exploratory first development phase.
Material from that phase is retained for provenance but is **not** part
of the current system.

## What is legacy

- Root-level exploratory scripts (for example `master_audit.py`,
  `deep_hunter.py`, `live_sentinel.py`, `injector.py`, `q_scan.py`,
  `path_fix_audit_v19.py`, `TOTAL_SYSTEM_AUDIT_v26.py` and similar
  `*_audit*.py` files).
- `scripts/`, `audits/`, `pipeline/`, `framework/` exploratory code,
  including `tests/blind_test.py`, `tests/injection_test.py` and
  `tests/total_blind_test.py` (not automated tests).
- `LIGO_Gold_Standard/` and `LIGO_VALIDATED_DATA/`: 2,200 `.npy` arrays
  from early simulation/validation experiments. Despite the directory
  names, these are **not** official LIGO data products, not a validated
  gold standard, and not evidence for any current result.
- Early report artefacts (`L1_FINAL_REPORT.md`, `L1_*.json`,
  `GGWB_Anomaly_Report.csv`, `final_scan_report.txt`,
  `hiteles_jegyzokonyv_22.csv`, `v12_deep_model.pth`, `logs/*.png`).

## Known problems in legacy material

- Hard-coded local file paths from the original development machine.
- Synthetic/simulated data presented with superseded, inflated naming.
- Claims and numbers that predate the current measurement protocol and
  gates; they must not be cited as results.
- Not covered by the automated tests or CI; may not run as-is.

## What is maintained

- `ggwb/` — signal-processing core (spectrogram parameters, diagnostics,
  unknown-rejection metrics, public-data clients).
- `speculative/` — technosignature template thought experiment,
  separated from the classifier on 2026-12-27; speculative, not
  detector science, not evidence (see `speculative/README.md`).
- `tests/test_*.py` — 36 automated tests, run in CI.
- `README.md` / `README.hu.md`, `DATA.md` / `DATA.hu.md`, `docs/` —
  current status, methodology, references and development log with
  honest numbers: 41/63 active classes passing, known recognition
  83.1%, unknown rejection 63.0% (95% gate not met), high-confidence
  error 16.2%.

The single catalogue for this material is
[`archive/legacy-experiments/`](../archive/legacy-experiments/README.md)
(Hungarian: [`README.hu.md`](../archive/legacy-experiments/README.hu.md)).
The 66 legacy text files have been physically moved into that archive
directory and removed from their original paths. The binary legacy
artefacts (2,200 `.npy` arrays, `v12_deep_model.pth`, `logs/*.png`)
still remain at their original paths because the upload path accepts
UTF-8 text only; this file together with the archive catalogue is
the authoritative warning for them. Three invalid root artefacts
(`H1_config_hash.txt`, `final_scan_report.txt`, `L1_environment.json`)
were removed from the root on 2026-12-27; see
`audit_log/2026-12-27-p0-cleanup.md`. They remain in the git history.

## Legacy .npy arrays: removal decision (2026-12-27)

Decision: the 2,200 uniform-size (32,896-byte) `.npy` arrays in
`LIGO_Gold_Standard/` and `LIGO_VALIDATED_DATA/` are to be removed
from the public main branch into a separate archive/release package —
not finally deleted, and preserved for the record. The manifest
(per-directory and per-class counts, sizes, origin, reason, git
reference) is `audit_log/2026-12-27-legacy-npy-manifest.json`.

Status (2026-12-28): the single archive package is built and
verified — `ggwb-legacy-archive-2026-12-28.zip`, 78,478,805 bytes,
SHA-256 `5bd75a4515f8500a0af857715fe26a8c166f4ee9dad3fc92807288ba700527e9`, containing all 2,200 `.npy` arrays plus
`v12_deep_model.pth` and `logs/*.png` (2,203 files), a
`README-LEGACY-NOT-USED.md` stating origin and why the material is
not used, and `MANIFEST.json` with per-file SHA-256 checksums
(2,203/2,203 verified after packing). Record:
`audit_log/2026-12-28-legacy-archive-package.md`. The speculative
technosignature material is not in the package; it stays separate in
`speculative/` with its own labelling.

Removal from the main branch is still pending, honestly: the package
must first be published as a release asset (the 78 MB binary cannot
travel through the UTF-8 text upload path), and physical removal
needs a single local git commit by the repository owner, because the
available upload path deletes only one file at a time
(2,203 separate commits), which is not acceptable. No history rewrite is planned;
the files remain in git history either way. Until that commit lands,
treat this section and the manifest as the authoritative warning:
these arrays are historical material only, not used anywhere.

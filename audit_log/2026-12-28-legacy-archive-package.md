# Legacy archive package (2026-12-28)

Decision: the old, unused binary artefacts of the first development
phase belong in one labelled archive file, marked with where they came
from and that they are no longer used — not scattered through the
repository tree, and not finally deleted without a trace.

## Package

- File: `ggwb-legacy-archive-2026-12-28.zip`
- Size: 78,478,805 bytes
- SHA-256: `5bd75a4515f8500a0af857715fe26a8c166f4ee9dad3fc92807288ba700527e9`
- Contents: 2,203 files, 81,942,371 bytes uncompressed
  - `LIGO_Gold_Standard/*.npy` — 1,100 arrays
  - `LIGO_VALIDATED_DATA/*.npy` — 1,100 arrays
  - `v12_deep_model.pth` — superseded v12 deep model
  - `logs/*.png` — 2 training-curve images of that model
  - `README-LEGACY-NOT-USED.md` — origin and not-used statement
  - `MANIFEST.json` — per-file path, size and SHA-256 checksum
- Verification after packing: archive integrity check passed and
  2,203/2,203 per-file SHA-256 checksums match the manifest.

## Origin, and why it is not used

First exploratory development phase: simulated/validation arrays and
the v12 deep model. Despite the historical directory names, the arrays
are not official LIGO data products, not a validated gold standard,
and not evidence for any current result. The material was superseded
by the maintained training stages with recorded manifests and leakage
checks; it is kept only to show where the project started. It is not
part of the current system and is not used for training, evaluation,
or any reported number. The 66 legacy text files already live in
`archive/legacy-experiments/`; the speculative technosignature
material is not in this package and stays separate in `speculative/`
with its own labelling.

## What is still pending (honest status)

The package is built and verified, but two steps remain before the
original files leave the main branch:

1. Publish the package as a release asset. The 78 MB binary cannot
   travel through the UTF-8 text upload path (16 MiB limit), so this
   is a repository-owner upload.
2. Remove the 2,203 original files in a single local git commit by
   the repository owner. The available upload path deletes only one file at a time
   (2,203 separate commits), which is not acceptable, and its
   snapshot push cannot express deletions at all.

No history rewrite is planned; the files remain in git history either
way. Until both steps land, the original files still sit at their
original paths, `docs/LEGACY.md` and this record are the authoritative
warning, and no reported number changes.

# Audit entry — stage manifests in repo, release archive package, eye-check sample (2026-12-27)

## Stage manifests committed

`dataset_manifest.json` and `cache_meta.json` are now committed for
o4-v8, o4-v9 and o4-masodlagos under `training/<stage>/`, byte-identical
to the locally inventoried originals (SHA-256 matches
`audit_log/2026-12-27-score-and-manifest-archive.json`; no content
cleaning was needed — no absolute local paths or personal data were
present, only public Gravity Spy subject URLs). With
`leakage_checks.json` (excluded indices) already in the repository,
the kept-overlap cross-check for these stages can be rerun from the
repository alone.

o3-v5 `dataset_manifest.json` (6,869,177 bytes) and `cache_meta.json`
(7,984,343 bytes) exceed the ~2 MB per-file limit adopted for this
round and remain outside the repository, hash-identified in the
inventory and included in the release archive package below. o3-v5
kept overlap remains `MISSING_SOURCE` (exclusion list never recorded).

## Release archive package (built locally, not published)

A release archive package was built outside this repository from the
22 inventoried items:

- file: `ggwb-release-archive-2026-12-27.zip`
- bytes: 24,174,122
- SHA-256: `34fb7ce68588621bf13b642bf84bfb723433a293b958dafa4b56551d9b810f30`
- created: 2026-12-27, source commit
  `58975bf578865e92e7b25a334a665140a97b2f95`
- contents: the 22 inventory items under their inventory ids plus
  `CONTENTS.json` (path, bytes, SHA-256, schema version, role, stage)
- verification: every item's byte length and SHA-256 was checked
  against the inventory at build time; all 22 matched. Re-verify an
  extracted copy with the command recorded in `CONTENTS.json`.

The package is **not published**; publishing it (e.g. as a GitHub
Release) is the project owner's decision. Until it is reachable,
63.0% / 16.2% remains auditable but not reproducible from the
repository alone, and the o4-v8 kept = 0 claim rests on the now
committed o4-v8 manifest plus this archive for o3-v5 material.

## Eye-check sample pack (not a blind test)

20 events from the o4-v9 **test** split (held out from training, but
an already-measured split sharing 369 event ids with o4-v8; **not a
blind test**), class-stratified random sample (2 per present class
plus 3 random, seed 20261227), predicted with the restored
`model-O4-v9.pt` (verified restore, `weights_only=True` load with a
narrow numpy safe-globals allowlist for the mean/std arrays).

Result: **20/20 correct** in this small sample. That is an eye-check
for concrete hits/misses, not a performance measurement: the sample
is tiny, the split was already measured, and the full test result
stands in `training/o4-v9/test-result.json`. The sample pack with
spectrogram images is kept outside the repository; per-event ids,
true/predicted labels and confidences are reproducible from the
committed o4-v9 manifest, the recorded seed and the restored model.

## Unchanged gates

Open-set rejection 63.0%, high-confidence error 16.2% against the
95% / at most 2% gate: unchanged, gate far from met, no level
claimed. 41/63 remains internal bookkeeping; 0 proven subpopulations;
no untouched blind-test material exists yet.

## Commit splitting note (size limit)

The three commits above (`fe61baa`, `8a74147`, `c71aa3a`) were split
by stage because the first single bundled push was rejected with a
413 (request too large) error: the three stage manifests together
exceeded the upload request size limit. Four approval windows were
used in total (one rejected attempt, three successful pushes). The
split was a transport constraint, not a content change: each stage
manifest is byte-identical to the hash-identified inventory, as the
manifest-integrity test now verifies in CI.

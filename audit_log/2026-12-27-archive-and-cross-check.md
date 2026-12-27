# Audit entry — hash-identified archive inventory, manifest cross-check, tensor metadata (2026-12-27)

## Score and manifest archive inventory

`audit_log/2026-12-27-score-and-manifest-archive.json` inventories,
with byte length, SHA-256 and schema version, the input material
behind the open-set 63.0% / 16.2% result and every training-stage
manifest:

- score inputs: `pontszam-anyag.json` / `.npz`, the LOCO round
  manifest and spectrogram cache (event order verified identical to
  the score material's 1,490 ids), the upstream base-model artefact
  (pickle; hashed only, never loaded for this inventory), and the
  recorded result file;
- per stage (o3-v5, o4-v8, o4-v9, o4-masodlagos):
  `dataset_manifest.json`, `cache_meta.json`, `leakage_checks.json`,
  `test-result.json`.

All 22 inventoried items were present locally at inventory time.
Large artefacts are not committed here; the release archive is built
outside this repository, and an archived file is the inventoried
file iff byte length and SHA-256 match the inventory. Until that
archive exists and is reachable, 63.0% / 16.2% remains auditable
but not reproducible from the repository alone. Gate (95% / 90% /
at most 2%) remains far from met; no level is claimed.

## Manifest cross-check: o4-v8 kept overlap now recomputed

`audit_log/2026-12-27-manifest-cross-check.json` recomputes kept
split intersections (gravityspy_id and image SHA-256, all views)
from the local stage manifests after removing the recorded
`excluded_indices`:

- **o4-v8: kept overlap 0** between every pair of kept splits
  (train 1,742 / validation 372 / test 369). The stage manifest and
  exclusion list exist locally even though they were not in this
  repository, so the earlier `MISSING_SOURCE` for o4-v8 kept
  overlap is superseded by a recomputed zero. Raw (pre-exclusion)
  hash overlaps were train|validation 4, test|train 4.
- **o4-v9: kept overlap 0** between every pair, secondary included
  (train 1,800 / validation 384 / test 382 / secondary 43),
  confirming the recorded values. The o4-v9 test split shares 369
  event ids with the o4-v8 kept union: it is a reused test, not a
  blind test, exactly as previously reported.
- **o4-masodlagos: kept overlap 0** between every pair, measurement
  and secondary included.
- **o3-v5: kept overlap remains `MISSING_SOURCE`.** The manifest
  exists locally and its raw hash overlaps recompute exactly to the
  recorded values (train|validation 324, test|train 276,
  test|validation 104; id overlaps 0), which validates the
  hash-to-event alignment, but the exclusion list itself was never
  recorded (only counts by split: train 496, validation 117,
  test 104), so no kept zero is claimed.

## Tensor shape/dtype and class-order verification

`models/restore_models.py` now reconstructs the checkpoint's inert
structure from the pickle opcode stream (stack simulation with
placeholders; nothing is unpickled or executed) and verifies, in
addition to keys and scalars: the class list in exact order, and
the shape and dtype of every state_dict tensor plus mean/std
(24 tensors per model), against `expected_metadata.tensors` in
`models/manifest.json`. The expected shapes/dtypes were observed by
the same inert scan of the recorded checkpoints, so this is an
integrity check against future corruption, not an independent
architecture specification. mean/std numeric values remain
unrecorded and are reported unverified; their shape ([1, 12, 1, 1])
and dtype (float32) are now verified. Tested on synthetic
checkpoints including a hand-built tensor-rebuild stream
(`tests/test_restore_models.py`).

# P2 audit entry — open-set provenance, kept-overlap recomputation, checkpoint metadata (2026-12-27)

## Open-set numbers 63.0% / 16.2%: code found, inputs not in repo

The directing adaptive result (rejection 611/970 = 63.0%, known
recognition 6792/8170 = 83.1%, high-confidence accepted unknowns
157/970 = 16.2%) comes from the 2026-12-20 conformal-threshold
round, wide G1 sibling guard, empirical threshold (control arm).
The actual evaluation code, the pre-registered protocol and the
recorded result summary are now committed under
`training/open_set/` with exact definitions (unknown = held-out
class in leave-one-class-out rounds; acceptance = meta-model score
at least the per-predicted-class validation threshold; high
confidence = base-model maximum class probability at least 0.90).

Reproducibility verdict: **auditable, not repository-reproducible.**
The input score material and LOCO round material are large
generated artefacts not committed here, so the numbers cannot be
recomputed from this repository alone today. The front page now
says this next to the claim. Gate (95% / 90% / at most 2%) remains
far from met; no level is claimed. The conformal arm
(62.9% / 83.1% / 16.4%) was rejected by the pre-registered decision
rule and stays rejected.

## o4-v9 kept overlap: now recomputed in code

`training/o4-v9/train_evaluate.py` no longer relies only on
asserting two fields of `leakage_checks.json`. After exclusions it
recomputes event-ID (gravityspy_id) and image-hash intersections
between every pair of kept splits (train/validation/test/secondary)
from `dataset_manifest.json` + `cache_meta.json`, prints them, and
exits non-zero on any non-zero overlap or a missing hash source
(`MISSING_SOURCE`). The placeholder `sys.path.insert` was removed.
Training logic, seeds and numbers are unchanged; the script still
refuses to overwrite an existing `test-result.json`.

## Checkpoint metadata verification

`models/restore_models.py` now verifies, beyond SHA-256 and byte
length, the expected checkpoint metadata recorded in
`models/manifest.json` (`expected_metadata`): top-level keys,
state_dict keys, class list, run/stage/seed/provenance. The check
scans the checkpoint's pickle opcode stream with `pickletools`
(read-only, nothing is unpickled or executed). The manifest path is
resolved as recorded; a path pointing into another subdirectory
fails loudly instead of being reduced to a bare filename.

Honest limits: expected values were taken from the stage
training code (checkpoint-save fields) and `test-result.json`
(chosen seed 20261218 for o4-v9, 20261216 for the secondary model).
mean/std numeric values are recorded nowhere outside the
checkpoints, so they are null in the manifest and reported as
unverified; only the keys' presence is checked. The o3-v5 models
record no run/stage/seed/provenance in their checkpoints, so those
fields are null and unverified for them. Verification was tested
on synthetic checkpoints (`tests/test_restore_models.py`); the
restored real checkpoints were not loaded or executed for this
entry.

## Stage-manifest rule

`training/README.md` now makes the per-stage event manifest
(ID/GPS, label, detector, era, split, image SHA-256, label
provenance), the rendering-level overlap record, and the
checkpoint metadata record mandatory for every future stage.

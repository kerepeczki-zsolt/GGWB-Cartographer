# Training stages — mandatory manifest rule

Every training/evaluation stage in this directory must archive its
event manifest with the stage, so leakage and disjointness claims
can be proven from the repository alone. A stage without a manifest
is recorded as `MISSING_SOURCE` in the audit log, never as zero
overlap.

## Required manifest content

One row per event, committed as `training/<stage>/dataset_manifest.json`
(or an equivalent CSV/JSON with the same fields):

- `gravityspy_id` and/or GPS time — the event identity;
- `label`, `ifo` (detector), `era` (observing run);
- `split`: train / validation / test / secondary / quarantine;
- image SHA-256 for every rendered view of the event;
- provenance of the label (human consensus with classification
  count and majority, machine pseudo-label, weak majority, expert
  collection) — mixed provenance must be separable per event.

## Required overlap record

For every run, `leakage_checks.json` (or the audit output) must
record, computed from the manifest itself:

- kept overlap between every pair of splits, separately by event
  ID/GPS and by image hash;
- kept overlap against every earlier stage and quarantine set,
  separately by event ID/GPS and by image hash;
- rendering-level overlap: the same underlying event rendered with
  a different crop, duration or colour map counts as overlap, even
  when the image hashes differ — ID/GPS identity decides;
- excluded events: count, identifiers, and the reason per group;
- post-exclusion `kept_*` values, which must be 0 for the run to
  count as leakage-checked. A missing source list is
  `MISSING_SOURCE` with null kept values and blocks proof claims.

`training/audit_leakage.py` computes these intersections and exits
non-zero on any non-zero kept overlap or missing source. The
evaluation script of a stage must recompute the kept intersections
from its own manifest before training (see
`training/o4-v9/train_evaluate.py`), not only read them from a JSON
file written by an earlier step.

## Checkpoint record

Every saved checkpoint records, in `models/manifest.json` under
`expected_metadata`: top-level keys, state_dict keys, class list,
run/stage/seed/provenance, and the mean/std normalisation values.
Unrecorded fields are null and are reported as unverified by
`models/restore_models.py`; they must not be presented as checked.

## Committed manifests (2026-12-27)

`dataset_manifest.json` and `cache_meta.json` are committed for
o4-v8, o4-v9 and o4-masodlagos (byte-identical to the hash-identified
inventory in `audit_log/2026-12-27-score-and-manifest-archive.json`),
so their kept-overlap checks rerun from this repository alone:
load the manifest events and `cache_meta.json` image hashes, drop the
`excluded_indices` from `leakage_checks.json`, and intersect kept
splits by `gravityspy_id` and image SHA-256 (see
`training/audit_leakage.py` and
`audit_log/2026-12-27-manifest-cross-check.json`). The o3-v5
manifests exceed the per-file size limit and live in the release
archive package instead (see
`audit_log/2026-12-27-manifests-archive-sample.md`); o3-v5 kept
overlap remains `MISSING_SOURCE`.

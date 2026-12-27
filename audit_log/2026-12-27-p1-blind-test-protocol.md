# P1 blind-test protocol for the o4-v9 candidate — frozen 2026-12-27

Status: **protocol frozen, test NOT run.** No untouched,
human-consensus labelled material disjoint from all earlier stages
was available on 2026-12-27, so no blind test is claimed. Reusing an
old test set and calling it blind would be a false claim; this file
exists so the test can be run honestly the moment suitable material
exists, with no parameter chosen after seeing the data.

## Why it cannot run yet (checked 2026-12-27)

- The o4-v9 test set (n=382) is not blind: 369 events were already
  measured in o4-v8 (`training/o4-v9/protokoll-9-szakasz.md`).
- The labelled sources used so far are exhausted for this purpose:
  Gravity Spy volunteer classifications O1–O3b (Zenodo 5911227),
  Gravity Spy O4 classifications (Zenodo 13904422, CC BY-NC-ND 4.0),
  and the official TrainingSet (Zenodo 1476551). Events drawn from
  them overlap the training/validation/test pools of stages
  o3-v5, o4-v8, o4-v9 and o4-masodlagos, or their labels are machine
  pseudo-labels / weak majority, which the measurement protocol
  forbids for proof.
- O4 measurements so far are overwhelmingly O4a (o4-v9 test:
  O4a n=381, O4b n=1). A genuinely new O4b (or later) consensus
  release is the missing input.
- Per-stage event manifests (`dataset_manifest.json` and similar)
  are referenced by the stage protocols but are not in this
  repository, so a disjointness proof against every earlier pool
  cannot be produced from the repository alone today. That is the
  same gap recorded as `MISSING_SOURCE` for o3-v5/o4-v8 in
  `audit_log/2026-12-27-p0-leakage-status.json`.

## Frozen protocol (no changes after data arrives without a dated amendment)

1. **Candidate:** o4-v9 weights exactly as restored by
   `models/restore_models.py` and verified against
   `models/manifest.json` (SHA-256 + byte length). No retraining,
   no threshold tuning, no seed selection on the blind set.
2. **Source:** a labelled release not used by any earlier stage,
   preferably O4b or later, H1 and L1 reported separately and
   jointly. An untouched O4a set is acceptable only as an interim
   step, with O4b reported in its own section, never merged away.
3. **Label condition:** human volunteer consensus only, at least
   5 classifications and at least 0.70 majority (the o4-v9 stage
   condition). No machine pseudo-labels, no weak-majority labels,
   no expert-collection labels as proof.
4. **Disjointness:** zero overlap with every earlier pool
   (train/validation/test of o3-v5, o4-v8, o4-v9, o4-masodlagos,
   and the stage-4/v3/stage-7 quarantine sets) by event ID/GPS
   **and** by image SHA-256, proven by `training/audit_leakage.py`
   with all `kept_* == 0`; the JSON output is saved under
   `audit_log/` before any prediction is computed. A missing
   source list is `MISSING_SOURCE`, never 0, and blocks the run.
5. **Sample size and claims:** a class supports a strong claim
   only with n >= 20–30 independent events and the gate applied to
   the Wilson 95% confidence-interval lower bound, not the point
   estimate. Classes with n < 20 are reported as small-sample /
   indicative with their exact Wilson interval and receive no
   proven/reliable label.
6. **Report:** per class n, TP/FP/FN, recognition with Wilson 95%
   interval; global false-positive rate over all non-class events
   **and** per-class/per-group control false-positive rates; the
   gate needs both. Detector (H1/L1) and era (O4a/O4b) breakdowns
   are mandatory sections, not footnotes. Overall accuracy alone
   is not a result.
7. **Reproducibility record:** exact command, seed, environment
   (Python and library versions), candidate weight SHA-256, audit
   JSON path, and commit SHA are recorded in the run report under
   `audit_log/`. Failed gates and excluded samples stay in the
   record.
8. **Unknown rejection is reported separately** and is not
   improved by this test: currently 63.0% rejection and 16.2%
   high-confidence error against the 95% / at most 2% gate — gate
   not met. A blind closed-set result must not be presented as
   open-set readiness.

## What is missing to run it

1. A new disjoint consensus-labelled release (O4b or later), or a
   documented untouched subset with provable disjointness.
2. The per-stage event manifests, committed or archived with
   hashes, so `audit_leakage.py` can prove `kept_* == 0` against
   every earlier pool instead of `MISSING_SOURCE`.
3. A frozen evaluation script entry point that takes the blind
   manifest and the restored o4-v9 weights and emits the section-6
   report without manual steps.

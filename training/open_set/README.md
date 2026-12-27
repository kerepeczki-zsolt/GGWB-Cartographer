# Open-set (unknown) rejection — code, definitions, provenance

Status: **gate not met.** Directing adaptive result: rejection
**611/970 = 63.0%**, known recognition **6792/8170 = 83.1%**,
high-confidence accepted unknowns **157/970 = 16.2%**, against the
gate rejection at least 95%, known recognition at least 90%,
high-confidence accepted unknowns at most 2%. No level is claimed.

## Where the numbers come from

The 63.0% / 83.1% / 16.2% result is the **wide G1 sibling guard with
empirical threshold** (control arm) of the 2026-12-20 conformal
threshold round. The actual evaluation code is committed here:

- `meres_konformalis_2026-12-20.py` — the original evaluation code
  (only the local input paths were made configurable via the
  `GGWB_SCORE_DIR` / `GGWB_LOCO_DIR` environment variables; the
  computation is unchanged).
- `protokoll-2026-12-20.md` — the protocol frozen before that run.
- `eredmeny-osszesito.json` — the recorded result summary of that
  run (per-round rows trimmed; arm totals unchanged).

Material: local leave-one-class-out (LOCO) adaptive material,
20 rounds, 970 unknown and 8,170 known test decisions. This is
**adaptive material, not an untouched test**; the numbers must not
be presented as blind-test performance.

## Definitions (exactly as computed in the code)

- **Unknown**: in each LOCO round, events of the held-out class,
  which the round's model never saw as a known class.
- **Acceptance score**: a meta-model score (T3 chain: physical base
  model + Meta5 features + profile deviation + strict meta-training
  + gradient boosting). An event is **accepted** when its score is
  at least the acceptance threshold for its predicted class;
  otherwise it is **rejected**.
- **Threshold**: per predicted class, from validation known scores
  only. Empirical arm: the validation quantile at the nominal
  acceptance level (primary point 95%), with nominal level, risky
  classes and delta chosen on inner rounds only. Classes with fewer
  than 20 validation cases use the global validation threshold.
  The conformal arm replaces the quantile rank with the
  finite-sample corrected rank `k = ceil((n+1)*alpha)`; it did not
  improve the result (62.9% / 83.1% / 16.4%) and was rejected.
- **Sibling guard (G1)**: an additional rejection rule for unknown
  events that are close siblings of a known class (pixel-mask based
  sibling definition in the code); G0 is the same evaluation with
  no guard, reported descriptively only.
- **Rejection rate** = rejected unknowns / all unknowns
  (611/970).
- **Known recognition** = known test events accepted **and**
  correctly classified / all known test events (6792/8170).
- **High-confidence accepted unknown** = unknown event accepted
  with base-model maximum class probability at least 0.90;
  rate over all unknowns (157/970).

## Reproducibility limit — read this before citing

The code is now auditable, but the result is **not reproducible
from this repository alone**: the input score material
(`pontszam-anyag.json` / `pontszam-anyag.npz`) and the LOCO round
material (`manifest.json`, `cache.uint8.npy`) are large generated
artefacts that are not committed here. They are now inventoried
with byte length, SHA-256 and schema version in
`audit_log/2026-12-27-score-and-manifest-archive.json`, so a release
archive built outside this repository can be verified by digest.
Until that archive exists and is reachable, 63.0% / 16.2% is a
recorded adaptive result with auditable code and definitions, not
a repository-reproducible measurement. The four targeted rounds of
2026-12-25 (narrower sibling guard, neighbour agreement, double
veto, leave-one-family-out counterexamples) were all worse or not
adopted; their code is not yet committed here either.

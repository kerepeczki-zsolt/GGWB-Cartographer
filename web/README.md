# Web atlas v2 (feat/web-atlas-v2)

Static, dependency-free diagnostic gallery. Open `index.html` from
disk (`file://`) or any static host; no external scripts, no
trackers, no build step at view time.

## Contents

- `card-schema.json` — mandatory card metadata schema. Missing
  metadata is the explicit string `N/A`; a missing key or empty
  string is a validation error (silent absence is forbidden).
- `gallery-manifest.jsonl` — one card per line with gap reason
  codes; `SHA256SUMS` — checksums of the exports (including the
  JSONL manifest, excluding itself) and all 105 card images.
- `panoptes-provenance.json` — snapshot of Panoptes subject
  metadata (panoptes_id, q_value, date, detector) for the 100
  unique card events, read from the public API on 2026-12-27 and
  verified against each card. It is the source of the per-card
  `q_value`.
- `gallery-index.json` — machine-readable index of 105 cards from
  the three stamped eye-check packs, with slice, class, confusion
  pair, detector, confidence band and correct/wrong per card.
- `index.html` — generated page: summary slices kept separate with
  honest badges, client-side filters (slice, class, confusion pair,
  detector, confidence band, result), Cite/Archive block, visible
  open limitations, missing-image/JSON fallback text.
- `build_atlas.py` — generator. `python3 web/build_atlas.py PACK_DIR [TRAINING_DIR]`
  rebuilds `gallery-index.json` and `index.html` from the stamped
  sample packs; it refuses packs whose version stamp does not match
  the frozen release.
- `validate_atlas.py` — schema, explicit-N/A and JSON/HTML version
  checks; also covered by `tests/test_web_atlas.py` in CI.

## Slices (never merged)

- Internal eye-check sample (20) and random calibration sample
  (40): already-measured material, **not a blind test**.
- Selected error and uncertainty gallery (30 of the 45-event pack):
  selected worst/uncertain cases, **not representative**.
- Measurement open-set cards (15 of 75): classes never seen in
  training, 0/75, reported separately.
- Summary blocks: closed-set performance and the
  `exp/ablation-ood` comparison, each with its scope badge.

## Honest limits

Card images are spectrogram-cache previews, not full-resolution
Q-transforms. Stage manifests record a calendar date per event
(recovered as `event_date` on all 105 cards). Q value was
recovered for all 105 cards from Panoptes subject metadata
(`panoptes-provenance.json`, verified per card). That metadata
carries no GPS/event time and no licence, and the Zenodo
volunteer-classifications fields (10.5281/zenodo.13904422) carry
no GPS time either, so GPS time stays explicit `N/A`
(`missing_in_source`) on all 105 cards; no public O4 GPS
catalogue keyed by gravityspy_id was found. Licence: the
volunteer-classifications dataset is CC BY-NC-ND 4.0 and the
updated training set (10.5281/zenodo.1476551) is CC BY 4.0, but
neither licence is asserted for the Panoptes preview images,
whose subject metadata has no licence field; licence therefore
stays `N/A` with the distinction recorded in `licence_note`.
GitHub Pages is not enabled; that is a separate decision after
licence clarification, so the atlas stays on this branch. Unknown rejection 63.0% and
high-confidence error 16.2% remain visible limitations; the gate
is not met. No untouched blind-test set exists yet. No torch CI
job (workflow files cannot be written through the connector).

## Release checklist

- [ ] Desktop view: filters, slice sections, Cite/Archive block.
- [ ] Mobile view: single-column grid, readable badges, focus ring.
- [ ] `file://` open: page works without a server; noscript text
      points to `gallery-index.json`.
- [ ] Contrast: correct/wrong not carried by colour alone (text
      label present).
- [ ] `python3 web/validate_atlas.py` passes; CI green.

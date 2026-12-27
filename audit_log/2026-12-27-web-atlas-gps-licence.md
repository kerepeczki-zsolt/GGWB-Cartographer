# Web atlas GPS and licence round (feat/web-atlas-v2)

Date: 2026-12-27. Published archive `archive-2026-12-27` and all
recorded numbers untouched. GitHub Pages not enabled.

## GPS time: searched, not found, stays N/A

- Panoptes subject metadata for all 100 unique card events was
  read from the public subjects API. Fields present: `date`,
  `q_value`, `Filename1`-`Filename4`, `subject_id`,
  `#ml_top_label`, `#ml_top_confidence`. No GPS/event time field
  on any subject (100/100 checked).
- Zenodo volunteer-classifications record
  10.5281/zenodo.13904422 fields (Classification_id, Subject_id,
  User_hash, Anonymous_user, Workflow, Workflow_version,
  Timestamp, Classification) carry no GPS time.
- Public GPS-keyed Gravity Spy releases cover O1-O3; no public
  O4 GPS catalogue keyed by gravityspy_id was found.
- Result: `gps_time` recovered on 0/105 cards, explicit `N/A`
  with `missing_in_source` on 105/105. `event_date` remains a
  calendar date, never presented as GPS time.

## Q value: recovered 105/105

The same Panoptes metadata carries `q_value` for every subject.
Snapshot committed as `web/panoptes-provenance.json`; each card
was verified: metadata `subject_id`, `date` and filename
detector match card `event_id`, `event_date` and `detector`
(105/105 cards, 100 unique events, measurement slice included).
`q_value` is now numeric on 105/105 cards and its gap code is
removed.

## Licence: clarified, separated, not asserted for previews

- Gravity Spy volunteer classifications, Zenodo
  10.5281/zenodo.13904422: CC BY-NC-ND 4.0 (record metadata
  checked 2026-12-27).
- Updated Gravity Spy training set, Zenodo
  10.5281/zenodo.1476551: CC BY 4.0 (record metadata checked
  2026-12-27). Different dataset; its licence is not transferred.
- Card preview images derive from Zooniverse Panoptes subjects;
  subject metadata has no licence field and no explicit licence
  for these preview images was found. `licence` therefore stays
  explicit `N/A` (`missing_in_source`) on 105/105 cards, with
  the distinction recorded per card in `licence_note`. No licence
  was guessed. GitHub Pages remains a separate decision.

## SHA256SUMS coverage

112 lines: 7 exports (gallery-index.json, gallery-index.csv,
gallery-manifest.jsonl, CITATION.bib, card-schema.json,
panoptes-provenance.json, index.html) + 105 card images. The
JSONL manifest is covered; SHA256SUMS does not list itself (no
circular reference). CI tests verify every export hash against
the committed file and the card digest set against the index.

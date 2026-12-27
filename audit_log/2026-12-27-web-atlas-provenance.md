# Web atlas provenance round (2026-12-27)

Branch: `feat/web-atlas-v2`, base commit
`52683aa4ff6ce568ee17a28d70b6493102ffafac`. Published archive
`archive-2026-12-27` and recorded numbers untouched. GitHub
Pages not enabled (separate decision, licence unclear).

## Manifest recovery

Stage manifests (`training/o4-v9/dataset_manifest.json`,
`training/o4-masodlagos/dataset_manifest.json`) were matched by
`gravityspy_id` to all 105 atlas cards (internal_sample 20,
internal_random 40, selected_gallery 30, measurement_open_set
15; measurement slice kept separate).

- Recovered: `event_date` (manifest calendar date) and
  `manifest_stage` on 105/105 cards.
- Not recovered, explicit `N/A` with reason code on 105/105:
  `gps_time=missing_in_source` (manifests hold a date, no GPS),
  `q_value=missing_in_source`,
  `frequency_scale=not_recorded_at_export`,
  `licence=missing_in_source` (preview licence not recorded;
  the Zenodo CC BY 4.0 training-set licence is not claimed for
  these previews).

No value was invented; `event_date` is not a GPS time.

## Exports

- `web/gallery-manifest.jsonl`: 105 lines, gap reason codes,
  CLI/checksum references in the index header.
- `web/SHA256SUMS`: 111 lines (6 export files + 105 card images).
- CSV gained `event_date`, `manifest_stage` and
  `provenance_gap_codes`; `CITATION.bib` unchanged in scope.

## CI

Base commit CI run 52134297454: success, Python 3.11 and 3.12.
Cite/Archive block now carries atlas version, atlas commit and
CI status. This round must re-verify CI on its own commit.

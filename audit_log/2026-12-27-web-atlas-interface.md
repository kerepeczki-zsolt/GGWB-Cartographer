# Web atlas interface round

Date: 2026-12-27. Branch: `feat/web-atlas-v2`. Published archive
and recorded numbers untouched. GitHub Pages not enabled
(`web/PAGES_DECISION.md`).

Added to the static, dependency-free atlas:
- Visible stop banner: without auxiliary-channel and GPS
  binding, physical identification stops; the atlas is a
  morphological pre-filter and provenance layer.
- Filters: slice, true/predicted class, confusion pair,
  detector, epoch, confidence band and range, result, disputed,
  GPS N/A, licence N/A, blind-test locked, Q range, event ID,
  with one-click reset.
- Instant Gravity Spy classifier view: card image and Q value
  with true/predicted labels hidden until annotation
  (blind-test lock, never merged with the 105-card blind set or
  the 13-item retest), label options including Uncertain and
  Mixed/70Hz-suspect with reason code, `annotator_id`,
  commit hash, `verified=false` default, JSONL export.
- Comparison view: model vs human vs previous run (blind 105,
  disputed 88, measurement 75, open-set directing numbers),
  live coverage counter (H1/L1, disputed, GPS/licence N/A,
  No_Glitch), disputed-note log.
- Access section, honest limit: a static page has no
  server-side authentication; owner login and username/code
  registration would be decoration, not protection. Real
  access control requires a separate auth/backend layer with
  audit-logged owner actions. No fake protection is claimed.
- Exports unchanged in form: gallery-index.json/csv,
  gallery-manifest.jsonl, CITATION.bib, SHA256SUMS with commit
  reference in the Cite/Archive block.

Tests: `tests/test_web_atlas.py` extended with stop-banner,
filter, classifier, comparison and Pages-decision gates.

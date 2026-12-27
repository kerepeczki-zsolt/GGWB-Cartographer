# Release archive published — 2026-12-27

The hash-identified score and manifest archive behind the reported
open-set numbers (unknown rejection 63.0%, known recognition 83.1%,
high-confidence error 16.2%) is now published as a GitHub Release,
so an external reviewer can download the inputs and verify them
against the digest inventory in this repository.

## Release

- Page: https://github.com/kerepeczki-zsolt/GGWB-Cartographer/releases/tag/archive-2026-12-27
- Tag: `archive-2026-12-27`
- Title: Score and manifest archive 2026-12-27
- Asset: `ggwb-release-archive-2026-12-27.zip`
- Asset size: 24,174,122 bytes
- Asset SHA-256 (as shown by GitHub, matching the local package and
  the inventory record):
  `34fb7ce68588621bf13b642bf84bfb723433a293b958dafa4b56551d9b810f30`
- Contents: the 22 items inventoried in
  `audit_log/2026-12-27-score-and-manifest-archive.json` (open-set
  score inputs and stage manifests, each with byte length, SHA-256
  and schema version), plus a contents record.
- Source commit of the archived material:
  `58975bf578865e92e7b25a334a665140a97b2f95`

## Verification

Download the asset from the release page, then:

```bash
sha256sum ggwb-release-archive-2026-12-27.zip
# expected:
# 34fb7ce68588621bf13b642bf84bfb723433a293b958dafa4b56551d9b810f30
unzip ggwb-release-archive-2026-12-27.zip
# then compare each extracted file against the byte length and
# SHA-256 recorded for it in
# audit_log/2026-12-27-score-and-manifest-archive.json
```

A file counts as identical to the inventoried input only if both
its byte length and its SHA-256 match the inventory entry.

## Honest scope

- What this closes: the reported 63.0% / 16.2% numbers are now
  reproducible from their inputs by an external reviewer, not only
  auditable from code and definitions. The o3-v5 manifests, too
  large for the repository tree, are available in this archive with
  recorded digests.
- What this does not close: there is still no untouched blind-test
  set. The o4-v9 test split shares 369 events with o4-v8 and is a
  reused test, not a blind test. The o3-v5 kept-overlap status
  remains `MISSING_SOURCE`; publishing its manifests does not
  reconstruct the unrecorded exclusion list. The unknown-rejection
  gate (95% rejection, at most 2% high-confidence error) remains
  far from met at 63.0% / 16.2%.

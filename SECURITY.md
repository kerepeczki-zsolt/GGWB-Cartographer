# Security Policy

## Supported versions

This is an experimental research system. Only the latest commit on the
`main` branch is supported; there are no maintained release branches.

## Reporting a vulnerability

Please report security issues privately through GitHub's private
vulnerability reporting ("Security" tab of this repository), or by
opening an issue that describes the problem without exploit details if
private reporting is unavailable. Do not include credentials, tokens, or
personal data in reports.

## Scope notes

- The maintained code (`ggwb/`, `tests/test_*.py`) processes synthetic or
  public data only and requires no account or network access for tests.
- Legacy exploratory scripts in the repository root and in `scripts/`,
  `audits/`, `pipeline/` and `framework/` are historical material, are
  not maintained, and should not be run against production systems or
  credentials. See `docs/LEGACY.md`.

# Data Availability Statement

The validated H1 dataset used for the 32,000 sample atlas is stated to be
sourced from the LIGO Open Science Center (GWOSC).

- **Primary Source:** https://gwosc.org/
- **Dataset:** O3/O4 Bulk Data (H1 / L1)
- **Validation Labels:** Gravity Spy

> **Reproducibility status (2026-12-12):** `scripts/run_full_h1_pipeline.py`
> currently exists only as a simulation stub: it prints the planned stages
> but does not load data, run glitch filtering, or generate an atlas. It must
> therefore not be cited as a working end-to-end reproduction entry point yet.
> Turning it into a real, one-command pipeline — with documented GWOSC
> download, Gravity Spy label matching, naming conventions, checksums and a
> frozen train/validation/blind-test split — is a roadmap item; see
> `ROADMAP.md`. The exact Gravity Spy label release and citation also still
> need to be verified and recorded here.

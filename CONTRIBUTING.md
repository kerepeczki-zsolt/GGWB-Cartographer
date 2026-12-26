# Contributing / Közreműködés

This is an **experimental research system** (41/63 classes passing, unknown
rejection 63.0% against a 95% gate — see docs/STATUS.md). Contributions are
welcome under the same honesty rules the project applies to itself.

## Rules
1. **No inflated claims.** Every performance number must state the sample,
   whether it was untouched (never used for training/tuning), and the gate it
   was measured against. A result on adaptive material is not proof.
2. **Certain labels only.** Train only on verified labels. Expert-collection
   labels are not consensus; machine pseudo-labels are never "proven".
3. **Gates before levels.** A class level (experimental/proven) is granted
   only after a pre-registered protocol on fresh untouched samples, all seeds.
4. **No alien-origin claims.** Technosignature templates report a percentage
   and uncertainty, never an origin conclusion.
5. **Tests required.** New code ships with unit tests; `pytest` must pass.

## Workflow
- Open an issue describing the change and the measurement protocol first.
- Keep pull requests small and single-purpose; include numbers before/after.
- Hungarian and English documentation are both maintained; update both when
  you change behaviour or status numbers.

## Code style
- Python 3.11+, standard library first; heavy dependencies (torch, gwpy) are
  optional extras, imported lazily.
- Public functions carry docstrings stating inputs, outputs and limits.

## Development setup

```bash
git clone https://github.com/kerepeczki-zsolt/GGWB-Cartographer.git
cd GGWB-Cartographer
python -m pip install -r requirements.txt
python -m pytest -q
python examples/quickstart.py
```

Maintained code is `ggwb/` with `tests/test_*.py`. Legacy exploratory
material (repository root scripts, `scripts/`, `audits/`, `pipeline/`,
`framework/`, simulated arrays) is historical only and is catalogued
in [`archive/legacy-experiments/`](archive/legacy-experiments/README.md);
see [docs/LEGACY.md](docs/LEGACY.md) before touching it. Physical
relocation into the archive directory is still pending. Please also read
the [Code of Conduct](CODE_OF_CONDUCT.md) and update
[CHANGELOG.md](CHANGELOG.md) for notable changes.

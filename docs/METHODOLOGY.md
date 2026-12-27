# Methodology

**Status: experimental.** 41/63 classes passing (main 19/23: 8 proven,
11 experimental; subpopulations 22/40, all experimental; proven
subpopulations 0). Known recognition 83.1%, unknown rejection 63.0%,
high-confidence accepted unknowns 16.2% (local adaptive material,
2026-12-25). Gate 95% / 90% / at most 2% is **not met**. No
stochastic-background (SGWB) search capability and no live LIGO connection
are claimed; classification is only the first stage.

## Goal
Per-detector, per-run classification of detector glitches, including
subpopulations, with diagnostics; eventually correlated unknown signals
and a stochastic background. The system develops from public labels; a
human checks unusual and uncertain cases rather than bulk-classifying.

## Data
- Gravity Spy / Zooniverse public labels and spectrograms (four windows:
  0.5/1/2/4 s). Training archive availability: see DATA.md.
- GWOSC public strain and the public auxiliary-channel subset
  (O3 H1 40 / L1 46; O4 H1 14 / L1 11). The full ~200,000 auxiliary
  channels per detector are not public and are not used or claimed.
- TrainingSet inventory: 31,868 real PNGs, 7,967 events x 4 windows,
  22 glitch types, strongly imbalanced; empty duplicates quarantined.

## Spectrograms
Official Gravity Spy method via GWpy Q-transform: 16384 Hz, 64 s block,
frange (10, 2048) Hz, qrange (4, 64), whitening, normalised energy
clim (0, 25.5), log2 frequency axis (`ggwb/spectrogram.py`).

## Labelling discipline
Train only on certain types. Every source is checked, including trusted
collections. Expert-collection labels are not consensus; machine
pseudo-labels are never proven labels. Evidence requires purity check,
deduplication, negative control and a passed gate.

## Levels and gates
- *Experimental*: passed a gate on limited or adaptive material.
- *Proven*: pre-registered protocol on fresh untouched samples, all seeds;
  target at least 500, preferably 1000 fresh test events per class where
  material exists. Small tests (100-382 events) are not final proof.
- Unknown rejection gate: 95% rejection, 90% known recognition, at most
  2% high-confidence accepted unknowns. Current: 63.0% / 83.1% / 16.2%.

## What was tried on unknown rejection (2026-12-25, none adopted)
Narrower sibling guard 59.8%; neighbour agreement 60.3%; dual veto
(physical distance + energy) 64.0% / 82.5% / 16.1%; training-side
leave-one-family-out counterexamples 55.3%. Auxiliary channels could not
be joined: local material is O1/O2-era, public auxiliary data is O3/O4,
0 common samples. Diagnosis: closed-set representation used for open-set
rejection; the durable fix is an open-set architecture, not thresholding.

## Diagnostics
Auxiliary-channel robust statistics (`ggwb/diagnostics.py`) and
engineering-log (aLOG) public search links.

The technosignature template thought experiment was separated from the
classifier on 2026-12-27 and lives in `speculative/`; it is not part
of the detector methodology or evidence chain. See
[../speculative/README.md](../speculative/README.md).

## Web interface
A HU/EN web system exists locally (data loading, time/frequency
view, whitening, spectrogram/Q, top-3 explanation, similarity, auxiliary
channels, correlated signal, GW template, log, export). It is **not**
included here: it is unfinished, Frame reading is unverified on real
samples, and Q/chirp views are approximate. Including it now would imply
a readiness it does not have; it will be added when verified.

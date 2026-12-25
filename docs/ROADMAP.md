# Roadmap / Útiterv

**Status: experimental.** 41/63 active classes passing (main 19/23:
8 proven, 11 experimental; subpopulations 22/40, all experimental;
proven subpopulations 0). Known recognition 83.1%, unknown rejection
63.0%, high-confidence error 16.2%. The 95% / 90% / at most 2% gate is
**not met**. No stochastic-background search and no live LIGO
connection are claimed.

## Near term (evidence before features)

1. **Unknown rejection.** Move from closed-set thresholding to an
   open-set architecture (prototype/margin training, dual
   reconstruction + energy gates, leave-one-family-out calibration),
   measured against the unchanged 95% / 90% / at most 2% gate.
   Four post-hoc variants tried on 2026-12-25 (59.8%, 60.3%, 64.0%,
   55.3% rejection) were not adopted; see README.
2. **Proven-level evidence.** Main types from experimental to proven on
   fresh untouched samples (target at least 500, preferably 1000 fresh
   tests per class where material exists), every seed, pre-registered
   protocol. Open blockers: Power_Line (0 untouched positives),
   violin_downconverted (detector transfer), virgo_420hz (n<50),
   fairy / emma_gnarly (0/0 untouched positives).
3. **Subpopulations.** First proven subpopulation (currently 0);
   definition decisions for boundary cases such as loud_50hz (46-50 Hz).

## Medium term

4. **Auxiliary channels on O3/O4-era material.** Public auxiliary data
   (O3 H1 40 / L1 46; O4 H1 14 / L1 11) do not overlap in time with the
   older local labelled material (0 common usable samples), so new
   O3/O4-era labelled material with GPS times is required before
   auxiliary-channel and engineering-log linkage can be measured.
5. **Package the model pipeline.** Training code, configuration and
   model weights released with versioned artefacts, seeds and
   environment specification, so results are reproducible end to end.
6. **Web interface.** Publish only after Frame reading is verified on
   real samples and the Q view is validated; until then it stays local.

## Long term (separate stages, not claimed)

7. Correlated unknown-signal search across detectors.
8. Stochastic-background search, only after a working, proven
   classifier; this is a distinct analysis stage (cf. pygwb), not a
   consequence of glitch classification.

## Non-goals

- No alien-origin claims for technosignature template matches.
- No official LIGO product status or endorsement.
- No level granted on adaptive or small-sample evidence alone.

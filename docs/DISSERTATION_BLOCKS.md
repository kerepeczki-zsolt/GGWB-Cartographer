# Dissertation reporting blocks / Disszertációs jelentési blokkok

Prepared reporting blocks so that each result is cited under the
scope it actually measured. Numbers are unchanged; only the
framing is fixed here.

## Out-of-scope / unseen classes (open-set)

**Hatókörön kívüli / nem látott osztályok (open-set).**

The o4-masodlagos measurement slice (75 events, 7 classes:
1080Lines, 1400Ripples, Air_Compressor, Light_Modulation,
Scratchy, Violin_Mode, Wandering_Line) contains no class that
appeared in o4-v9 training data (verified 2026-12-27 against the
committed manifests and the checkpoint class list; see
`audit_log/2026-12-27-golden-random-ablation-plan.md`). The o4-v9
model therefore scores **0/75** on this slice by construction: a
closed 23-class classifier cannot name a class it never saw, and
every event is forced into a known class.

Report this result only inside this open-set block, together with
the directing open-set numbers (unknown rejection 63.0%, known
recognition 83.1%, high-confidence error 16.2%, gate 95% / at most
2% far from met). Do not merge it into in-scope accuracy tables,
and do not cite it as an in-scope classification failure.

## Selected error and uncertainty gallery (not representative)

**Szelektált hiba- és bizonytalansági galéria (nem reprezentatív).**

The 45-event eye-check pack (all o4-v9 test and secondary errors,
lowest-confidence correct predictions, and a 15-event unseen-class
slice; 15/45 correct) is a deliberately boundary-selected gallery
for inspecting confusions, recorded in
`audit_log/2026-12-27-manifest-ci-and-uncertain-sample.md`. Cite it
only under this name. It is not a performance measurement, not a
blind test, and its 33.3% must never be quoted as system accuracy.

For a representative in-scope reference, cite instead the
full-split numbers (o4-v9 test 373/382, secondary 37/43) and the
random unfiltered calibration sample (39/40, seed 20261229;
`audit_log/2026-12-27-golden-random-ablation-plan.md`), each with
its already-measured, not-a-blind-test scope stated.

# EARTH-2319 — CALENDAR RULE PRELIMINARY RECHECK

**Date:** 2026-12-08  
**Model:** B — selective Solar System mirror  
**Status:** Diagnostic only; no calendar rule is approved or changed by this note.

## 1. Values compared

The current civil-calendar proposal is 396 common local days plus 63 intercalary days every 256 years:

`396 + 63/256 = 396.24609375 local days per mean calendar year`.

The corrected ten-body Year 1 integration report gives a preliminary fixed-inertial-reference-plane northward solar-longitude cycle estimate of:

`396.24784136 local days`.

The earlier isolated two-body Keplerian reference remains:

`396.24630654545456 local days`.

These three values describe different levels of model and must not be mixed:
- 396.24630655: isolated two-body sidereal orbital-period estimate.
- 396.24784136: preliminary interacting-system geometric solar-longitude return in a fixed inertial plane; convergence not yet demonstrated.
- 396.24609375: mean civil calendar under the proposed 63/256 intercalation rule.

## 2. Arithmetic comparison

Against the preliminary fixed-plane cycle:
- Difference = 0.00174761 local day per year.
- At 22 hours per local day, this is approximately 138.41 seconds per year.
- Linear accumulation over 256 years is approximately 9 hours, 50 minutes, 33 seconds.

Against the isolated two-body period:
- Difference = 0.00021279545 local day per year.
- At 22 hours per local day, this is approximately 16.85 seconds per year.
- Linear accumulation over 256 years is approximately 72 minutes.

The existing leap rule was therefore tuned closely to the isolated two-body reference, not to the preliminary interacting-system fixed-plane cycle.

## 3. Decision

**Do not change the leap rule yet.** The fixed-plane crossing estimate has not passed half-step convergence and is not a fully physical tropical year. The current 63/256 rule remains a provisional arithmetic candidate only.

## 4. Required next calculation

1. Repeat the corrected integration with half maximum step and tighter tolerances.
2. Define the seasonal reference convention explicitly. For the current simplified world model, a fixed vernal-equinox direction in the inertial reference plane may be adopted as a practical *model seasonal year*. If a physically evolving equinox is required, add a spin-axis precession model and state its torque assumptions.
3. Find successive northward solar-longitude crossings with dense-output root refinement.
4. Measure year-to-year variation over multiple model years, not only the first return.
5. Compare candidate integer leap cycles using accumulated seasonal error over a full cycle; do not assume 63/256 is optimal.
6. Select a calendar rule with an explicit accepted maximum drift and preserve the old rule in the history ledger.

## 5. Interpretation

This is a useful warning, not a failure of the world model. The calendar's civil structure can remain 396 days with intercalary days, but the placement/frequency of those days should be selected against the chosen seasonal-year definition. Month lengths do not need to be redesigned simply because the leap correction changes.

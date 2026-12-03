# GATE 2 — MODEL B ANALYTIC ARITHMETIC RECONCILIATION

**Audit date:** 2026-12-03  
**Model:** Model B — selective scaling  
**Status:** ANALYTIC ARITHMETIC RECONCILED; DYNAMICAL VALIDATION STILL OPEN  
**Canon status:** No creator-approved orbital change  
**Purpose:** Resolve conflicting two-body period, calendar-difference and diagnostic semi-major-axis values in the active Gate 2 records.

## 1. AUTHORITATIVE INPUTS FOR THIS CHECK

- SUN-1268 mass: 1.000000 solar mass.
- Earth-2319 mass: 0.640000 Earth masses.
- Earth mass conversion: 3.0034896149156 × 10^-6 solar masses.
- Earth-2319 mass in solar units: 1.922233353545984 × 10^-6 solar masses.
- Earth-2319 semi-major axis: 0.996290 AU.
- Gaussian gravitational constant: G = 4π² AU³ solar-mass^-1 Gaussian-year^-2.
- Gaussian dynamical year conversion: 365.256898359 standard days.
- Calendar: 396 common local days plus 31 intercalary days per 128 years.
- Local mean solar day: 22 hours.

This is an isolated star–planet two-body calculation. It is not an N-body integration and does not measure a tropical or apparent solar year.

## 2. EQUATIONS

For a two-body system in the adopted Gaussian units:

`P_{GY}=\sqrt{a^3/(M_\star+m_p)}`

`P_{days}=P_{GY}\times365.256898359`

Calendar mean:

`Y_{local}=396+31/128=396.2421875 local days`

`Y_{standard}=396.2421875\times22/24=363.2220052083333 standard days`

The matching two-body semi-major axis is:

`a=[(Y_{standard}/365.256898359)^2(M_\star+m_p)]^{1/3}`

## 3. REPRODUCED RESULTS

| Quantity | Reconciled value |
|---|---:|
| Earth-2319 mass (solar masses) | 0.000001922233353545984 |
| Two-body period at 0.996290 AU | 363.225781071983 standard days |
| Equivalent 22-hour day units | 396.246306623982 local days |
| Calendar mean | 363.222005208333 standard days |
| Difference per mean year | 0.003775863650 standard days |
| Difference in clock time | 326.2346 seconds ≈ 5 min 26.2 sec |
| Semi-major axis matching the calendar mean | 0.996283095458 AU |

Rounded register values should therefore be:
- Period: 363.225781 standard days.
- Local-day equivalent: 396.246307.
- Annual difference: 0.0037759 standard day, about 5 min 26 sec.
- Diagnostic matching semi-major axis: 0.99628310 AU.

## 4. CONFLICTS FOUND AND CORRECTED

The active repository contained multiple incompatible numbers for the same inputs:
- 363.225249 days in the orbital-elements register's older audit note.
- 363.225598 days in a legacy period table using a massless-planet approximation / different convention.
- 363.225781 days in the Model B Gate 2 report and the current mass-corrected formula.
- 0.99628407 AU in older target-axis notes.
- 0.99628310 AU in the current internally consistent calculation.

The Model B calculation above uses the exact mass conversion and Gaussian time convention stated in the active manifest. The 363.225781 result is the retained analytic reference. Older figures are historical and must not be mixed into current calculations.

The first-year vs 100-year reconciliation also contained a transcribed two-body comparison. Recalculation gives:
- At 0.996290 AU: 363.225781072 days.
- At the diagnostic 0.996283355861 AU: 363.222147614 days.
- Difference: 0.003633458 day ≈ 5.23 minutes.

This arithmetic correction does **not** resolve the historical first-year event discrepancy. That discrepancy is approximately half a standard day and cannot be explained by this small semi-major-axis difference.

## 5. WHAT THIS DOES NOT RESOLVE

1. The old 100-year apparent-solar-longitude result belongs to an earlier 0.88-Earth-mass model and is not validated for Model B.
2. The old first-year return and 100-year mean remain unreproduced from raw state vectors and executable source.
3. The two-body sidereal Keplerian period is not interchangeable with a geocentric geometric solar-longitude cycle, an apparent solar cycle or a tropical/equinox year.
4. The current orbital elements are still proposed design inputs.
5. No verified Model B N-body integration, resonance confirmation or long-term stability result is claimed here.

## 6. DECISION

- Retain 0.996290 AU as the provisional Model B test input. No creator-approved orbit change is made.
- Use 363.225781 days as the corrected isolated two-body analytic reference for that input.
- Use 0.99628310 AU only as a diagnostic two-body value matching the calendar mean; it is not adopted.
- Keep Gate 2 OPEN.
- Do not advance to Gate 3 until the Model B numerical calibration and stability checks are completed or explicitly scoped as unresolved.

## 7. NEXT VALIDATION WORK

1. Independently execute the checked-in initial-state generator and compare its output byte-for-byte or within stated formatting tolerance against the archived CSV.
2. Recover all eight planets' osculating elements from star-relative Cartesian vectors and record residuals.
3. Implement and archive a reproducible two-body integration using the same Gaussian units; compare measured orbital period with 363.225781072 days under timestep refinement.
4. Implement the nine-body Newtonian integration from the exact archived barycentric state. Archive source, integrator, timestep, duration, output cadence and diagnostics.
5. Define the year event precisely: geocentric geometric solar longitude in the fixed reference plane, positive 0° crossing, unwrapped longitude, event interpolation method and convergence test.
6. Measure successive events for at least 100 years and compare against a smaller timestep / independent integrator.
7. Only after that should the 22-hour mean solar day, sidereal spin, tropical year and leap rule be reconciled as a coherent calendar.

**Reproduction note:** The arithmetic in Sections 2–3 is fully specified above. This document does not claim that the numerical integrations in Steps 3–6 have been run.

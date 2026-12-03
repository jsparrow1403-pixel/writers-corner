# EARTH-2319 — FIRST-YEAR VS 100-YEAR CALIBRATION RECONCILIATION

**Department:** 02 — Cosmology  
**Status:** OPEN TECHNICAL AUDIT — NO CANON CHANGE  
**Canon status:** PROPOSAL ONLY — creator review pending  
**Purpose:** Reconcile the first-year N-body trajectory with the earlier 100-year point-mass and J2 calibration reports before any new reference ephemeris is generated.

## 1. SOURCE RECORDS COMPARED

| Source record | Earth-2319 semi-major axis | Reported solar-year result |
|---|---:|---:|
| Orbital Elements and Reference Epoch Register | 0.996290 AU | cites 100-year mean 363.221996 Earth days |
| 100-Year Full-System Lunar Recalibration | 0.996290 AU | mean 363.221996 Earth days; first-year 360-degree return at 396.2398 local days |
| 100-Year J2 Integration and Lunar Recalibration | 0.996290 AU | mean 363.221992 Earth days |
| First-Year N-body Validation Run | 0.996283355861 AU (diagnostic refit) | first 360-degree return at 362.695353 Earth days = 395.667657 local days |

The first-year run and the 100-year reports do not currently agree on the first annual solar-longitude return.

## 2. THE SEMI-MAJOR-AXIS CHANGE DOES NOT EXPLAIN THE GAP

Using one consistent nominal solar gravitational parameter and Earth-2319's proposed mass:

- At 0.996290 AU, the isolated two-body period is **363.225781 Earth-standard days** (recalculated from the active Model B mass and Gaussian time convention).
- At 0.996283355861 AU, it is approximately **363.222148 Earth-standard days** under the same convention.
- The difference is approximately **0.003633 day**, or **5.23 minutes**.

The first-year return differs from the 100-year report's first-year return by approximately **0.524464 Earth-standard day**, or **0.57214 local day**.

Therefore the small semi-major-axis change cannot account for the much larger event-time discrepancy. The earlier suggestion that the changed semi-major axis might explain the first-year mismatch is insufficient and must not be treated as a resolution.

## 3. OTHER POSSIBLE SOURCES TO AUDIT

These are hypotheses to test, not conclusions:

1. **Different initial Cartesian states:** The reports may not have used byte-for-byte identical osculating elements, epoch conventions, velocity construction or barycentric transformation.
2. **Different force-model implementation:** The 100-year point-mass, 100-year J2 and new first-year runs may differ in how the star's reflex motion, planetary reactions or J2 reaction are implemented.
3. **Different event definition:** The reports must use the same geometric geocentric longitude, reference plane, direction of crossing, unwrapping rule and interpolation method. Sidereal, apparent and tropical/equinox years must not be mixed.
4. **Different numerical integration details:** Timestep, shortened final step, output cadence and event interpolation must be recorded and compared.
5. **Earlier report reproducibility gap:** The 100-year reports describe methods and outputs but the exact executable source, complete initial Cartesian state and raw event-time series are not archived alongside them. This prevents a strict independent reproduction from the report text alone.

The 22-hour output cadence in the first-year CSV is not, by itself, a credible explanation for a discrepancy of more than half an Earth day; the event must be re-evaluated from the integration states at higher cadence.

## 4. REQUIRED REPRODUCTION PROTOCOL

Before another long run is accepted:

1. Freeze one input bundle from the repository: all masses, all orbital elements, Moon elements, reference frame, epoch and constants.
2. Generate and archive the exact initial Cartesian state vectors and a machine-readable input manifest.
3. Use one shared integration implementation for a short validation interval and compare it against an independent high-accuracy integrator.
4. Verify the isolated star–Earth-2319 two-body period separately from the full N-body event timing.
5. Propagate the full model for at least 100 years using the established 0.996290-AU register value and the same J2 convention as the current reference model.
6. Record every successive 0-degree solar-longitude return, not only the mean. Publish the first-year interval, minimum, maximum, mean, standard deviation and the exact event definition.
7. Repeat with a smaller timestep and compare event times, state vectors, energy and angular momentum.
8. Reconcile the new result with the earlier 100-year point-mass and J2 reports. If they cannot be reproduced, mark those numerical results historical/superseded rather than silently blending them.

## 5. ACCEPTANCE GATES

The calibration is not accepted until:

- The initial conditions and source code are archived and reproducible.
- The two-body period agrees with the analytic calculation within the declared numerical tolerance.
- Independent integrators agree on the same short-run state and event times.
- The multi-year solar-longitude return series is internally consistent.
- The 100-year mean is reproduced within a stated tolerance and the first-year difference is explained.
- The chosen calendar quantity is explicitly named: sidereal orbital period, geometric solar-longitude cycle, apparent solar cycle or tropical/equinox year.

## 6. CURRENT DECISION

**Do not change the registered 0.996290-AU value yet. Do not approve the diagnostic 0.996283355861-AU value. Do not use either first-year dataset as the final almanac.**

The 0.996290-AU value remains the current repository proposal because it is the value used by the existing 100-year and long-term leap + J2 reports. Its calibration must now be reproduced from archived inputs and source code.

No planet, sector or Nakshatra is named here. The naming stage remains deferred until the full physical and observational blueprint is complete.

## 7. NEXT WORK

- Archive the model source and exact input manifest.
- Reproduce the first-year run from the registered 0.996290-AU inputs.
- Reproduce the 100-year point-mass and J2 calibration with one codebase.
- Resolve the first-year event discrepancy.
- Only then proceed to tidal evolution, spin-axis evolution and final common/leap-year ephemerides.

**End of reconciliation audit.**

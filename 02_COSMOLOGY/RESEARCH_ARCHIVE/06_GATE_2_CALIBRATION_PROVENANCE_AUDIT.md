# GATE 2 — CALENDAR CALIBRATION PROVENANCE AUDIT

**Date:** 2026-12-03  
**Model under construction:** Model B — selective scaling  
**Status:** SOURCE RECONCILIATION IN PROGRESS — calibration not reproduced  
**Canon status:** No changes approved  
**Purpose:** Establish whether the old 100-year apparent-solar-year result can legitimately be used as the calendar calibration for the new Model B system.

## 1. EXECUTIVE FINDING

The previous 100-year apparent-solar-year result (about 363.221996 standard days) is **not yet validated for Model B**.

The source report EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md explicitly records Earth-2319 at **0.88 Earth masses**, while the active Model B register now specifies **0.64 Earth masses**. The old integration also predates the current Model B planetary mass set. It cannot be treated as a Model B result without being rerun.

The old report further does not archive the complete initial Cartesian state vectors, executable source code, exact event series or complete input manifest. The separate reconciliation report itself acknowledges that this prevents strict independent reproduction from the report text alone.

**Decision:** Keep the existing 0.996290 AU orbit as a provisional historical starting value only. Do not call its 100-year apparent-year calibration validated for Model B. Do not change the semi-major axis until a fresh Model B calibration is run from a frozen, reproducible input bundle.

## 2. MODEL-GENERATION CONFLICTS FOUND

### 2.1 Old 100-year lunar recalibration

The report EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md states:
- Star mass: 1.00 solar mass.
- Earth-2319 mass: 0.88 Earth masses.
- Moon mass: 0.0123 Earth masses.
- Earth-2319 semi-major axis: 0.996290 AU.
- Moon semi-major axis: approximately 376,706 km.
- Integration: fixed-step velocity-Verlet / leapfrog.
- Fine timestep: 0.00625 standard day.
- Duration: 100 standard years.
- Output interval: 0.25 standard day.

This is an earlier model generation. The Moon mass was tied to the former 0.88-Earth-mass planet, and the seven other planet masses were taken from the then-current register.

### 2.2 Active Model B

The current Model B physical register specifies:
- SUN-1268: 1.00 solar mass.
- Earth-2319: 0.64 Earth masses.
- The other seven planets retain their current Solar-System analogue masses.
- The current orbital-elements register retains the proposed orbital elements, including Earth-2319 at 0.996290 AU.

The old 100-year result is therefore not a like-for-like calculation. Changing the Earth-2319 mass affects the star–planet two-body parameter slightly, but more importantly changes the mass distribution and mutual perturbations throughout the integrated system. The old lunar mass and lunar calibration are also not automatically valid for Model B.

### 2.3 Old 10,000-year report

EARTH-2319_NBODY_SCREENING_REPORT_10000_YEAR.md uses a clearly different mass set:
- Planet II: 0.65 Earth masses.
- Earth-2319: 0.88 Earth masses.
- Planet IV: 0.18 Earth masses.
- Planet V: 220 Earth masses.
- Planet VI: 85 Earth masses.
- Planet VII: 15 Earth masses.
- Planet VIII: 17 Earth masses.

That report cannot validate Model B. It remains historical evidence for the earlier configuration only.

### 2.4 J₂ follow-up

EARTH-2319_J2_INTEGRATION_AND_LUNAR_RECALIBRATION.md also specifies:
- Earth-2319 mass: 0.88 Earth masses.
- Radius: 5,989 km.
- J₂: 0.00122.
- Moon semi-major axis near 376,706.18 km.

Its J₂ and lunar conclusions are not Model B results. Model B requires a new interior model, radius and J₂ estimate before a new J₂ integration is meaningful.

## 3. REPRODUCIBILITY GAP

The 100-year reports provide a narrative description of their integrator and some settings, but the following items are not present in the fetched report records:

1. Exact executable source code used for the integration.
2. Complete initial Cartesian position and velocity vectors for every body.
3. A machine-readable manifest containing every mass, orbital element, constant, epoch and reference frame.
4. The exact conversion from orbital elements to Cartesian vectors.
5. The exact barycentric transformation implementation.
6. Raw time-stamped state vectors or event-time series.
7. Exact definition of the solar-longitude event (geometric/apparent, reference plane, observer origin, direction of crossing and longitude-unwrapping rule).
8. Event interpolation method and convergence test.
9. A verified independent-integrator comparison.

The report states that outputs were saved at 0.25-day intervals and that event times were linearly interpolated. That is useful documentation, but it does not replace the raw states and source code.

The repository's first-year versus 100-year reconciliation document already identifies this same provenance problem. This audit confirms it and adds the Model B mass-generation conflict.

## 4. INDEPENDENT TWO-BODY CHECK FOR ACTIVE MODEL B

For an isolated star–planet two-body orbit:

P = 365.256898359 × sqrt(a³ / (Mstar + mplanet))

where:
- a is in AU.
- Masses are in solar masses.
- P is in standard days.

**Unit convention:** The Model B generator sets G = 4π² in AU³, solar masses and Gaussian dynamical years. Its corresponding day conversion is 365.256898359 standard days under the historical Gaussian convention. This is an internal, self-consistent model unit; it is not the modern sidereal year (about 365.25636 days). Modern IAU standards define the AU in metres and determine the solar mass parameter observationally rather than defining the AU through the Gaussian constant. If the project later switches to SI/modern GM units, the constants and time conversion must be changed together.

Inputs:
- a = 0.996290 AU
- Mstar = 1.000000 solar mass
- mplanet = 0.64 Earth masses
- Earth mass / solar mass = approximately 3.0034896 × 10⁻⁶.

Result:
- **Two-body Keplerian period = 363.225781 standard days.**
- **Equivalent 22-hour day count = 396.246307 local days.**

Calendar target from the current 128-year proposal:
- 396 common days per year.
- 31 intercalary days per 128 years.
- Mean civil count = 396 + 31/128 = 396.2421875 local days.
- At 22 hours per local day, this is **363.222005 standard days**.

Difference:
- 0.0037759 standard day.
- Approximately 5 minutes 26 seconds per mean year.

A two-body semi-major axis for that exact target period is approximately **0.99628310 AU**. This is a sensitivity calculation only, not a proposed replacement.

### Important distinction

The two-body sidereal period is not the same observable as:
- A geocentric geometric solar-longitude cycle.
- An apparent solar-longitude cycle.
- A tropical/equinox year.

The old 363.221996-day figure is described as a mean apparent solar-longitude cycle in the old interacting model. It must not be compared as though it were a two-body Keplerian period.

## 5. WHAT IS SAFE TO RETAIN

| Item | Current handling |
|---|---|
| SUN-1268 mass = 1.00 solar mass | Retain as Model B design input |
| Earth-2319 mass = 0.64 Earth masses | Retain as Model B physical input |
| Earth-2319 a = 0.996290 AU | Retain provisionally as a historical/test starting value |
| Earth-2319 e = 0.0167 | Retain provisionally |
| 363.221996-day old apparent-year result | Historical result from earlier mass generation; not validated for Model B |
| 376,706-km old lunar semi-major axis | Historical result from earlier mass generation; not validated for Model B |
| Old J₂ = 0.00122 | Historical estimate tied to earlier radius/interior assumptions; not active Model B value |
| Old 10,000-year stability results | Historical; old masses, not Model B validation |
| Old 100,000-year resonance results | Historical; require source/input audit before use for Model B |
| New Gate 2 1,000-year screen numerical outputs | Unverified until its actual source code, input state and raw output are archived; do not use as acceptance evidence yet |

## 6. REQUIRED MODEL B CALIBRATION PROTOCOL

### Stage A — Freeze the Model B input bundle

Create a machine-readable manifest containing:
- All nine planetary-system masses (star plus eight planets).
- The selected Earth-2319 physical radius and mass.
- All eight planets' complete orbital elements.
- One common reference epoch and coordinate frame.
- Exact constants and unit definitions.
- The chosen initial Cartesian state construction method.
- The Moon is excluded from the first orbital-year calibration unless the calendar specification explicitly requires its perturbation; a separate Moon-inclusive comparison follows.

### Stage B — Validate the isolated two-body orbit

1. Integrate SUN-1268 and Earth-2319 alone.
2. Compare the numerical orbit against the analytic two-body period.
3. Run at least two timesteps.
4. Record energy, angular momentum and event-time errors.
5. Archive source code and the full initial state.

### Stage C — Calibrate the full Model B planetary system

1. Add the other seven planets using the Model B mass register.
2. Use the same initial state and force model for every timestep comparison.
3. Integrate for 100 years.
4. Detect each successive geocentric solar-longitude 0-degree return.
5. Publish the first-year return and the full interval series, not just the mean.
6. Compare the mean, standard deviation, minimum and maximum intervals.
7. Repeat at finer timestep and compare against an independent integrator.
8. State clearly whether the target is a sidereal, geometric solar-longitude, apparent solar or tropical/equinox year.

### Stage D — Add the Moon and J₂ in separate controlled experiments

1. First calibrate the planetary year without the Moon.
2. Add a physically plausible Model B Moon mass and orbit.
3. Compare the resulting annual solar-longitude event series.
4. Develop Earth-2319's interior and spin model before selecting J₂.
5. Add J₂ with a stated pole orientation.
6. Add tidal evolution only after k₂/Q assumptions are explicitly chosen.

This isolates which physical addition changes the year or lunar calibration.

## 7. GATE 2 ACCEPTANCE CRITERIA

Gate 2 cannot close until:
- The Model B source manifest and Cartesian initial state are archived.
- The two-body period agrees with the analytic calculation within a declared tolerance.
- The Model B full-system 100-year run is independently reproducible.
- The first-year event and long-term mean are both reported and reconciled.
- The calendar's astronomical year definition is explicitly selected.
- The 10,000- and 100,000-year stability tests use the exact same Model B baseline and have archived source and raw diagnostics.
- Resonance classification is based on reproducible critical-angle histories, not period ratios alone.

## 8. NEXT ACTION

The Model B input manifest, state generator and nine-body Cartesian state now exist in the archive. A separate state-vector audit has independently recovered all eight planetary osculating elements from the stored barycentric CSV and verified the system barycentre to floating-point round-off. The generator script itself has been source-reviewed but not executed in this session. The next executable task is an isolated SUN-1268–Earth-2319 two-body integration against the corrected analytic period, followed by the full nine-body calibration. See 07_MODEL_B_INITIAL_STATE_AND_ANALYTIC_RECALCULATION_AUDIT.md.

**No orbital parameter is changed by this audit. No calendar value is approved by this audit.**

**End of provenance audit.**

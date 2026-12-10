# CLAUDE REVIEW 03 — ORBITAL DYNAMICS CODE AUDIT

**Project:** Writer's Corner — Earth-2319 / SUN-1268  
**Source received:** ZIP containing `arithmetic.py`, `twobody.py`, and `_aux.py`  
**Review date:** 2026-12-10  
**Status:** Source scripts inspected; arithmetic and auxiliary calculations executed; REBOUND integration script not executed in this environment  
**Canon status:** No canon changes approved.

> Scope note: the supplied ZIP contains three Python scripts only. It does not contain a separate Claude narrative report, simulation output log, or input manifest. This archive therefore reviews the delivered code and its calculations, not any claims that might have appeared outside the ZIP.

---

## 1. Executive verdict

Claude's package is useful and materially advances the orbital audit. The arithmetic script independently confirms the 5 min 26.2248 s annual mismatch and reproduces the old 0.99628310 AU correction under the stated Gaussian gravitational constant and a 1-solar-mass star plus the planet's mass.

The auxiliary script is also useful for Hill-sphere, lunar-orbit, oblateness, relativistic-precession and timestep estimates. However, its lunar-distance table treats the input 30/32/33/34 local days as **sidereal Kepler orbital periods**. The project's intended 33-day lunar target is a **synodic month** (phase-to-phase cycle as seen from Earth-2319). Those are not interchangeable. The script's 353,410 km / 355,660 km figures for a 33-local-day Kepler period do not invalidate the existing ~336,425 km first-pass synodic solution.

The REBOUND script is a sensible proposed two-body validation test, but it was not executable in this review environment because the `rebound` package is not installed. No N-body or 100-year integration result is claimed here.

**Disposition:** retain the code as a valuable independent calculation package; preserve its outputs with the assumptions stated; do not treat the unavailable REBOUND run as completed validation; keep Gate 2 open.

## 2. Arithmetic.py — independently checked

### 2.1 22-hour conversion

Given 363.225781 Earth solar days:

`363.225781 × 24 / 22 = 396.24630654545` local 22-hour days.

The script's comparison to 396.246307 differs by only 0.00000045455 local days, which is consistent with rounding. Reverse conversion gives 363.2257814167 Earth days, only 0.036 seconds from the input value.

**Status: VERIFIED (rounding-level agreement).**

### 2.2 Calendar mismatch

`396.246307 − 396.242188 = 0.004119` local days.

At 22 hours per local day:

`0.004119 × 22 × 3600 = 326.2248 seconds`

= **5 minutes 26.2248 seconds per orbital year**.

The script correctly distinguishes SI seconds from an assumed 24-hour clock-minute conversion. Use 5 min 26.22 s as the clear SI duration.

**Status: VERIFIED.**

### 2.3 Old semi-major-axis correction

Using:
- `a = 0.996290 AU`
- `M_star = 1 solar mass`
- `M_planet = 0.64 Earth masses`
- Gaussian gravitational constant `k = 0.01720209895`
- target `396.242188` local 22-hour days, converted to Earth days,

the script derives a required semi-major axis of approximately **0.99628309636 AU**. This agrees with the historical rounded value 0.99628310 AU.

At 0.99628310 AU, the implied period misses the stated target by only about 0.169 seconds (under this exact convention).

**Status: MATHEMATICALLY VERIFIED FOR THE OLD TARGET AND STATED CONSTANTS.**

**Important qualification:** this does not make the adjustment current. The active repository's later fixed-reference seasonal-cycle work and calendar candidate supersede the old 396.242188-day target for current planning. Do not alter the active 0.996290 AU proposal on the basis of this old target.

### 2.4 Period convention matters

The script shows different results depending on whether it uses a Julian year, Gaussian gravitational constant year, sidereal year or tropical year. This is a valuable warning: all future period comparisons must explicitly declare the adopted time unit, gravitational parameter, stellar mass and whether the target is sidereal orbital period, fixed-reference seasonal cycle or tropical year.

**Status: RETAIN AS A REQUIRED METHODS NOTE.**

---

## 3. _aux.py — lunar orbit and Hill-sphere audit

### 3.1 Planetary Hill radius

For Earth-2319 at 0.996290 AU, 0.64 Earth masses, orbiting a 1-solar-mass star, the script obtains:

- Hill radius ≈ **1.2849 million km** (≈ 0.00859 AU).
- 0.33 Hill radii ≈ 424,021 km.
- 0.49 Hill radii ≈ 629,607 km.
- 376,706 km ≈ 0.293 Hill radii.

These calculations are internally consistent with the stated inputs. A prograde satellite at either 336,425 km or 376,706 km lies inside the simple 0.49 Hill-radius reference, but that alone does not prove long-term satellite stability. Eccentricity, inclination, stellar perturbations, satellite mass, planetary oblateness and tidal evolution still matter.

### 3.2 Critical distinction: sidereal versus synodic lunar month

The auxiliary script computes the Moon's **Keplerian sidereal orbital period** from its semi-major axis. Its 33-local-day distance table therefore answers: "At what distance would the Moon's sidereal orbital period equal 33 local days?"

The worldbuilding target is a **33-local-day synodic month** (successive same lunar phases). For a prograde Moon and a planet orbiting its star:

`1 / P_syn = 1 / P_sid − 1 / P_year`

Using the active Model B starting values:
- Planet mass = 0.64 Earth masses.
- Moon mass = 0.007872 Earth masses.
- Planet's orbital year ≈ 396.246307 local days.
- Target synodic month = 33 local days.

The corresponding sidereal lunar period is approximately **30.462995 local days**, and the two-body semi-major axis is approximately **336,424.5 km**.

At the historical 376,706 km distance with the active 0.007872 Earth-mass Moon, the approximate sidereal period is **36.09483 local days** and the synodic month is **39.71230 local days**.

Therefore:
- **~336,425 km remains the correct first-pass two-body distance for a 33-local-day synodic month** under the stated active masses and orbital year.
- Claude's ~353,410 km (zero-mass Moon) and ~355,660 km (0.0123-Earth-mass Moon) values correspond to a 33-local-day **sidereal** orbital period, not the required 33-day synodic phase cycle.
- The 376,706 km historical value remains tied to the older mass model and does not meet the active 33-day synodic target.

**Status: 336,425 km RETAINED AS PROVISIONAL; full N-body / J2 / tidal recalibration remains open.**

### 3.3 J2 estimate

The script estimates the rotational parameter `q ≈ 3.2665 × 10⁻³` and, by assuming an Earth-like `J2/q = 0.3128`, obtains `J2 ≈ 1.022 × 10⁻³`.

This is a transparent first-order estimate, not a measured or uniquely derived value. It assumes an Earth-like ratio between J2 and q, and a chosen 22-hour spin period and radius. A physically consistent interior/rotation model should ultimately determine the adopted J2. The resulting nodal-precession estimate is correspondingly provisional.

**Status: DERIVED UNDER EXPLICIT ASSUMPTION; NOT CANON.**

### 3.4 Density and mass-radius warning

The script obtains mean density ≈ 6,892 kg/m³ (about 1.25 Earth density), consistent with 0.64 Earth masses and 0.80 Earth radii. It also compares this with a rough Earth-composition mass-radius relation and obtains a radius near 0.885 Earth radii.

This is a useful structural warning: 0.80 Earth radii implies a substantially denser composition than a simple Earth-composition scaling. It does not by itself establish a particular core fraction, magnetic field or geological history.

**Status: KEEP AS A PLANETARY INTERIOR RESEARCH QUESTION.**

### 3.5 General relativity and spin precession

The script estimates a relativistic perihelion advance of about 3.873 arcseconds per century at the stated near-1-AU orbit. This is a small but calculable correction for sufficiently precise long integrations. It should be included only if the accuracy goal and integrator implementation justify it; it is not the leading unresolved issue.

The rough axial-precession estimate (~24,671 years) depends on assumed `C/MR² = 0.33`, J2, obliquity and lunar parameters. It is a sensitivity estimate, not a settled precession period.

---

## 4. twobody.py — code review and execution status

### 4.1 Intended test

The script sets up a star plus a 0.64-Earth-mass planet at 0.996290 AU and compares:
- REBOUND IAS15 (adaptive high-accuracy integrator).
- WHFast at timesteps P/10, P/20, P/40 and P/80.
- Circular and assumed Earth-like eccentricity e = 0.0167.
- A 100-year integration.
- Energy and angular-momentum relative errors.
- Numerically fitted mean-longitude period versus the analytic two-body period.

This is an appropriate first isolated test before introducing the remaining planets.

### 4.2 Execution result in this review

The script could not be run because the Python environment does not have the `rebound` module installed. The ZIP contains no captured stdout/stderr or prior result log.

Therefore:
- No IAS15 result is verified here.
- No WHFast convergence result is verified here.
- No 100-year numerical period result is verified here.
- No energy or angular-momentum conservation result is verified here.

Do not report these tests as passed until the script is executed in a REBOUND-enabled environment and its full output is saved.

### 4.3 Recommended code hardening before execution

1. Record exact REBOUND version and Python / NumPy versions.
2. Record the Gaussian constant and unit convention in the output header.
3. Save machine-readable CSV/JSON output and the exact script hash.
4. Add an explicit analytic Kepler-period comparison using the same `G`, stellar mass and planet mass.
5. Verify that the fitted angle is the intended mean longitude and that the primary/coordinate convention remains consistent after moving to the centre of mass.
6. Report timestep convergence in period error as well as energy/angular-momentum error.
7. Test IAS15 tolerance settings explicitly; the current script relies on defaults.
8. Include output cadence / sampling checks so the fit is not mistaken for an integrator-only error.
9. Run the circular and eccentric cases separately and preserve the eccentricity as an explicit test assumption, not canon.
10. After the two-body test passes, build a separate multi-planet input manifest; do not simply add planets without validating their epoch, phase, coordinate frame and orbital elements.

---

## 5. Consolidated findings and status

| Finding | Status |
|---|---|
| 22-hour conversion | VERIFIED |
| 5 min 26.2248 s discrepancy for old target | VERIFIED |
| Historical 0.99628310 AU correction for 396.242188-day target | VERIFIED under stated constants; target is stale |
| Current active 0.996290 AU proposal | RETAIN pending current seasonal-year decision |
| Earth-2319 Hill radius ≈ 1.2849 million km | VERIFIED under stated inputs |
| 376,706 km as 33-day synodic Moon orbit | REJECT |
| 336,425 km as first-pass 33-day synodic orbit | RETAIN provisionally |
| J2 ≈ 0.001022 | ASSUMPTION-DEPENDENT estimate |
| Density ≈ 1.25 Earth density | VERIFIED from mass/radius |
| 0.80 Earth radii implies unusual composition vs simple Earth scaling | RESEARCH FLAG |
| REBOUND two-body test | NOT EXECUTED in this environment |
| 100-year integration validation | OPEN |
| Multi-planet convergence and long-term stability | OPEN |

## 6. Gate 2 closeout actions from Claude's package

1. Preserve `arithmetic.py` as the independent arithmetic audit; attach its captured output to the research record.
2. Correct all lunar documentation to label the 33-day target explicitly **synodic**, and retain ~336,425 km only as the active two-body first-pass value.
3. Install/use a REBOUND-enabled environment and execute `twobody.py`; archive stdout, versions, script hash and run parameters.
4. Confirm all eight planets' epoch, masses, orbital elements, reference plane and coordinate convention in one versioned input manifest.
5. Recompute adjacent mutual-Hill spacings and investigate the tight Planet V–VI pair.
6. Perform convergence-tested multi-planet runs and only then begin the long-duration stability campaign.
7. Keep calendar and semi-major-axis changes blocked until the current seasonal-year definition is resolved.

**Final conclusion:** Claude's supplied code strengthens our arithmetic and identifies useful numerical tests. The lunar synodic/sidereal distinction is essential and confirms why the ~336,425 km value remains the appropriate provisional starting point. But because the REBOUND script did not execute here and the package contains no simulation output, the orbital integration and long-term stability gates remain open.

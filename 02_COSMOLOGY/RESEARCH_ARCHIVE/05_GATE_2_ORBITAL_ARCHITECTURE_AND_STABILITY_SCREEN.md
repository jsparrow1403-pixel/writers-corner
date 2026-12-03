# GATE 2 — ORBITAL ARCHITECTURE, YEAR CALIBRATION AND FIRST STABILITY SCREEN

**Project:** Writer's Corner / Earth-2319  
**Model:** Model B — selective scaling  
**Status:** FIRST-PASS CALCULATIONS AND 1,000-YEAR NUMERICAL SCREEN COMPLETE; CALENDAR CALIBRATION AND LONG-TERM STABILITY REMAIN OPEN  
**Canon status:** Provisional technical results; creator approval remains required  
**Central star:** SUN-1268, 1.000 solar mass  
**Planetary model:** Star + eight planets, using the active Model B mass register  
**Detailed archive:** This report records assumptions, equations, numerical methods, results, source references and unresolved issues.

---

## 1. EXECUTIVE RESULT

Gate 2 checks whether the current eight-planet orbital layout is geometrically coherent, whether its nominal periods fit the intended calendar, and whether a first numerical integration reveals immediate dynamical problems.

### Findings

1. The eight initial orbital ellipses do not radially overlap. Every adjacent pair has a positive perihelion-to-aphelion gap.
2. Adjacent mutual-Hill spacings range from 7.98 to 59.55. The tightest pair is Planet V–Planet VI.
3. A Newtonian point-mass integration of SUN-1268 plus all eight planets was run for 1,000 model years using a fixed 0.1-standard-day leapfrog timestep.
4. No planetary close encounter or orbit crossing appeared in the sampled integration.
5. Relative total-energy variation remained within approximately +3.05 × 10⁻⁹ / −3.38 × 10⁻⁹ over the run.
6. The Jupiter/Saturn analogue pair is near the 5:2 period ratio; the Uranus/Neptune analogue pair is near 2:1. Candidate resonant angles remain bounded over this 1,000-year screen, but this is not enough to prove libration.
7. The current 0.996290-AU Earth-2319 orbit has a two-body Keplerian period of approximately 363.22525 standard days using the Model B planet mass. This differs from the calendar's 128-year mean target of 363.222005 standard days.
8. The repository's earlier 100-year apparent solar-longitude result of about 363.221996 standard days is close to the calendar target, but it is not the same quantity as the two-body sidereal Keplerian period. The earlier calibration must be reproduced with a common event definition before the semi-major axis is changed.

**Decision:** Keep the current orbital elements as the active test architecture. Do not declare final orbital stability or freeze the year calibration yet.

## 2. INPUTS USED

### 2.1 Star and planet masses

The model uses:
- SUN-1268 mass = 1.000 solar mass.
- Planet I = 0.055274 Earth masses.
- Planet II = 0.814999 Earth masses.
- Earth-2319 = 0.640000 Earth masses.
- Planet IV = 0.107447 Earth masses.
- Planet V = 317.828361 Earth masses.
- Planet VI = 95.160888 Earth masses.
- Planet VII = 14.535738 Earth masses.
- Planet VIII = 17.147737 Earth masses.

The seven non-home planets use the JPL analogue masses in the active Model B register. Earth-2319 uses the selected 0.64 Earth-mass design value.

### 2.2 Starting orbital elements

All values are from the existing orbital-elements register. The orbital orientations and phases are design proposals, not measured values.

| Body | a (AU) | e | i (°) | Ω (°) | ω (°) | M₀ (°) |
|---|---:|---:|---:|---:|---:|---:|
| Planet I | 0.39000 | 0.020 | 0.7 | 35 | 110 | 35 |
| Planet II | 0.70000 | 0.025 | 1.1 | 82 | 245 | 118 |
| Earth-2319 | 0.996290 | 0.0167 | 0.0 | — | ϖ=102 | 76.1331 |
| Planet IV | 1.52000 | 0.035 | 1.6 | 140 | 35 | 250 |
| Planet V | 5.20000 | 0.045 | 1.0 | 210 | 160 | 75 |
| Planet VI | 9.60000 | 0.035 | 2.0 | 260 | 300 | 190 |
| Planet VII | 19.20000 | 0.050 | 1.2 | 320 | 70 | 320 |
| Planet VIII | 30.10000 | 0.040 | 1.8 | 15 | 220 | 15 |

Reference epoch: the proposed Year 1, Day 1 northern vernal equinox. The coordinate plane is the Earth-2319 reference orbital plane.

### 2.3 What is and is not in this run

Included:
- SUN-1268.
- All eight planets.
- Newtonian mutual gravitational attraction between all nine point masses.

Not included:
- Earth-2319's Moon.
- Other planetary moons.
- Asteroids, Trojans, centaurs, dwarf planets or comets.
- Rings or ring particles.
- Planetary oblateness / J₂.
- Tidal forces or tidal dissipation.
- General-relativistic corrections.
- Solar radiation pressure or non-gravitational forces.

This is therefore a **planet-only first stability screen**, not the final full-universe integration.

## 3. ORBITAL PERIODS

### 3.1 Calculation

For a two-body orbit around a star, with the planet's mass included in the gravitational parameter:

\[
P_{\rm years}=\sqrt{\frac{a^3}{M_\star+m_p}}
\]

where:
- \(a\) is in AU.
- \(M_\star\) and \(m_p\) are in solar masses.
- \(P\) is in Julian years.

The result is converted using 365.256363 standard days per Julian year. These are nominal Keplerian periods. Mutual perturbations cause osculating elements and instantaneous orbital periods to vary.

### 3.2 Calculated period register

| Body | Semi-major axis (AU) | Period (standard days) | Period (22-hour local days) |
|---|---:|---:|---:|
| Planet I | 0.39000 | 88.960 | 97.047 |
| Planet II | 0.70000 | 213.917 | 233.363 |
| Earth-2319 | 0.996290 | **363.225** | **396.246** |
| Planet IV | 1.52000 | 684.484 | 746.709 |
| Planet V | 5.20000 | 4,329.080 | 4,722.633 |
| Planet VI | 9.60000 | 10,862.820 | 11,850.349 |
| Planet VII | 19.20000 | 30,728.415 | 33,521.906 |
| Planet VIII | 30.10000 | 60,316.530 | 65,799.851 |

The local-day column is a unit conversion only: one 22-hour local day equals 22/24 standard days. It does not mean these planets have 22-hour rotations.

### 3.3 Earth-2319 year discrepancy

The calendar proposal is:
- 396 local days in a common civil year.
- 31 intercalary days over a 128-year cycle.
- Mean local year = \(396+31/128=396.2421875\) local days.
- Mean standard-day duration = \(396.2421875×22/24=363.222005208\) standard days.

For the current Earth-2319 semi-major axis and mass:
- Two-body Keplerian period = 363.225249 standard days.
- Difference from calendar mean = 0.0032435 standard days.
- Difference in clock time = approximately 4 minutes 40 seconds per mean year.

If the target were a purely two-body sidereal orbital period of 363.222005 standard days, the corresponding semi-major axis would be approximately:

\[
a_{\rm 2body,target}\approx0.99628407\ {\rm AU}
\]

That is a diagnostic candidate, not an approved replacement.

The previous 100-year full-system calculation reports a mean apparent solar-longitude cycle near 363.221996 standard days. That differs from the calendar mean by less than one second per year, but it is an apparent-solar-cycle measurement in an interacting system, not the two-body sidereal period. The two results must not be treated as interchangeable.

**Calibration decision:** Keep 0.996290 AU in the active register until the earlier 100-year result is reproduced from the exact initial state, time scale, integration code and solar-longitude event definition. The first-year versus 100-year discrepancy remains open.

## 4. PERIHELION, APHELION AND INITIAL ORBIT-CROSSING SCREEN

For each osculating ellipse:

\[
q=a(1-e), \qquad Q=a(1+e)
\]

where \(q\) is perihelion and \(Q\) is aphelion.

| Body | Perihelion q (AU) | Aphelion Q (AU) |
|---|---:|---:|
| Planet I | 0.382200 | 0.397800 |
| Planet II | 0.682500 | 0.717500 |
| Earth-2319 | 0.979652 | 1.012928 |
| Planet IV | 1.466800 | 1.573200 |
| Planet V | 4.966000 | 5.434000 |
| Planet VI | 9.264000 | 9.936000 |
| Planet VII | 18.240000 | 20.160000 |
| Planet VIII | 28.896000 | 31.304000 |

### Adjacent radial gaps

The gap is the next planet's perihelion minus the inner planet's aphelion.

| Adjacent pair | Radial gap (AU) | Approx. gap (million km) | Initial radial overlap? |
|---|---:|---:|---|
| Planet I–Planet II | 0.284700 | 42.59 | No |
| Planet II–Earth-2319 | 0.262152 | 39.22 | No |
| Earth-2319–Planet IV | 0.453872 | 67.90 | No |
| Planet IV–Planet V | 3.392800 | 507.56 | No |
| Planet V–Planet VI | 3.830000 | 572.96 | No |
| Planet VI–Planet VII | 8.304000 | 1,242.26 | No |
| Planet VII–Planet VIII | 8.736000 | 1,306.89 | No |

**Finding:** The initial osculating radial bands do not overlap. This removes immediate geometric orbit-crossing configurations from the starting design. It does not prove that perturbations cannot alter the orbital elements over long periods.

## 5. MUTUAL HILL SPACING

### 5.1 Definition

For adjacent planets:

\[
R_{H,m}=
\left(\frac{m_1+m_2}{3M_\star}\right)^{1/3}
\left(\frac{a_1+a_2}{2}\right)
\]

\[
\Delta=\frac{a_2-a_1}{R_{H,m}}
\]

where \(R_{H,m}\) is the mutual Hill radius and \(\Delta\) is the orbital separation measured in mutual Hill radii.

### 5.2 Results

| Adjacent pair | Mutual Hill radius (million km) | Separation Δ (mutual Hill radii) |
|---|---:|---:|
| Planet I–Planet II | 0.779 | 59.55 |
| Planet II–Earth-2319 | 1.438 | 30.82 |
| Earth-2319–Planet IV | 1.709 | 45.85 |
| Planet IV–Planet V | 34.320 | 16.04 |
| Planet V–Planet VI | 82.471 | **7.98** |
| Planet VI–Planet VII | 103.161 | 13.92 |
| Planet VII–Planet VIII | 116.730 | 13.97 |

### 5.3 Interpretation

- The closest pair is Planet V–Planet VI.
- Its 7.98 mutual-Hill-radius spacing is above the classical two-planet circular/coplanar Hill-stability boundary of \(2\sqrt{3}\approx3.46\).
- That two-planet criterion is not a proof of long-term stability for a system with eight planets, finite eccentricities, inclinations and resonant interactions.
- Numerical studies of multi-planet systems show that stability times depend strongly on spacing, masses, eccentricities, resonances and multiplicity. The 7.98 value deserves extra long-term scrutiny.
- All other adjacent pairs have larger spacings, at least 13.92 mutual Hill radii.

**Assessment:** No immediate spacing redesign is justified by this screen alone. Keep the architecture, but give Planet V–Planet VI priority in the 10,000- and 100,000-year tests.

## 6. PERIOD RATIOS AND RESONANCE CANDIDATES

| Adjacent pair | Outer/inner period ratio | Nearby simple ratio | Interpretation |
|---|---:|---:|---|
| Planet I–Planet II | 2.4046 | 12:5 (2.4) | Not a strong low-order resonance candidate |
| Planet II–Earth-2319 | 1.6980 | 5:3 (1.6667) | Not especially close |
| Earth-2319–Planet IV | 1.8845 | 15:8 (1.875) | Not a simple strong low-order candidate |
| Planet IV–Planet V | 6.3246 | 19:3 (6.333) | Not a low-order candidate |
| Planet V–Planet VI | 2.5093 | 5:2 (2.5) | Important second-order resonance candidate |
| Planet VI–Planet VII | 2.8288 | 17:6 (2.833) | Not a strong low-order candidate |
| Planet VII–Planet VIII | 1.9629 | 2:1 (2.0) | Important first-order resonance candidate |

A period ratio near a rational number does not establish resonance. A true mean-motion resonance requires the appropriate critical resonant angle to librate rather than circulate. Resonance can also be affected by apsidal precession and three-body interactions.

### 6.1 Preliminary critical-angle screen

From the 1,000-year integration:
- The tested 5:2 critical-angle combinations for Planet V–Planet VI remained within bounded ranges over this interval, with angular spans around 2.79–3.54 radians.
- The two tested 2:1 critical angles for Planet VII–Planet VIII varied over roughly 0.82–0.92 radians.

These results show slow angular behaviour over the test interval. They do **not** prove permanent libration: a slowly circulating angle can look bounded over a short observation window. The resonance status is therefore **candidate / unresolved**.

Next test:
1. Extend the integration to at least 10,000 and then 100,000 years.
2. Track every relevant first- and second-order critical angle.
3. Use unwrapped angle histories and phase portraits.
4. Repeat with nearby initial phases and slightly perturbed semi-major axes.
5. Determine whether the angle truly librates, circulates or switches behaviour.

## 7. ADJACENT SYNODIC PERIODS

For two planets with periods \(P_1\) and \(P_2\):

\[
P_{\rm syn}=\frac{1}{|1/P_1-1/P_2|}
\]

| Pair | Nominal synodic period (standard days) | Approx. 22-hour local days |
|---|---:|---:|
| Planet I–Planet II | 152.293 | 166.138 |
| Planet II–Earth-2319 | 520.397 | 567.706 |
| Earth-2319–Planet IV | 773.900 | 844.254 |
| Planet IV–Planet V | 813.035 | 886.947 |
| Planet V–Planet VI | 7,197.412 | 7,851.722 |
| Planet VI–Planet VII | 16,802.781 | 18,330.307 |
| Planet VII–Planet VIII | 62,641.074 | 68,335.717 |

These are nominal two-body conjunction cycles. Mutual perturbations, eccentricity and inclination make actual conjunction timing non-uniform.

## 8. NUMERICAL N-BODY RUN — 1,000-YEAR DIAGNOSTIC

### 8.1 Method

A direct Newtonian point-mass integration was performed for the star and eight planets.

- Coordinate system: barycentric Cartesian coordinates.
- Initial state: converted from the registered heliocentric osculating elements, then shifted to the system centre-of-mass frame.
- Units: AU, Julian years and solar masses.
- Gravitational constant in these units: \(G=4\pi^2\).
- Integrator: fixed-step velocity-Verlet / leapfrog (symplectic second-order method).
- Timestep: 0.1 standard day.
- Duration: 1,000 Julian years.
- Output sampling: every 10 standard days.
- Force model: Newtonian mutual point-mass gravity among the star and eight planets.
- Energy and angular momentum: monitored as numerical diagnostics.

This is a reproducible diagnostic integration, not an IAS15 or high-order adaptive ephemeris solution. It is not a substitute for an independent integrator comparison.

### 8.2 Numerical conservation diagnostic

Relative total-energy variation over the integration:
- Maximum positive deviation: approximately \(+3.05\times10^{-9}\).
- Maximum negative deviation: approximately \(-3.38\times10^{-9}\).

The small bounded energy variation is consistent with a well-behaved fixed-step symplectic diagnostic over this run. It does not by itself prove orbital stability or accuracy of every orbital phase.

### 8.3 Osculating element variation

The following ranges were sampled during the 1,000-year integration:

| Body | Sampled semi-major axis range (AU) | Sampled eccentricity range |
|---|---:|---:|
| Planet I | 0.390000–0.390003 | 0.01991–0.02004 |
| Planet II | 0.699991–0.700010 | 0.02499–0.02532 |
| Earth-2319 | 0.996275–0.996327 | 0.01606–0.01678 |
| Planet IV | 1.519838–1.520100 | 0.03455–0.03511 |
| Planet V | 5.199253–5.203160 | 0.04299–0.04560 |
| Planet VI | 9.535388–9.614813 | 0.03118–0.04378 |
| Planet VII | 19.086249–19.305244 | 0.04255–0.05588 |
| Planet VIII | 30.092354–30.487194 | 0.03709–0.05229 |

The outer planets show larger osculating variations than the inner planets, especially Planet VI through Planet VIII. These variations remain modest during this run, but their secular evolution needs longer observation.

### 8.4 Closest sampled pair separations

The minimum pair distances in the saved 10-day output samples were:

| Pair | Minimum sampled separation (million km) |
|---|---:|
| Planet II–Earth-2319 | 39.65 |
| Planet I–Planet II | 42.59 |
| Earth-2319–Planet IV | 70.86 |
| Planet I–Earth-2319 | 88.95 |
| Planet II–Planet IV | 112.41 |
| Planet I–Planet IV | 161.87 |
| Planet IV–Planet V | 507.64 |
| Planet V–Planet VI | 579.95 |

These are sampled minima, not mathematically exact continuous-time minima. The integration did not show a close encounter or collision.

### 8.5 What the run supports

Supported:
- The current starting geometry is not immediately chaotic or orbit-crossing in this 1,000-year Newtonian point-mass screen.
- The planetary semi-major axes remain close to their starting values.
- No sampled close encounter occurred.
- The numerical energy diagnostic is small.

Not supported:
- Billion-year stability.
- Stability after adding the Moon and satellites.
- Stability of rings or asteroid populations.
- Permanent resonance locking.
- Stability under J₂, tides, general relativity or stellar evolution.
- Exact calendar-year calibration.

## 9. YEAR-CALIBRATION DECISION

The existing active orbit \(a=0.996290\) AU is retained as the baseline because it is tied to the earlier 100-year apparent-solar-longitude calculation.

However, this Gate 2 audit corrects the nominal two-body Keplerian period to 363.225249 standard days when the 0.64-Earth-mass planet is included in the two-body gravitational parameter.

The exact two-body semi-major axis for a 363.222005-standard-day target is about 0.99628407 AU. This value is retained as a sensitivity candidate only.

The 100-year apparent solar-longitude result must be reproduced using:
- One exact Cartesian initial-state file.
- One epoch and time scale.
- One definition of the apparent solar longitude.
- One event-finding algorithm.
- A stated integration method and timestep/tolerance.
- A timestep convergence check.
- Independent numerical confirmation.

Do not conflate:
- Sidereal orbital period.
- Geometric heliocentric longitude cycle.
- Geocentric apparent solar-longitude cycle.
- Tropical/equinox year.

The calendar should ultimately be tied to the intended astronomical year definition, likely a mean equinox-to-equinox tropical year if seasons are the calendar anchor. That definition is not yet frozen.

## 10. ORBITAL ARCHITECTURE DECISION

| Item | Decision |
|---|---|
| Eight-planet order | Retain |
| Current semi-major axes | Retain as test architecture |
| Current eccentricities and inclinations | Retain provisionally |
| Planet V–Planet VI spacing | Keep; flag for long-run sensitivity |
| Planet V–Planet VI 5:2 candidate | Investigate; do not force resonance |
| Planet VII–Planet VIII 2:1 candidate | Investigate; do not force resonance |
| Earth-2319 0.996290 AU | Retain pending reproducible calendar calibration |
| Two-body year value | Correct to 363.225249 standard days for current Model B mass |
| Moon | Not included yet; Gate 4 must refit |
| Full stability claim | Not approved |

**Gate 2 status:** The first-pass orbital architecture, periods, radial gaps, mutual-Hill screen and 1,000-year point-mass diagnostic are complete. The exact calendar-year calibration and long-term resonance/stability acceptance remain open.

## 11. NEXT TECHNICAL WORK

1. Reproduce the earlier 100-year apparent solar-longitude calibration from archived initial conditions.
2. Resolve the first-year versus 100-year event discrepancy.
3. Run 10,000-year and 100,000-year tests using the corrected Model B masses and the same orbital-element baseline.
4. Test multiple initial phases around the Planet V–Planet VI and Planet VII–Planet VIII resonance candidates.
5. Add the refitted Earth-2319 Moon and a realistic J₂ range.
6. Re-run the planetary system with the Moon included.
7. Only after the major-planet and Moon baseline is accepted should the dwarf planets, asteroids, Trojans, rings and other moons be inserted.

## 12. REFERENCES

1. NASA/JPL Solar System Dynamics — Planetary Physical Parameters: https://ssd.jpl.nasa.gov/planets/phys_par.html  
   Source for analogue planet masses and reference physical parameters.

2. NASA/JPL Horizons Manual: https://ssd.jpl.nasa.gov/horizons/manual.html  
   Reference-frame definitions, geometric/astrometric/apparent positions, state vectors, osculating elements and time-scale conventions.

3. NASA/JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html  
   Element and state-vector input conventions, reference ecliptic and epoch fields.

4. Gladman, B. (1993), “Dynamics of Systems of Two Close Planets,” Icarus 106, 247–263.  
   Classical two-planet Hill-stability result for initially circular, coplanar systems.

5. Chambers, J. E., Wetherill, G. W. & Boss, A. P. (1996), “The Stability of Multi-Planet Systems,” Icarus 119, 261–268.  
   Numerical work on the dependence of multi-planet stability times on mutual-Hill spacing.

6. Obertas, A., Van Laerhoven, C. & Tamayo, D. (2017), “The Stability of Closely Spaced Planetary Systems,” Icarus 293, 52–58.  
   Further numerical study of compact multi-planet system stability and spacing.

### Source-use limitation

The Solar System references define physical data and orbital conventions. The stability papers provide general theoretical and numerical context. None of these sources validates the fictional system by itself; the numerical results in this report come from the stated Earth-2319 integration.

---

**End of Gate 2 first-pass report.**  
**Next:** reproduce the year calibration and extend the stability tests before declaring Gate 2 closed.

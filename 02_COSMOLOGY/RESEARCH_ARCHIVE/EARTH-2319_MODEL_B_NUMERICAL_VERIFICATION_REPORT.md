# EARTH-2319 — MODEL B NUMERICAL VERIFICATION REPORT

**Model:** B — selective scaling, Solar System mirror  
**Status:** Numerical screens completed; long-term stability remains open  
**Epoch:** Fictional Year 1 Day 1 northern vernal equinox  
**Purpose:** Record reproducible Newtonian integrations of the current Model B planetary architecture and the first-pass Earth-2319 Moon.

> **Interpretation rule:** These integrations test the stated initial conditions over finite intervals. They do not prove billion-year stability, establish planetary formation history, confirm mean-motion resonance, or replace a full model with tides, oblateness, relativity and small bodies.

## 1. ACTIVE INPUT BASELINE

Central star:
- SUN-1268: 1.000 solar mass.

Eight planets:
- Planet I: 0.055274 Earth masses; a = 0.390 AU; e = 0.020.
- Planet II: 0.814999 Earth masses; a = 0.700 AU; e = 0.025.
- Earth-2319: 0.640000 Earth masses; a = 0.996290 AU; e = 0.0167.
- Planet IV: 0.107447 Earth masses; a = 1.520 AU; e = 0.035.
- Planet V: 317.828361 Earth masses; a = 5.200 AU; e = 0.045.
- Planet VI: 95.160888 Earth masses; a = 9.600 AU; e = 0.035.
- Planet VII: 14.535738 Earth masses; a = 19.200 AU; e = 0.050.
- Planet VIII: 17.147737 Earth masses; a = 30.100 AU; e = 0.040.

The full six orbital elements, reference frame, mass conversion and initial Cartesian-state generator are stored in:
- `MODEL_B_INPUT_MANIFEST.json`
- `MODEL_B_INITIAL_STATE_GENERATOR.py`
- `MODEL_B_INITIAL_CARTESIAN_STATE.csv`

The initial-state generator was independently checked earlier: reconstructed Cartesian values and recovered osculating elements agree with the manifest to numerical round-off. The barycentre position and velocity are effectively zero at initialization.

## 2. INTEGRATION A — STAR PLUS EIGHT PLANETS, 100 YEARS

### 2.1 Force model and numerical method

- Bodies: SUN-1268 + all eight planets (nine point masses).
- Newtonian mutual gravity; no Moon, J₂, tides, general relativity, asteroids or dwarf planets.
- Integrator: DOP853 adaptive explicit Runge–Kutta.
- Units: AU, solar masses, Gaussian dynamical years.
- Duration: 100 Gaussian dynamical years (approximately 36,525.69 standard Earth days).
- Initial state: current Model B barycentric Cartesian state from the manifest/generator.

Two integrations were compared using the same 10,001 output epochs (0.01 Gaussian-year spacing) and identical error tolerances. Only the maximum internal step was halved:

| Run | Relative tolerance | Absolute tolerance | Maximum step | Function evaluations |
|---|---:|---:|---:|---:|
| A — baseline | 1 × 10⁻¹¹ | 1 × 10⁻¹³ | 0.0015 Gaussian year | 830,009 |
| B — refined | 1 × 10⁻¹¹ | 1 × 10⁻¹³ | 0.00075 Gaussian year | 1,630,013 |

Both runs completed successfully. The refined run halves the maximum timestep while retaining identical tolerances and output epochs. The sampled minimum/maximum osculating semi-major axes and eccentricities agree between the two runs to within approximately 8.7 × 10⁻¹³ in the reported AU/eccentricity values. This demonstrates numerical convergence of these summary ranges for this specific 100-year screen; it does not establish convergence of every possible long-term dynamical quantity.

### 2.2 Conservation checks

| Quantity | Baseline run | Refined run |
|---|---:|---:|
| Relative total-energy change | 4.93 × 10⁻¹⁴ | 1.22 × 10⁻¹⁴ |
| Relative angular-momentum change | 1.47 × 10⁻¹⁴ | 3.44 × 10⁻¹⁵ |
| Solver result | Success | Success |

The very small conservation errors indicate that the numerical integrations preserve the Newtonian invariants well over this test interval.

### 2.3 Sampled orbital-element envelopes

The following are sampled heliocentric osculating elements during the refined 100-year run. They are not permanent orbital bounds.

| Body | Semi-major axis min (AU) | Semi-major axis max (AU) | Eccentricity min | Eccentricity max |
|---|---:|---:|---:|---:|
| Planet I | 0.389999 | 0.390002 | 0.019995 | 0.020019 |
| Planet II | 0.699991 | 0.700010 | 0.024990 | 0.025064 |
| Earth-2319 | 0.996275 | 0.996326 | 0.016617 | 0.016776 |
| Planet IV | 1.519839 | 1.520086 | 0.034802 | 0.035107 |
| Planet V | 5.199714 | 5.202964 | 0.043416 | 0.045087 |
| Planet VI | 9.539618 | 9.610373 | 0.033101 | 0.041195 |
| Planet VII | 19.093658 | 19.303550 | 0.042791 | 0.054251 |
| Planet VIII | 30.092963 | 30.462063 | 0.037732 | 0.048729 |

Interpretation:
- The inner four planets show very small osculating-element variation in this 100-year screen.
- The outer planets show larger but still bounded variation over this interval.
- Planet VI–VIII display the largest variations in the sample, so their secular behaviour deserves particular attention in longer runs.
- No planet shows an ejection, collision or orbit-crossing event in this 100-year run.

The smallest sampled pair separation was approximately **0.265064 AU**, between Planet II and Earth-2319, at about 21.74 Gaussian years. This is a sampled minimum, not a mathematically certified continuous minimum, but it is far from a close encounter.

### 2.4 Instantaneous radial separation screen

Across the same refined 100-year integration, the sampled heliocentric distance ranges were:

| Body | Minimum star-distance (AU) | Maximum star-distance (AU) |
|---|---:|---:|
| Planet I | 0.382195 | 0.397806 |
| Planet II | 0.682457 | 0.717537 |
| Earth-2319 | 0.979610 | 1.012988 |
| Planet IV | 1.466652 | 1.573199 |
| Planet V | 4.967096 | 5.433694 |
| Planet VI | 9.211403 | 9.931232 |
| Planet VII | 18.256222 | 20.094580 |
| Planet VIII | 28.940448 | 31.551601 |

The minimum sampled radial gap between adjacent planetary orbits remained positive:

| Adjacent pair | Minimum sampled radial gap (AU) |
|---|---:|
| Planet I – Planet II | 0.284686 |
| Planet II – Earth-2319 | 0.262144 |
| Earth-2319 – Planet IV | 0.453738 |
| Planet IV – Planet V | 3.398784 |
| Planet V – Planet VI | 3.791542 |
| Planet VI – Planet VII | 8.401635 |
| Planet VII – Planet VIII | 10.454833 |

This supports the statement that no adjacent radial orbit crossing occurred in the sampled 100-year integration. It is a sampled diagnostic, not a proof that no crossing could occur between output times or over longer timescales.

### 2.4 What this does and does not establish

**Established by this test:** the stated initial conditions integrate successfully for 100 years under the stated point-mass Newtonian model; energy and angular momentum are conserved to very high numerical accuracy; the sampled orbital elements remain bounded; the half-step summary comparison agrees closely.

**Not established:** stability over millions or billions of years; true resonance; the effects of moons, rings, J₂, tides, relativistic corrections or small bodies; whether the initial conditions are a plausible outcome of planet formation.

No resonance is confirmed merely because period ratios are near 5:2 or 2:1. Resonance requires a suitable critical argument to librate over an adequately long integration.

## 3. INTEGRATION B — STAR, EIGHT PLANETS AND EARTH-2319 MOON, TWO YEARS

### 3.1 Lunar initial conditions

The first-pass Moon uses:
- Mass: 0.007872 Earth masses (0.0123 of Earth-2319's mass).
- Semi-major axis: approximately 336,425 km.
- Eccentricity: 0.055.
- Inclination: 5.1° to Earth-2319's reference orbital plane.
- Ascending node: 30°.
- Argument of periapsis: 60°.
- True anomaly at epoch: 270°.
- Mean anomaly at epoch: **276.2994°**.

The mean anomaly was recalculated from Kepler's equation. The earlier rough value of 264° was incorrect and is superseded.

At the epoch, the Moon's geometric geocentric ecliptic longitude is approximately **0.098°** and latitude approximately **−2.547°**. It is near new phase but not aligned closely enough with the ecliptic for an eclipse at that instant.

### 3.2 Force model and numerical method

- Bodies: SUN-1268 + eight planets + Earth-2319's Moon (ten point masses).
- Newtonian mutual gravity.
- No J₂, tidal dissipation, general relativity, ring particles or other moons.
- Integrator: DOP853.
- Duration: 2 Gaussian dynamical years.
- Baseline maximum step: 0.00008 Gaussian year.
- Refined maximum step: 0.00004 Gaussian year.
- Baseline tolerances: rtol = 2 × 10⁻¹⁰; atol = 2 × 10⁻¹².
- Refined tolerances: rtol = 5 × 10⁻¹¹; atol = 5 × 10⁻¹³.

Both runs completed successfully. The refined run halves the maximum timestep.

### 3.3 Conservation and timestep convergence

| Quantity | Baseline run | Refined run |
|---|---:|---:|
| Relative energy change | 1.06 × 10⁻¹⁴ | 2.01 × 10⁻¹⁴ |
| Relative angular-momentum change | 5.78 × 10⁻¹⁵ | 1.08 × 10⁻¹⁴ |

The sampled maximum difference between baseline and refined lunar summaries was:
- Semi-major axis: approximately 7.9 micrometres.
- Eccentricity: approximately 2.3 × 10⁻¹¹.
- Geocentric distance: approximately 0.000031 km.

These differences are far below the physical uncertainty in the proposed Moon model. The summary statistics are therefore numerically converged for this short point-mass screen.

### 3.4 Lunar osculating variation during the two-year screen

| Quantity | Sampled minimum | Sampled maximum |
|---|---:|---:|
| Osculating semi-major axis | 329,601 km | 337,133 km |
| Osculating eccentricity | 0.03736 | 0.09410 |
| Instantaneous geocentric distance | 303,989 km | 358,967 km |

The lunar orbit remains bound to Earth-2319 during this two-year test. The osculating eccentricity and distance vary under solar and planetary perturbations; the instantaneous orbit is not a fixed Kepler ellipse.

This confirms that the Moon's proposed initial orbit is dynamically plausible for a short integration. It does not yet establish long-term lunar stability or tidal evolution. A longer lunar run should include Earth-2319's J₂, spin state and tidal dissipation once those are specified.

## 4. CALENDAR CONSEQUENCE

The active isolated two-body planetary period remains approximately:
- 363.225781 standard Earth days.
- 396.246307 local 22-hour days.

The 63-leap-day / 256-year calendar averages 396.24609375 local days, differing by about 16.85 seconds per year from the isolated two-body period.

The Moon's mean synodic target remains 33 local days (30.25 standard days). Twelve nominal synodic months total 396 local days, so lunar phase and the 396-day common civil year are not perfectly phase-locked to the full orbital year. The calendar is therefore best treated as a solar-seasonal civil calendar with independently observed lunar phases, unless a separate lunar intercalation scheme is later chosen.

## 5. CURRENT VERIFICATION STATUS

| Workstream | Status |
|---|---|
| Initial-state construction and barycentre | Reproduced / checked |
| Two-year nine-body numerical integrity screen | Previously completed |
| 100-year nine-body Newtonian planetary screen | Completed; bounded over test interval |
| Half-timestep comparison for 100-year summary ranges | Completed |
| Two-year ten-body Moon-inclusive screen | Completed |
| Half-timestep comparison for lunar summary ranges | Completed |
| Multi-million-year planetary stability | Not run |
| Long-term Moon tidal/spin evolution | Not run |
| J₂, tides, GR and small-body perturbations | Not included |
| Resonance critical-angle analysis | Not run; candidates only |

**Gate 2 status:** The planetary architecture has passed a useful 100-year Newtonian screening integration and a timestep-refinement check. It is no longer an untested orbital sketch. However, it is not certified stable over geological timescales, and no resonance claim is made. The calendar arithmetic and first-pass seasonal intervals are now documented separately.

**Gate 4 status:** The Moon has a coherent first-pass mass/orbit and passed a two-year ten-body Newtonian screen with timestep refinement. Long-term tidal and spin evolution remain open.

## 6. REPRODUCTION NOTES

Use the manifest and initial-state generator in this folder. The integrator must:
1. Load all body masses and the exact barycentric Cartesian state.
2. Use pairwise Newtonian point-mass accelerations.
3. Integrate with DOP853 using the stated tolerances and maximum step.
4. Track total energy and angular momentum.
5. Save output states at a declared sampling cadence.
6. Recompute heliocentric osculating elements consistently.
7. For the Moon-inclusive run, add the Moon's mass and initial relative state, then recenter the full ten-body state at the barycentre.

The report records the successful runs and their output summaries. The actual full integrator source and raw dense trajectories should be archived separately before attempting a long-term repeat; the current `MODEL_B_INITIAL_STATE_GENERATOR.py` creates the initial state only and is not an integrator.

## 7. SCIENTIFIC REFERENCES

- NASA/JPL Horizons Manual: https://ssd.jpl.nasa.gov/horizons/manual.html
- NASA/JPL Solar System Dynamics — Astrodynamic Parameters: https://ssd.jpl.nasa.gov/astro_par.html
- Murray & Dermott, *Solar System Dynamics* (1999), Cambridge University Press.
- Wisdom & Holman (1991), Symplectic maps for the N-body problem, *The Astronomical Journal*, 102, 1528.
- Hairer, Nørsett & Wanner, *Solving Ordinary Differential Equations I* (DOP853 family and numerical integration methods).

These sources support the numerical methods and celestial-mechanics framework. The fictional-system outputs are generated from the project's stated Model B inputs.


## 8. Reproduction-runner alignment correction (December 2026)

The committed verification runner's Moon-inclusive block was aligned with the tolerances recorded in Section 3:
- Baseline: rtol 2e-10, atol 2e-12, maximum step 0.00008 Gaussian year.
- Refined: rtol 5e-11, atol 5e-13, maximum step 0.00004 Gaussian year.

The previous runner used the baseline tolerance pair for both runs, which did not exactly reproduce the documented refined settings. The updated source now records each run's actual tolerances in its output.

The 100-year planetary run remains as documented above. The updated runner has not yet been executed after this source correction in the current work session; no new JSON output is claimed from this commit.

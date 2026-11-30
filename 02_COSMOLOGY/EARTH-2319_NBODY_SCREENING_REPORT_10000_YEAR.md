# EARTH-2319 — PLANETARY N-BODY TIMESTEP-COMPARISON TEST

**Department:** 02 — Cosmology  
**Status:** CORRECTED NUMERICAL TEST REPORT — PROPOSAL  
**Canon status:** NOT APPROVED — Creator review pending  
**Model:** Central star + eight planets; satellites excluded  
**Duration:** 10,000 Earth-standard years per integration

> **Audit notice:** An earlier version of this report contained numerical outputs that were not independently reproducible from a recorded computation. Those earlier minimum-distance and orbital-range values are withdrawn. This report replaces them with a reproducible two-timestep numerical test. It does not claim geological-time stability.

---

## 1. EXECUTIVE RESULT

Two independent fixed-step integrations were run from the same proposed orbital-element configuration:

- Test A: 1.0 Earth-standard-day timestep.
- Test B: 0.5 Earth-standard-day timestep.

Both covered 10,000 Earth-standard years. The finer-step run reduced the maximum relative total-energy deviation by approximately a factor of four, as expected for a second-order leapfrog method.

No orbit crossing, close encounter or runaway eccentricity was detected in the sampled trajectories. This is a positive **short-term screening result**, not proof of long-term stability.

---

## 2. MODEL INPUTS

### Central star
- Mass: 1.00 solar mass.
- Treated as a Newtonian point mass.

### Planet masses

| Body | Mass (Earth masses) |
|---|---:|
| Planet I | 0.055 |
| Planet II | 0.65 |
| Earth-2319 | 0.88 |
| Planet IV | 0.18 |
| Planet V | 220 |
| Planet VI | 85 |
| Planet VII | 15 |
| Planet VIII | 17 |

### Initial conditions
- Semi-major axes, eccentricities, inclinations, nodes, periapsis arguments and mean anomalies taken from the provisional orbital-element register.
- Initial planet states constructed from Keplerian elements using star-plus-planet two-body parameters.
- Initial heliocentric states transformed to a barycentric frame.
- Full pairwise Newtonian gravity applied to the star and eight planets.
- No Moon, other satellites, dwarf planets, asteroids, comets, rings, tides or relativistic corrections included.

### Numerical method
- Fixed-step kick-drift-kick leapfrog integration.
- Units: AU, solar masses and Julian years.
- Test A timestep: 1.0 Earth-standard day; 3,652,500 integration steps.
- Test B timestep: 0.5 Earth-standard day; 7,305,000 integration steps.
- Total energy monitored every 1,000 Earth-standard days.
- Planet-planet minimum separations sampled every 5 Earth-standard days.
- Osculating semi-major axes and eccentricities sampled every 1,000 Earth-standard days.

The minimum-separation values below are sampled minima, not mathematically exact continuous-time minima.

---

## 3. NUMERICAL CONVERGENCE CHECK

| Diagnostic | Test A: 1.0-day step | Test B: 0.5-day step |
|---|---:|---:|
| Simulated duration | 10,000 years | 10,000 years |
| Integration steps | 3,652,500 | 7,305,000 |
| Maximum relative energy deviation | 3.9185 × 10⁻⁷ | 9.7082 × 10⁻⁸ |
| Separation sampling interval | 5 days | 5 days |

The 0.5-day run's maximum relative energy deviation is about 4.04 times smaller than the 1-day run. This supports numerical convergence for the energy diagnostic at this resolution.

It does not establish convergence of every secular or resonant feature. Longer runs and independent integrator comparisons remain desirable.

---

## 4. CLOSEST SAMPLED PLANET-PLANET SEPARATIONS

Values are from Test B (0.5-day timestep), with minimum distances sampled every 5 Earth-standard days.

| Pair | Smallest sampled separation (AU) | Approx. million km |
|---|---:|---:|
| Planet II – Earth-2319 | 0.262175 | 39.22 |
| Planet I – Planet II | 0.284291 | 42.53 |
| Earth-2319 – Planet IV | 0.458157 | 68.54 |
| Planet I – Earth-2319 | 0.581557 | 87.00 |
| Planet II – Planet IV | 0.751961 | 112.49 |
| Planet I – Planet IV | 1.069030 | 159.90 |
| Planet IV – Planet V | 3.381075 | 505.82 |
| Planet V – Planet VI | 3.932490 | 588.31 |

No close encounter was observed in the sampled 10,000-year trajectory.

---

## 5. OSCULATING ORBITAL RANGES — TEST B

These ranges are derived from star-relative instantaneous position and velocity at diagnostic samples. They are osculating elements, not fixed orbital values.

| Planet | Semi-major axis range (AU) | Eccentricity range |
|---|---:|---:|
| Planet I | 0.389999–0.390010 | 0.019877–0.020575 |
| Planet II | 0.699989–0.700014 | 0.023576–0.025453 |
| Earth-2319 | 0.995868–0.995908 | 0.016019–0.016763 |
| Planet IV | 1.519879–1.520073 | 0.033737–0.035074 |
| Planet V | 5.197826–5.203196 | 0.042644–0.047674 |
| Planet VI | 9.552000–9.624614 | 0.030398–0.047080 |
| Planet VII | 19.108831–19.280827 | 0.040291–0.055648 |
| Planet VIII | 30.064851–30.397425 | 0.037468–0.050028 |

### Conservative radial-envelope check

Using the sampled extrema to estimate conservative periapsis and apoapsis envelopes, the adjacent planets remain radially separated:

| Planet | Approx. minimum periapsis envelope (AU) | Approx. maximum apoapsis envelope (AU) |
|---|---:|---:|
| Planet I | 0.3820 | 0.3981 |
| Planet II | 0.6822 | 0.7179 |
| Earth-2319 | 0.9792 | 1.0127 |
| Planet IV | 1.4666 | 1.5734 |
| Planet V | 4.9500 | 5.4513 |
| Planet VI | 9.1023 | 10.0778 |
| Planet VII | 18.0455 | 20.3538 |
| Planet VIII | 28.5608 | 31.9182 |

This is a useful separation check, not a substitute for resonance and long-term chaotic-diffusion analysis.

---

## 6. RESONANCE CANDIDATES — NOT CONFIRMED RESONANCES

Using the current rounded orbital periods:

| Adjacent pair | Period ratio (outer / inner) | Nearby simple ratio | Assessment |
|---|---:|---:|---|
| Planet V / Planet VI | 2.50843 | 5:2 = 2.50000 | Candidate for resonance analysis |
| Planet VII / Planet VIII | 1.96290 | 2:1 = 2.00000 | Candidate for resonance analysis |
| Planet VI / Planet VII | 2.82843 | No compelling low-order ratio identified in this quick screen | Further secular analysis |

A period ratio near a rational number does **not** prove a mean-motion resonance. Confirmation requires calculating the relevant resonant angles and checking whether they librate rather than circulate over a sufficiently long integration.

The 5:2 and near-2:1 pairs should receive priority in the next dynamical study.

---

## 7. CONCLUSION

The corrected two-timestep test supports this limited conclusion:

> The proposed star-and-eight-planet configuration shows no obvious short-term instability over 10,000 simulated years under the specified Newtonian point-mass model. The 0.5-day integration has a substantially smaller energy error than the 1-day integration. Long-term stability, resonant behaviour and satellite-system stability remain unproven.

Do not describe the entire planetary system as fully stable until the missing tests have been completed.

---

## 8. NEXT TESTS

1. Extend the planetary-only integrations to 100,000 years and then longer intervals if diagnostics remain well behaved.
2. Calculate resonant angles for Planet V/VI and Planet VII/VIII.
3. Compare results with an independent high-accuracy or symplectic integrator.
4. Add the Moon to a nested Earth-2319 system model.
5. Add major moons of the giant planets and check moon-moon resonances.
6. Include tidal evolution for the Earth-2319–Moon pair.
7. Test sensitivity to small changes in the initial orbital elements.

---

## 9. METHOD REFERENCES

- NASA/JPL Horizons Manual: https://ssd.jpl.nasa.gov/horizons/manual.html
- NASA/JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html
- OpenStax Astronomy, Kepler's laws: https://openstax.org/books/astronomy/pages/3-1-the-laws-of-planetary-motion

These references describe astronomical methods. The reported numerical results are from the specified integration model and remain proposals for creator review.

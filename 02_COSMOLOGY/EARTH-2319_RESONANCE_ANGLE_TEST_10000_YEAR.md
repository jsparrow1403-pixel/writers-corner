# EARTH-2319 — 10,000-YEAR RESONANT-ANGLE TEST

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS NUMERICAL TEST — PROPOSAL  
**Canon status:** NOT APPROVED — Creator review pending  
**Bodies:** Star + eight planets; Moon and other satellites excluded.

---

## 1. PURPOSE

A near-integer orbital-period ratio does not prove a mean-motion resonance. The test must examine the critical resonant angles derived from mean longitudes and longitudes of periapsis. Bounded oscillation (libration) is evidence of resonance; continuous circulation is evidence that the pair is not trapped in that resonance during the tested interval.

The method follows standard celestial-mechanics practice: calculate the relevant resonant angles from a numerical integration and examine their long-term behaviour.

---

## 2. NUMERICAL SETUP

Two independent fixed-step leapfrog integrations were performed from the proposed orbital-element register:

| Test | Timestep | Duration | Output interval |
|---|---:|---:|---:|
| A | 0.5 Earth day | 10,000 years | 10 Earth days |
| B | 0.25 Earth day | 10,000 years | 10 Earth days |

Model:
- Newtonian point-mass gravity.
- Central star and eight planets.
- Initial conditions derived from the current proposed orbital elements and masses.
- Satellites, tides, relativistic corrections and small bodies excluded.
- Osculating elements calculated from each planet's star-relative state vectors.

The 0.25-day integration halves the timestep to check whether the qualitative resonant-angle behaviour persists at finer numerical resolution.

---

## 3. PLANET V / PLANET VI — 5:2 CANDIDATE

The initial Keplerian period ratio is approximately 2.50843, near 5:2.

For a third-order 5:2 resonance, four eccentricity-type critical angles were tracked:

- `5λ₆ − 2λ₅ − 3ϖ₅`
- `5λ₆ − 2λ₅ − 2ϖ₅ − ϖ₆`
- `5λ₆ − 2λ₅ − ϖ₅ − 2ϖ₆`
- `5λ₆ − 2λ₅ − 3ϖ₆`

### Results

All four tested angles remained bounded and displayed libration-like oscillation throughout the 10,000-year integration. The qualitative result was consistent between the 0.5-day and 0.25-day runs.

| Critical angle | Approx. centre modulo 360° | Peak-to-peak range in 0.25-day run |
|---|---:|---:|
| Inner-eccentricity term | 359.5° | 179.7° |
| Mixed term 1 | 180.1° | 167.6° |
| Mixed term 2 | 1.7° | 168.6° |
| Outer-eccentricity term | 182.3° | 201.4° |

**Interpretation:** the Planet V / Planet VI pair is a strong 5:2 mean-motion resonance candidate. The bounded critical-angle behaviour is consistent with resonant libration over the tested interval.

This is stronger evidence than the original period-ratio screen, but it is not yet a final long-term classification. The integration should be extended to at least 100,000 years and tested under small perturbations to initial conditions before the resonance is treated as robust.

---

## 4. PLANET VII / PLANET VIII — NEAR-2:1 CANDIDATE

The initial Keplerian period ratio is approximately 1.96290, near 2:1.

The two first-order eccentricity-type critical angles were tracked:

- `2λ₈ − λ₇ − ϖ₇`
- `2λ₈ − λ₇ − ϖ₈`

### Results

Both angles circulated through more than a full 360° cycle during the 10,000-year test. Their unwrapped net changes were approximately 488° and 499° respectively. The qualitative result was consistent between both timesteps.

**Interpretation:** the Planet VII / Planet VIII pair is near the 2:1 period commensurability but was not trapped in the tested 2:1 resonance during this 10,000-year integration.

A longer test could reveal slow or intermittent behaviour, but the present evidence does not support calling this pair resonant.

---

## 5. CONVERGENCE AND LIMITATIONS

The 0.5-day and 0.25-day runs produced very similar resonant-angle ranges and classifications:
- Planet V / VI: bounded, libration-like 5:2 behaviour.
- Planet VII / VIII: circulating 2:1 critical angles.

Limitations:
- The model is Newtonian and uses point masses.
- The Moon and planetary satellites are omitted.
- No tides, relativistic corrections or small-body perturbations are included.
- The 10-day saved-output interval is adequate for the slow resonant angles in this first pass, but finer output should be used for detailed libration-frequency analysis.
- A 10,000-year bounded interval does not prove indefinite stability or exclude slow chaotic diffusion.

---

## 6. CONCLUSION

Current classification:

| Pair | Result |
|---|---|
| Planet V / Planet VI | Strong 5:2 resonance candidate; tested critical angles show bounded libration-like behaviour |
| Planet VII / Planet VIII | Near 2:1 commensurability; tested critical angles circulate, so resonance not supported in this run |

The 5:2 result is promising and may be retained as a deliberate feature of the proposed planetary architecture, subject to the longer validation tests. No orbital parameters are changed by this report.

---

## 7. NEXT TESTS

1. Extend the 5:2 test to 100,000 years or longer.
2. Repeat with small changes to initial orbital phases and eccentricities.
3. Check the full range of possible resonant and inclination-type critical angles.
4. Add the Moon and major satellites in a separate nested integration.
5. Compare with an independent high-accuracy or symplectic integrator.
6. Examine whether the resonance remains intact after including the Moon and satellite systems.

---

## 8. METHOD REFERENCE

- MNRAS, *Dynamic portrait of the planetary 2/1 mean-motion resonance*: https://academic.oup.com/mnras/article/387/2/747/1023758
- MNRAS, *A fast method to identify mean motion resonances*: https://academic.oup.com/mnras/article/477/3/3383/4931779

These sources describe resonance identification through critical-angle behaviour. They do not validate the fictional orbital parameters.

# EARTH-2319 — OUTER-PLANET RESONANCE CANDIDATE ANALYSIS

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS ANALYSIS — PROPOSAL  
**Canon status:** NOT APPROVED — Creator review pending

---

## 1. PURPOSE

Identify orbital period relationships that deserve a formal mean-motion resonance test. A near-integer period ratio is only a screening clue. A true resonance requires the relevant resonant angle to librate around a bounded value rather than circulate through all angles.

The period ratios below use the current proposed semi-major axes around a one-solar-mass star.

---

## 2. CANDIDATE PERIOD RATIOS

| Pair | Outer / inner period ratio | Nearby rational ratio | Difference |
|---|---:|---:|---:|
| Planet V / Planet VI | 2.50843 | 5:2 = 2.50000 | +0.00843 |
| Planet VII / Planet VIII | 1.96290 | 2:1 = 2.00000 | −0.03710 |
| Planet VI / Planet VII | 2.82843 | No strong low-order candidate selected | — |

### Interpretation

- Planet V / Planet VI is close enough to 5:2 to warrant a dedicated test.
- Planet VII / Planet VIII is near 2:1, but the offset is larger; it remains a lower-confidence candidate.
- Planet VI / Planet VII has no obvious low-order ratio selected by this quick scan.

These ratios are calculated from the provisional Keplerian periods. The actual osculating periods vary during the multi-planet integration.

---

## 3. RESONANT ANGLES TO TEST

Let:
- `λ` = mean longitude = mean anomaly + longitude of periapsis.
- `ϖ` = longitude of periapsis.
- Subscripts `in` and `out` identify the inner and outer planet.

### Planet V / Planet VI: 5:2 candidate

The resonance is third order. A representative eccentricity-type critical angle is:

`φ = 5 λ_out − 2 λ_in − 3 ϖ_in`

Other allowed combinations involving the periapsis longitudes should also be examined. Because the candidate is third order, its strength may be weak at the proposed eccentricities.

### Planet VII / Planet VIII: 2:1 candidate

The resonance is first order. Two representative eccentricity-type angles are:

`φ_in = 2 λ_out − λ_in − ϖ_in`

`φ_out = 2 λ_out − λ_in − ϖ_out`

The correct assessment requires checking whether either angle librates over a sufficiently long interval.

---

## 4. CURRENT RESULT — CANDIDATES ONLY

No resonant angle time series has yet been validated. Therefore:
- Neither pair is classified as resonant.
- No orbital parameters should be adjusted solely to force a resonance.
- The 10,000-year stability screening does not establish resonance or exclude slow chaotic diffusion.

A formal analysis should use a converged integration output containing positions and velocities at regular intervals, calculate osculating mean longitudes and periapsis directions, unwrap the critical angles, and test for libration versus circulation.

---

## 5. NEXT TEST

1. Extend or rerun the planetary integration while storing full state vectors at suitable output intervals.
2. Calculate the candidate critical angles for Planet V/VI and Planet VII/VIII.
3. Repeat with a smaller timestep and compare angle histories.
4. If an angle circulates, classify the pair as near-commensurate but not resonant in that integration.
5. If an angle librates robustly, estimate libration centre, amplitude and period.
6. Test sensitivity to small changes in initial orbital elements.

---

**Conclusion:** The current planetary architecture contains two interesting outer-planet period-ratio candidates. They remain unconfirmed. All parameters remain proposals pending creator review.

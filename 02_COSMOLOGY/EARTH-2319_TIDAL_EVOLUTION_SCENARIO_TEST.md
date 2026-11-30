# EARTH-2319 — TIDAL EVOLUTION SCENARIO TEST

**Department:** 02 — Cosmology  
**Status:** FIRST-ORDER NUMERICAL SENSITIVITY TEST — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Baseline:** 100-year leap-model J₂ lunar calibration  
**Purpose:** Quantify how uncertain tidal dissipation could change the Moon's orbit and Earth-2319's rotation, without pretending that an unknown ocean/interior response is already known.

---

## 1. BASELINE VALUES

This test uses the latest available J₂-calibrated reference values:

| Quantity | Value |
|---|---:|
| Earth-2319 mass | 0.88 Earth masses |
| Earth-2319 mean radius | 5,989 km |
| Mean solar day | 22 hours |
| Sidereal rotation period | Approximately 21 h 56 min 40.6 s |
| Illustrative moment-of-inertia factor | 0.33 |
| Moon mass | 0.0123 Earth masses |
| Lunar semi-major axis | 376,706.18 km |
| Lunar eccentricity | 0.055 |
| Mean lunar sidereal period | Approximately 27.9253 Earth-standard days |
| Planetary axial tilt | 23.5° |
| Provisional J₂ | 0.00122 |

The 0.33 moment-of-inertia factor is an illustrative Earth-like internal-structure assumption. It is not calculated from a detailed Earth-2319 interior model.

---

## 2. DIRECTION OF TIDAL TRANSFER

Earth-2319 rotates once relative to the stars in about 21.94 hours, while the Moon orbits in about 27.93 Earth-standard days.

The planet therefore rotates much faster than the Moon orbits. In a conventional prograde tidal configuration, the tidal bulge is carried ahead of the Moon. The torque transfers angular momentum from planetary spin to the lunar orbit:
- The Moon gradually moves outward.
- The planet's spin gradually slows.
- The lunar orbital period gradually increases.

This is the expected sign of the effect for the assumed prograde, fast-spinning configuration. The exact rate depends on the frequency-dependent tidal response of the oceans and solid planet.

---

## 3. PARAMETER UNCERTAINTY

The dominant unknown is the effective tidal dissipation, commonly represented in a simplified model by the ratio k₂/Q:
- k₂: degree-two tidal Love number, describing the body's deformational response.
- Q: effective tidal quality factor, describing energy dissipation.

Earth-2319's ocean basins, continental arrangement, seafloor depth, interior structure and tidal resonances are not yet modelled. Copying Earth's present-day effective dissipation as if it were known would be unjustified.

Instead, this test uses three illustrative values:

| Scenario | Illustrative k₂/Q | Interpretation |
|---|---:|---|
| Weak dissipation | 0.0025 | One-tenth of the Earth-like reference case |
| Earth-like reference | 0.025 | Scale comparison only; not a prediction |
| Strong dissipation | 0.1000 | Four times the Earth-like reference case |

These are sensitivity brackets, not selected physical properties or guaranteed bounds.

---

## 4. FIRST-ORDER RECESSION MODEL

For a rapidly rotating planet and a low-eccentricity leading-order equilibrium-tide approximation, the outward migration rate scales approximately as:

da/dt ∝ (k₂/Q) × (Mmoon/Mplanet) × Rplanet⁵ × a^(-11/2)

The normalisation used here is the same simplified scaling documented in the companion Oblateness and Tidal Sensitivity report. It reproduces the order-of-magnitude estimate of about 3.3 cm/year for the Earth-like reference k₂/Q = 0.025.

Because the rate decreases as the Moon moves outward, the distance estimates below use the integrated leading-order scaling:

a(t) = a₀ × [1 + (13/2)(v₀t/a₀)]^(2/13)

where v₀ is the scenario's initial recession rate.

This is a controlled sensitivity calculation, not a full constant-time-lag or frequency-dependent tidal integration. It holds lunar eccentricity and the effective k₂/Q parameter fixed, and neglects solar tidal torques and detailed ocean resonances.

---

## 5. SCENARIO RESULTS

### Initial outward migration

| Scenario | Initial recession |
|---|---:|
| Weak dissipation | 0.00330 m/year (0.33 cm/century) |
| Earth-like reference | 0.03296 m/year (3.30 cm/year) |
| Strong dissipation | 0.13185 m/year (13.18 cm/year) |

### Integrated change in lunar semi-major axis

| Scenario | After 100 years | After 10,000 years | After 1 million years |
|---|---:|---:|---:|
| Weak | 0.33 m | 33.0 m | 3.30 km |
| Earth-like reference | 3.30 m | 329.6 m | 32.95 km |
| Strong | 13.18 m | 1.32 km | 131.72 km |

The 100-year and 10,000-year changes are tiny relative to the current 376,706 km orbit. Over one million years, the stronger scenarios become materially different and the fixed-parameter approximation becomes increasingly uncertain.

### Approximate spin response under angular-momentum exchange

For a separate first-order check, the change in lunar orbital angular momentum was balanced against an Earth-2319 spin reservoir using I = 0.33MR². This assumes no external torque and holds lunar eccentricity fixed.

| Scenario | Approximate increase in solar rotation period after 10,000 years | Approximate increase after 1 million years |
|---|---:|---:|
| Weak | 0.0185 seconds | 1.85 seconds |
| Earth-like reference | 0.185 seconds | 18.50 seconds |
| Strong | 0.740 seconds | 73.98 seconds |

These are illustrative angular-momentum bookkeeping results, not a coupled spin–orbit tidal integration. The true response depends on changing dissipation, eccentricity, inclination, internal structure and the evolving ocean response.

---

## 6. CALENDAR CONSEQUENCES

1. The 33-local-day mean synodic month is a reference-epoch calibration, not a permanent value over geological time.
2. On 100-year timescales, the estimated tidal distance change is only metres or less across the tested scenarios. It is negligible for the present calendar calibration.
3. On 10,000-year timescales, even the Earth-like reference case changes the lunar semi-major axis by only about 330 metres in this model.
4. Over millions of years, the lunar phase period, nodal cycle, apsidal cycle and eclipse seasons can drift noticeably.
5. The solar leap-day rule is designed to track the seasonal year. It does not automatically keep civil months locked to every observed lunar conjunction.
6. The calendar and astronomical almanac should therefore be defined for a reference epoch and periodically recalibrated for long historical timespans if the story needs that level of precision.

---

## 7. WHAT THIS TEST DOES NOT ESTABLISH

- It does not determine Earth-2319's actual k₂ or Q.
- It does not model ocean-basin resonance or frequency-dependent dissipation.
- It does not include lunar internal dissipation.
- It does not include solar tides or all angular-momentum exchanges.
- It does not evolve eccentricity, inclination or the spin-axis direction.
- It is not a substitute for a coupled N-body + J₂ + tidal integration.
- It does not prove million-year or geological-time orbital stability.

---

## 8. RECOMMENDED NEXT NUMERICAL MODEL

The next full integration should:
1. Retain the 100-year J₂ model as the baseline.
2. Implement at least three explicit tidal laws (constant-Q and constant-time-lag alternatives).
3. Test weak, Earth-like-reference and strong dissipation cases.
4. Track equal-and-opposite torque on planetary spin and lunar orbit.
5. Track orbital eccentricity and inclination rather than holding them fixed.
6. Include solar tidal perturbations.
7. Test sensitivity to moment-of-inertia factor and J₂.
8. Recalculate the lunar phase, node and apsidal cycles for each scenario.
9. Compare energy and total angular-momentum conservation.
10. Only then decide whether a particular tidal history is suitable for long historical or geological timelines.

---

## 9. CURRENT RECOMMENDATION

Use the J₂-calibrated 376,706.18 km lunar orbit as the present-era reference proposal. Do not bake a particular tidal dissipation value into canon yet.

The Earth-like reference scenario is useful as a middle comparison, but Earth-2319's very different oceans may produce a different effective response. Keep all three scenarios in the research record until the geography, ocean depths and planetary interior assumptions are developed.

**End of report.**

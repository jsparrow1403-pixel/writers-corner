# EARTH-2319 — OBLATENESS AND TIDAL SENSITIVITY

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS ANALYTIC SENSITIVITY REPORT — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Parent model:** 100-year leap-model full-system point-mass integration  
**Purpose:** Estimate the size of the omitted J₂ and tidal effects before deciding how to extend the numerical integrator.

---

## 1. WHY THIS TEST IS NEEDED

The 100-year lunar recalibration includes Newtonian point-mass gravity from the star, eight planets, Earth-2319 and the Moon. It does not include:
- Earth's equatorial bulge / gravitational J₂.
- Tidal deformation and dissipation in Earth-2319.
- Lunar tidal deformation.
- Long-term exchange of angular momentum between Earth-2319's spin and the Moon's orbit.

These effects should be added before using the model for long-term eclipse cycles or geological history.

---

## 2. FIRST-PASS EARTH-2319 J₂ ESTIMATE

The adopted Earth-2319 properties are:
- Mean radius: 5,989 km.
- Mass: 0.88 Earth masses.
- Mean solar day: 22 hours.
- Sidereal rotation period: approximately 21 h 56 min 40.6 s.

The dimensionless rotational parameter is:

q = ω²R³ / (GM)

Using Earth's present rotational parameter as a reference, Earth-2319's proposed faster spin and smaller radius / mass give an estimated q approximately **1.129 times Earth's value**.

If Earth-2319 has a similar dimensionless internal-structure response to Earth's, a first-pass hydrostatic estimate is:

**J₂ ≈ 0.00122**

This is not a measured or creator-approved value. J₂ depends on the planet's internal density distribution, rotation history, elasticity, possible non-hydrostatic structure and fluid redistribution. A different iron/silicate ratio or internal structure could change it.

---

## 3. J₂ CONTRIBUTION TO THE MOON'S PRECESSION

For a satellite orbiting an oblate central body, the leading secular J₂ terms are:

[
\dot{\Omega}_{J_2} =
-\frac{3}{2}nJ_2\left(\frac{R}{a}\right)^2
\frac{\cos i}{(1-e^2)^2}
]

[
\dot{\omega}_{J_2} =
\frac{3}{4}nJ_2\left(\frac{R}{a}\right)^2
\frac{5\cos^2 i-1}{(1-e^2)^2}
]

where n is lunar mean motion, R is the planet's reference radius, a is lunar semi-major axis, e is lunar eccentricity and i is lunar inclination to the planet's equator.

Important geometry correction: the Moon's 5.145° inclination in the current model is measured relative to the planetary orbital plane, not Earth-2319's equator. The proposed planetary axial tilt is 23.5°. The Moon's inclination to the equator therefore varies approximately between 18.355° and 28.645° as its node orientation changes relative to the tilted equator.

Using:
- J₂ = 0.00122 (illustrative estimate).
- R = 5,989 km.
- a = 376,706 km.
- e = 0.055.
- Equatorial inclination range = 18.355°–28.645°.

The approximate J₂-only secular contributions across that range are:

| Effect | Approximate range |
|---|---:|
| Nodal regression in the equatorial reference frame | −0.00208 to −0.00193° per Earth-standard year |
| Apsidal advance in the equatorial reference frame | +0.00385 to +0.00313° per Earth-standard year |

Compared with the 100-year point-mass model's measured ecliptic-reference rates (node ≈−20.0760°/year; apsidal line ≈+42.8570°/year), the J₂ terms remain very small in magnitude. However, they are defined in the equatorial frame. They must be vector-transformed into the inertial/ecliptic frame before being combined with the measured point-mass rates. The earlier simple addition of J₂ rates to the ecliptic rates is therefore withdrawn.

The exact effect requires the spin-axis pole orientation (not just the 23.5° tilt magnitude), the time evolution of that pole and a numerical integration with the J₂ acceleration. The azimuth of the spin axis relative to the reference ecliptic frame is still an open orbital-element input.

---

## 4. TIDAL EVOLUTION — WHAT WE CAN AND CANNOT FIX

Earth-2319's 22-hour rotation is much faster than the Moon's approximately 27.925-day sidereal orbital period. The planet therefore rotates faster than the Moon moves around it. In a conventional prograde tidal configuration, angular momentum is transferred from planetary spin to the lunar orbit, causing gradual outward lunar migration and gradual slowing of the planet's spin.

A simplified low-eccentricity, low-inclination, fast-spin tidal model has a leading dependence of the form:

[
\dot a \propto \frac{k_2}{Q}
\frac{M_{Moon}}{M_{planet}}
\left(\frac{R_{planet}}{a}\right)^5 an
]

where:
- k₂ is the degree-two tidal Love number.
- Q is the effective tidal quality factor.
- M is mass.
- R is radius.
- a is lunar semi-major axis.
- n is lunar mean motion.

The key uncertainty is **k₂/Q**. It depends on the planet's interior, oceans, seafloor geometry, tidal frequencies and resonance. Earth's present-day tidal dissipation is strongly influenced by its ocean basins; Earth-2319 has different continents and oceans, so copying Earth's Q would not be justified.

### Illustrative scenario only

If Earth-2319 were assigned the same effective k₂/Q ≈ 0.025 used in one simple present-Earth reference model, the simplified formula gives an indicative lunar recession rate of roughly **3.3 cm/year** at the current orbit.

This is not a prediction. It is a scale estimate under an Earth-like dissipation assumption. A different ocean resonance or interior response could make the actual rate substantially different.

At that illustrative rate:
- 100 years: only a few metres of orbital expansion.
- 10,000 years: a few hundred metres.
- 1 million years: a few tens of kilometres if the rate stayed constant.

The rate will not remain exactly constant because it depends strongly on lunar distance and the tidal response. These extrapolations are scale illustrations, not forecasts.

---

## 5. CONSEQUENCES FOR THE CALENDAR

Over a 100-year astronomical integration, tidal recession at a few centimetres per year would change the Moon's mean distance by only metres. This is negligible for the present 100-year 33-local-day calibration.

Over thousands to millions of years, tidal evolution can change:
- The Moon's sidereal and synodic periods.
- The Moon's eccentricity and inclination.
- Nodal and apsidal precession.
- Eclipse-season timing and frequency.
- The relationship between lunar phases and the civil month sequence.

Therefore, a fixed 33-local-day mean synodic cycle should be understood as the present-era calibration around the reference epoch, not a value guaranteed over geological time.

---

## 6. RECOMMENDED NUMERICAL IMPLEMENTATION

1. Adopt J₂ ≈ 0.00122 only as a sensitivity-test value, not canon.
2. Add the planet's axisymmetric J₂ potential to the Moon's acceleration.
3. Compare point-mass and J₂ integrations over 100 years using the same initial conditions and timestep sequence.
4. Test J₂ values over a range, for example 0.0008–0.0016, to reflect internal-structure uncertainty.
5. Add a separate tidal force model with explicit k₂/Q assumptions.
6. Run at least three tidal scenarios: weak dissipation, Earth-like effective dissipation and strong dissipation.
7. Track planetary spin angular momentum and lunar orbital angular momentum together.
8. Recalibrate the lunar mean synodic period only after deciding whether the reference epoch represents the present day of the fictional world's history or a long-term averaged state.

---

## 7. SCIENTIFIC REFERENCES

- NASA Goddard, *GDC Orbit Primer* — J₂ nodal-precession equation: https://science.nasa.gov/wp-content/uploads/2023/05/GDC_OrbitPrimer.pdf
- NASA Technical Reports Server, *The Precession of Satellites with Supplementary Inclinations*: https://ntrs.nasa.gov/api/citations/19910004157/downloads/19910004157.pdf
- Daher et al. (2021), *Long-Term Earth-Moon Evolution With High-Level Orbit and Ocean Tide Models*: https://web.stanford.edu/~fringer/publications/daher-etal-jgr-earth-2021.pdf
- *Tectonics on Early Earth Driven by Earth's Changing Shape During Tidal Recession of the Moon* (2025), simplified tidal recession model and parameter dependence: https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2025JB033676
- *Tides on the Moon: Theory and determination of dissipation* (2015): https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2014JE004755

These sources support the equations and known dependencies. They do not determine Earth-2319's actual J₂, k₂ or Q.

---

**End of report.**


## 8. FOLLOW-UP J₂ INTEGRATION RESULT

The provisional J₂=0.00122 case has now been integrated for 100 years with an explicit spin-axis convention (north pole tilted 23.5° toward +90° solar longitude at the reference epoch). The Moon retunes to approximately 376,706.18 km and retains a 30.2499999-Earth-day mean synodic interval. Matched 9-minute point-mass and J₂ runs show ecliptic-reference nodal regression changing from −20.07597°/year to −20.07758°/year, and apsidal advance from +42.86472°/year to +42.86603°/year. See [J₂ Integration and Lunar Recalibration](EARTH-2319_J2_INTEGRATION_AND_LUNAR_RECALIBRATION.md). The spin-axis convention remains a proposal and tides are still excluded.


## 8. CORRECTION AND SUPERSEDING SCENARIO TEST

The earlier illustrative estimate in Section 4 of approximately 3.3 cm/year was quoted using a simplified scaling that did not consistently specify the spin-to-orbit frequency factor and a physically defined k₂/Q normalisation. It must not be read as a derived Earth-2319 recession prediction or as a uniquely specified k₂/Q value. The later [Tidal Evolution Scenarios and Long-Term Calendar Sensitivity](EARTH-2319_TIDAL_EVOLUTION_SCENARIOS_AND_LONG_TERM_CALENDAR_SENSITIVITY.md) deliberately defines weak, moderate and strong cases by their assumed present-epoch recession rates and documents the angular-momentum bookkeeping assumptions. Use that later scenario report for current sensitivity comparisons. A physical k₂/Q and coupled tidal law remain unresolved until ocean basins, seafloor geometry and interior structure are specified.

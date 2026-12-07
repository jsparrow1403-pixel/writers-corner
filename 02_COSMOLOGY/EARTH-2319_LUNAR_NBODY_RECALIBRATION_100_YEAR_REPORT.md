# HISTORICAL — EARTH-2319 100-YEAR LUNAR RECALIBRATION (PRE-MODEL-B)

**Department:** 02 — Cosmology  

> **IMPORTANT — DO NOT USE AS ACTIVE MODEL B EVIDENCE.** This archived run used Earth-2319 = **0.88 Earth masses**, whereas the active Model B register uses **0.64 Earth masses**. It also used a Moon mass of 0.0123 Earth masses rather than the active proposed 0.007872 Earth masses (0.0123 of Earth-2319's mass). Therefore the reported 376,706 km lunar orbit, 33-day synodic calibration, precession rates, sector crossing tables and 100-year apparent solar-year result are historical outputs for a different mass model. They must not be used as validated Model B values. The report is preserved for provenance only. A new Model B integration must be generated from the active manifest and archived source before any full-system lunar or calendar calibration is accepted.
**Status:** SUPERSEDED HISTORICAL REPORT — NOT VALID FOR ACTIVE MODEL B  
**Canon status:** NOT APPROVED — creator review pending  
**Historical model:** Newtonian point-mass integration using a pre-Model-B Earth-2319 mass  
**Integrator:** Fixed-step velocity-Verlet / leapfrog  
**Purpose:** Recalibrate the lunar orbit for the revised leap-year model and test the 33-local-day mean synodic target.

---

## 1. EXECUTIVE RESULT

A new 100-Earth-standard-year integration was performed using the revised Earth-2319 orbital architecture.

The recalibrated lunar semi-major axis is approximately:

**376,706 km**

At a 0.00625-Earth-day integration timestep (9 minutes), the measured mean new-Moon-to-new-Moon interval over 1,207 lunations was:

**30.2499996 Earth-standard days = 32.9999996 local solar days**

This matches the 33-local-day target to within a fraction of a second in the finite numerical sample.

This is a new full-system point-mass recalibration. It supersedes the earlier 376,681 km lunar calibration for the revised 0.99629-AU Earth-2319 orbit.

---

## 2. UPDATED EARTH-2319 ORBIT

The 100-year model compared the mean apparent geocentric solar-longitude cycle with the selected calendar-year target.

| Quantity | Value |
|---|---:|
| Star mass | 1.00 solar mass |
| Earth-2319 semi-major axis | **0.996290 AU** |
| Eccentricity | 0.0167 |
| Mean orbital distance | Approximately 149.043 million km |
| Periapsis | Approximately 146.554 million km |
| Apoapsis | Approximately 151.532 million km |
| Mean apparent solar-longitude cycle, 100-year model | 363.221996 Earth-standard days |
| Equivalent local solar days | 396.242177 |
| Target mean year | 396.2422 local days |

The 0.996290-AU value was tuned so that the 100-year model's mean apparent solar-longitude cycle closely matches the 363.2220167-Earth-day first-order target.

The 100-year average differed from the target by approximately 0.000021 Earth-standard day (about 1.8 seconds per year). This is within the resolution of the present simplified model and chosen sampling. It should not be interpreted as a final high-precision tropical-year solution because axial/equinox precession is not included.

### Stellar irradiance

For a one-solar-luminosity star, the mean top-of-atmosphere irradiance at 0.996290 AU is approximately **1.00746 times Earth's present solar constant**.

---

## 3. MODEL CONFIGURATION

The integration included ten point masses:
1. Central star.
2. Planet I.
3. Planet II.
4. Earth-2319.
5. Planet IV.
6. Planet V.
7. Planet VI.
8. Planet VII.
9. Planet VIII.
10. Earth-2319's Moon.

Inputs were taken from the current proposed planetary mass and orbital-element registers:
- Star: 1.00 solar mass.
- Earth-2319: 0.88 Earth masses.
- Moon: 0.0123 Earth masses.
- Other planet masses and initial orbital elements: as recorded in the planetary data and orbital-element register.
- Moon initial eccentricity: 0.055.
- Moon initial inclination: 5.145° to the planetary reference plane.
- Initial lunar node: 0°.
- Initial argument of periapsis: 90°.
- Initial mean anomaly: 276.299357°.
- Reference epoch: northern vernal equinox, near new Moon.

The system was initialized from the documented osculating elements, converted to Cartesian states, then shifted to the total-system barycentre.

### Numerical settings

| Test | Timestep | Duration | Output interval |
|---|---:|---:|---:|
| Coarse convergence | 0.025 day | 100 years | 0.25 day |
| Intermediate convergence | 0.0125 day | 100 years | 0.25 day |
| Fine calibration | 0.00625 day | 100 years | 0.25 day |

The final lunar semi-major axis was selected using the fine 9-minute timestep. This is a fixed-step Newtonian point-mass integration, not a JPL-grade ephemeris.

---

## 4. LUNAR CALIBRATION AND CONVERGENCE

At the final calibrated semi-major axis of approximately 376,706 km:

| Timestep | Mean synodic interval | Standard deviation |
|---|---:|---:|
| 0.025 day (36 minutes) | Approximately 30.2501 Earth days | Approximately 0.1810 day |
| 0.0125 day (18 minutes) | Approximately 30.2501 Earth days | Approximately 0.1810 day |
| 0.00625 day (9 minutes) | **30.2499996 Earth days** | **0.1810208 day** |

Fine-timestep interval statistics across 1,207 sampled lunations:

| Statistic | Result |
|---|---:|
| Mean | 30.2499996 Earth days |
| Mean in local-day units | 32.9999996 |
| Standard deviation | 0.1810208 Earth days |
| Shortest sampled interval | 29.9425079 Earth days |
| Longest sampled interval | 30.6243311 Earth days |
| Number of lunations | 1,207 |

The actual lunations vary. A 33-local-day mean does not mean every lunation is 33 local days. The civil calendar must preserve observed phase timing separately from the common-year/leap-year structure.

---

## 5. SIDEREAL, DRACONIC AND ANOMALISTIC PERIODS

The same 100-year integration was used to measure the Moon's geocentric longitude cycles and osculating orbital-plane changes.

| Quantity | Measured / derived result |
|---|---:|
| Mean geocentric sidereal-longitude cycle | Approximately 27.9253 Earth-standard days |
| Mean sidereal-longitude cycle in local-day units | Approximately 30.4640 |
| Mean nodal regression rate | −20.0760° per Earth-standard year |
| Nodal regression period | Approximately 17.9319 Earth-standard years |
| Mean inertial apsidal advance rate | +42.8570° per Earth-standard year |
| Apsidal precession period | Approximately 8.4000 Earth-standard years |
| Derived draconic month | Approximately 27.8067 Earth-standard days |
| Derived eclipse year | Approximately 344.1372 Earth-standard days |
| Derived anomalistic month | Approximately 28.1818 Earth-standard days |

The nodal rate is retrograde (negative); the apsidal line advances prograde (positive).

These are model-dependent mean rates from the 100-year point-mass integration. The derived eclipse year uses the measured mean nodal regression and the 100-year mean apparent solar-longitude cycle. They are improved over the earlier analytic carry-forward estimate but still exclude oblateness, tides and relativistic effects.

---

## 6. FIRST-ORBIT MOON CROSSINGS OF THE 27 UNNAMED SECTORS

The Moon's initial geocentric ecliptic longitude is approximately 0° at the reference new-Moon epoch. The first 27 boundary crossings were interpolated from the 100-year integration sampled every 0.25 Earth-standard day. Times below are converted to 22-hour local-day units.

| Boundary | Longitude | Elapsed local days | Approximate civil timestamp |
|---:|---:|---:|---|
| 01 | 13°20′ | 1.1243 | Y1-D002 02:44 |
| 02 | 26°40′ | 2.2226 | Y1-D003 04:54 |
| 03 | 40°00′ | 3.2987 | Y1-D004 06:34 |
| 04 | 53°20′ | 4.3566 | Y1-D005 07:51 |
| 05 | 66°40′ | 5.4000 | Y1-D006 08:48 |
| 06 | 80°00′ | 6.4330 | Y1-D007 09:32 |
| 07 | 93°20′ | 7.4592 | Y1-D008 10:06 |
| 08 | 106°40′ | 8.4822 | Y1-D009 10:37 |
| 09 | 120°00′ | 9.5054 | Y1-D010 11:07 |
| 10 | 133°20′ | 10.5327 | Y1-D011 11:43 |
| 11 | 146°40′ | 11.5677 | Y1-D012 12:29 |
| 12 | 160°00′ | 12.6147 | Y1-D013 13:31 |
| 13 | 173°20′ | 13.6781 | Y1-D014 14:55 |
| 14 | 186°40′ | 14.7624 | Y1-D015 16:46 |
| 15 | 200°00′ | 15.8721 | Y1-D016 19:11 |
| 16 | 213°20′ | 17.0111 | Y1-D018 00:15 |
| 17 | 226°40′ | 18.1817 | Y1-D019 04:00 |
| 18 | 240°00′ | 19.3849 | Y1-D020 08:28 |
| 19 | 253°20′ | 20.6190 | Y1-D021 13:37 |
| 20 | 266°40′ | 21.8783 | Y1-D022 19:19 |
| 21 | 280°00′ | 23.1544 | Y1-D024 03:24 |
| 22 | 293°20′ | 24.4357 | Y1-D025 09:35 |
| 23 | 306°40′ | 25.7094 | Y1-D026 15:36 |
| 24 | 320°00′ | 26.9633 | Y1-D027 21:12 |
| 25 | 333°20′ | 28.1874 | Y1-D029 04:07 |
| 26 | 346°40′ | 29.3753 | Y1-D030 08:15 |
| 27 / return to 0° | 360° | 30.5247 | Y1-D031 11:33 |

The uneven crossing intervals are expected. The Moon's angular speed changes along its eccentric orbit, and solar/planetary perturbations alter the exact crossing times. The same 27 divisions are shared by all celestial bodies, but each body has its own crossing schedule.

No sector names or cultural interpretations are assigned.

---

## 7. SOLAR-SECTOR CROSSINGS — FIRST YEAR

The same numerical integration provides a first-year apparent geocentric solar-longitude crossing list. These values are close to the first-order Keplerian results.

| Boundary | Solar longitude | Elapsed local days | Approximate civil timestamp |
|---:|---:|---:|---|
| 01 | 13°20′ | 14.6238 | Y1-D015 13:43 |
| 02 | 26°40′ | 29.3632 | Y1-D030 07:59 |
| 03 | 40°00′ | 44.2090 | Y1-D045 04:36 |
| 04 | 53°20′ | 59.1641 | Y1-D060 03:37 |
| 05 | 66°40′ | 74.1993 | Y1-D075 04:23 |
| 06 | 80°00′ | 89.3114 | Y1-D090 06:51 |
| 07 | 93°20′ | 104.4595 | Y1-D105 10:07 |
| 08 | 106°40′ | 119.6338 | Y1-D120 13:57 |
| 09 | 120°00′ | 134.7915 | Y1-D135 17:25 |
| 10 | 133°20′ | 149.9180 | Y1-D150 20:12 |
| 11 | 146°40′ | 164.9795 | Y1-D165 21:33 |
| 12 | 160°00′ | 179.9597 | Y1-D180 21:07 |
| 13 | 173°20′ | 194.8421 | Y1-D195 18:32 |
| 14 | 186°40′ | 209.6117 | Y1-D210 13:27 |
| 15 | 200°00′ | 224.2736 | Y1-D225 06:01 |
| 16 | 213°20′ | 238.8161 | Y1-D239 17:57 |
| 17 | 226°40′ | 253.2631 | Y1-D254 05:47 |
| 18 | 240°00′ | 267.6112 | Y1-D268 13:27 |
| 19 | 253°20′ | 281.8921 | Y1-D282 19:38 |
| 20 | 266°40′ | 296.1174 | Y1-D297 02:35 |
| 21 | 280°00′ | 310.3139 | Y1-D311 06:54 |
| 22 | 293°20′ | 324.5103 | Y1-D325 11:14 |
| 23 | 306°40′ | 338.7215 | Y1-D339 15:52 |
| 24 | 320°00′ | 352.9862 | Y1-D353 21:42 |
| 25 | 333°20′ | 367.3101 | Y1-D368 06:49 |
| 26 | 346°40′ | 381.7268 | Y1-D382 15:59 |
| 27 / return to 0° | 360° | 396.2398 | Y2-D001 05:17 |

The next vernal-equinox-like longitude crossing occurs approximately 0.0022 local day before the 396.2422-day target because this table is sampled from the numerical model and uses a fixed ecliptic reference plane. The residual is around 3 minutes. Axial/equinox precession and a more precise time standard are still required for a final tropical calendar.

---

## 8. WHAT THIS 100-YEAR MODEL ESTABLISHES

Within the stated point-mass model, it establishes:
- A new lunar semi-major-axis calibration near 376,706 km for the revised planetary architecture.
- A 100-year mean synodic interval matching 33 local days to numerical precision.
- A distribution of real lunation lengths rather than a false assumption of identical months.
- Updated nodal and apsidal precession rates.
- Updated draconic, anomalistic and eclipse-year estimates.
- First-year lunar and solar crossings through the shared unnamed 27-sector grid.

It does **not** establish:
- Geological-time stability.
- Effects of Earth-2319's oblateness or tidal dissipation.
- Lunar recession or long-term change in the Moon's orbit.
- A precision apparent ephemeris with light-time, aberration and relativistic corrections.
- Exact eclipse visibility or magnitude.
- The final tropical year after axial/equinox precession.
- Any causal relationship between celestial sectors and rainfall.

---

## 9. NEXT REQUIRED TESTS

1. Add Earth-2319's oblateness and estimate its contribution to lunar nodal/apsidal precession.
2. Add tidal dissipation and lunar recession as a separate long-term sensitivity model.
3. Extend the revised lunar integration to 1,000 and 10,000 years with timestep convergence.
4. Calculate apparent eclipse contacts, magnitudes and visibility from the updated lunar orbit.
5. Regenerate the complete common-year and leap-year ephemeris datasets.
6. Calculate all planetary geocentric longitudes, latitudes, stations and retrograde loops against the same unnamed grid.
7. Add axial/equinox precession to distinguish the true tropical year from the sidereal orbital period.

---

## 10. REPRODUCIBILITY AND LIMITATIONS

The model uses the proposed masses and osculating elements in the repository, transformed to Cartesian initial conditions and shifted to the system barycentre. Newtonian mutual gravity is integrated with a fixed-step velocity-Verlet/leapfrog method. The Moon is treated as a point mass; all bodies are point masses.

The reported lunar phase statistics are based on geocentric projected ecliptic longitude differences between Moon and star. The sector crossings use geocentric ecliptic longitude of the Moon or star. Event times are linearly interpolated between output samples separated by 0.25 Earth-standard day.

The model does not include oblateness, tides, relativity, solar radiation pressure, light-time or aberration. The results are reproducible within this simplified model and should be labelled accordingly.

**End of report.**


## 11. FIRST-YEAR ASTRONOMICAL TURNING-POINTS AND SEASON INTERVALS

Using the same 100-year numerical model and the fixed reference ecliptic plane, the first-year apparent solar longitude crosses 90°, 180°, 270° and 360° at approximately:

| Solar longitude | Approximate civil timestamp | Elapsed local days |
|---:|---|---:|
| 90° | Y1-D101 14:44 | 100.6698 |
| 180° | Y1-D203 05:16 | 202.2394 |
| 270° | Y1-D300 14:41 | 299.6673 |
| 360° / return to reference direction | Y2-D001 05:17 | 396.2398 |

The corresponding first-year interval durations are approximately:
- 0° to 90°: 100.6698 local days.
- 90° to 180°: 101.5697 local days.
- 180° to 270°: 97.4279 local days.
- 270° to 360°: 96.5726 local days.

These are solar-longitude quarter points in the fixed reference plane. They correspond to equinox/solstice-like markers only after the axial orientation and equinox reference are fully defined. The current model does not include axial/equinox precession.

The candidate 100/100/98/98-day civil blocks remain a close but imperfect fit. Their cumulative boundaries (100, 200, 298, 396) differ from the first-year solar-longitude markers (100.670, 202.239, 299.667, 396.240) by approximately −0.670, −2.239, −1.667 and −0.240 local days respectively. This is acceptable as a provisional civil calendar but should not be mistaken for exact astronomical season boundaries.


## 12. OBLATENESS AND TIDAL FOLLOW-UP

A companion [Oblateness and Tidal Sensitivity Report](EARTH-2319_OBLATENESS_AND_TIDAL_SENSITIVITY.md) estimates an illustrative J₂ ≈0.00122 under an Earth-like internal-structure assumption. Since the Moon's 5.145° inclination is measured to the orbital plane while the planet's equator is tilted 23.5°, the J₂-only secular rates must be evaluated in the equatorial frame (approximate nodal range −0.00208 to −0.00193°/year; apsidal +0.00385 to +0.00313°/year). These cannot be directly added to the ecliptic-reference point-mass rates without transforming the spin-axis orientation. Tidal dissipation remains parameter-sensitive; no Q or k₂ value is selected. The current 100-year point-mass calibration is the baseline for the next J₂ and tidal integrations.


## 13. J₂ FOLLOW-UP

The companion [J₂ Integration and Lunar Recalibration](EARTH-2319_J2_INTEGRATION_AND_LUNAR_RECALIBRATION.md) adds a provisional J₂=0.00122 and a stated spin-axis pole orientation. The Moon retunes from approximately 376,706.05 km in the point-mass model to approximately 376,706.18 km in the J₂ model, with the mean synodic interval still matching 33 local days. Tides remain excluded.

# EARTH-2319 — LEAP-YEAR RECALCULATION AND 27-SECTOR CROSSINGS

**Department:** 02 — Cosmology  
**Status:** FIRST-ORDER ANALYTIC RECALCULATION — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Purpose:** Recalculate the immediate calendar, solar-sector, lunar-cycle and planetary synodic consequences of the 396.2422-local-day mean year. This is an analytic Keplerian update, not a new full N-body integration.

---

## 1. REVISED WORKING INPUTS

| Parameter | Working value |
|---|---:|
| Mean local solar day | 22 hours |
| Common civil year | 396 local days |
| Leap civil year | 397 local days |
| Mean astronomical/tropical-year target | 396.2422 local days |
| Mean year in hours | 8,717.3284 hours |
| Mean year in Earth-standard days | 363.2220167 days |
| Star mass / luminosity | 1.00 solar |
| Earth-2319 eccentricity | 0.0167 |
| Earth-2319 semi-major axis | 0.996295 AU (first-order Keplerian) |
| Earth-2319 longitude of periapsis | 102° (provisional) |
| Reference epoch | Northern vernal equinox; apparent star longitude 0° |

The 396.2422 value is the selected calendar design target. The true seasonal year in a full dynamical model must be derived from the precessing equinox reference, rather than assumed exactly equal to the sidereal orbital period.

---

## 2. LEAP-CYCLE ARITHMETIC

The proposed 128-year rule inserts one intercalary day every fourth year except the 128th year of each cycle.

- Common year: 396 days.
- Leap year: 397 days.
- Leap days per 128-year cycle: 31.
- Total civil days: 128 × 396 + 31 = 50,719.
- Mean civil year: 50,719 / 128 = 396.2421875 days.
- Target mean year: 396.2422 days.
- Difference: 0.0000125 day/year, or 0.0016 day per 128-year cycle.
- Accumulated difference per cycle: approximately 2 minutes 6.7 seconds.

The leap day is outside the twelve ordinary months in this proposal. The regular month lengths remain 2 × 32, 8 × 33 and 2 × 34 days.

The leap day must be placed at a defined point in the civil year in the final calendar. This report does not assign it a cultural name.

---

## 3. REVISED SIDEREAL ROTATION

The 22-hour local day is the mean solar day. For a prograde rotation:

1 / P_sidereal = 1 / P_solar_day + 1 / P_orbital_year

Using 22 hours and 363.2220167 Earth-standard days gives a sidereal rotation period of approximately **21 h 56 min 40.6 s**.

This is a first-order mean value. Short-term solar-day variation caused by orbital eccentricity and axial geometry is not represented by a perfectly constant physical rotation.

---

## 4. LUNAR PERIOD — ANALYTIC FIRST-ORDER RECALCULATION

Retaining the target synodic phase interval of 33 local days:

- Target synodic period = 33 × 22 h = 726 h = 30.25 Earth-standard days.
- Revised orbital period = 363.2220167 Earth-standard days.
- Required mean sidereal lunar period from the synodic relation:

1 / P_synodic = 1 / P_sidereal − 1 / P_year

Therefore:

**P_sidereal ≈ 27.9243899 Earth-standard days**, or approximately **30.4630 local-day units**.

The earlier point-mass integration calibrated 376,681 km against the old 363.000-day year. Scaling that historical calibration by the Keplerian period ratio gives an indicative two-body-equivalent distance of approximately **376,693 km**.

**This is not a new N-body calibration.** It is only a first-order estimate. The old 376,681 km full-system result remains historical. A new integration including the star, all eight planets, Earth-2319 and Moon is required to tune the lunar semi-major axis and verify the 33-local-day mean phase target under the revised orbit.

The lunar nodal and apsidal rates also require a new integration; they must not be silently carried forward as final values.

---

## 5. UPDATED FIRST-ORDER ECLIPSE CYCLE ESTIMATE

For a sensitivity estimate only, retain the earlier model's nodal regression period of 17.9114 Earth-standard years (365.25-day reference years), and combine it with the revised 363.2220167-day orbital year.

| Quantity | Updated first-order estimate |
|---|---:|
| Nodal regression period | 6,542.14 Earth-standard days (carried forward, not re-integrated) |
| Eclipse year | 344.12 Earth-standard days |
| Eclipse year in local-day units | 375.40 |
| Separation between eclipse-season centres | 172.06 Earth-standard days |
| Separation in local-day units | 187.70 |

This is an update of the earlier approximate cycle arithmetic, not a new eclipse prediction. Exact eclipse opportunities, magnitude, path and local visibility require a new lunar integration and apparent-position calculation.

---

## 6. UPDATED ASTRONOMICAL SEASON DURATIONS

The former first-pass season intervals were calculated for a 396.000-local-day orbital year. If the same eccentricity and periapsis orientation are retained, the mean-anomaly fractions are unchanged and the durations scale by:

396.2422 / 396 = 1.000611616...

Updated first-order durations:

| Northern-hemisphere astronomical interval | Duration (local days) |
|---|---:|
| Spring | 100.672 |
| Summer | 101.572 |
| Autumn | 97.430 |
| Winter | 96.569 |
| **Total** | **396.242** |

These intervals assume the same provisional orbital orientation and use the earlier season values as the starting calculation. They must be regenerated from the final tropical-year model after axial/equinox precession is defined.

### Four-block civil-calendar fit

The proposed 3-month blocks remain:
- Block A: 33 + 33 + 34 = 100 days.
- Block B: 33 + 33 + 34 = 100 days.
- Block C: 32 + 33 + 33 = 98 days.
- Block D: 32 + 33 + 33 = 98 days.

| Boundary | Civil block cumulative day | Astronomical boundary cumulative day | Civil minus astronomical |
|---|---:|---:|---:|
| A | 100 | 100.672 | −0.672 |
| B | 200 | 202.244 | −2.244 |
| C | 298 | 299.674 | −1.674 |
| D | 396 | 396.242 | −0.242 |

The blocks are a convenient approximation, not exact season boundaries. The vernal equinox advances by approximately 0.2422 local day relative to the 396-day common-year boundary each common year. Leap days compensate for this accumulated drift.

---

## 7. THE 27 UNNAMED EQUAL-LONGITUDE SECTORS — SOLAR CROSSINGS

The ecliptic is divided into 27 equal longitude sectors, each 13°20′ (13.333333°). The sectors are strictly coordinate intervals for this calculation. No traditional names, symbolic meanings or cultural interpretations are assigned here.

At the reference epoch, the apparent star longitude is 0°. The solar longitude crossings are calculated from the planet's Keplerian orbit using:
- eccentricity 0.0167,
- longitude of periapsis 102°,
- reference true anomaly 78° at the epoch,
- mean year 396.2422 local days,
- local day = 22 hours.

The crossing times are geometric solar-longitude times measured from the reference equinox. The time column is approximate local civil time from the start of the corresponding day, assuming a fixed 22-hour mean solar day.

| Boundary crossed | Solar longitude | Elapsed local days | Approximate civil timestamp |
|---:|---:|---:|---|
| 01 | 13°20′ | 14.624 | Y1-D015 13:44 |
| 02 | 26°40′ | 29.362 | Y1-D030 07:58 |
| 03 | 40°00′ | 44.211 | Y1-D045 04:39 |
| 04 | 53°20′ | 59.163 | Y1-D060 03:35 |
| 05 | 66°40′ | 74.202 | Y1-D075 04:27 |
| 06 | 80°00′ | 89.310 | Y1-D090 06:50 |
| 07 | 93°20′ | 104.463 | Y1-D105 10:11 |
| 08 | 106°40′ | 119.633 | Y1-D120 13:56 |
| 09 | 120°00′ | 134.794 | Y1-D135 17:28 |
| 10 | 133°20′ | 149.918 | Y1-D150 20:12 |
| 11 | 146°40′ | 164.981 | Y1-D165 21:35 |
| 12 | 160°00′ | 179.961 | Y1-D180 21:08 |
| 13 | 173°20′ | 194.842 | Y1-D195 18:31 |
| 14 | 186°40′ | 209.613 | Y1-D210 13:30 |
| 15 | 200°00′ | 224.272 | Y1-D225 05:58 |
| 16 | 213°20′ | 238.818 | Y1-D239 18:00 |
| 17 | 226°40′ | 253.261 | Y1-D254 05:44 |
| 18 | 240°00′ | 267.613 | Y1-D268 13:29 |
| 19 | 253°20′ | 281.891 | Y1-D282 19:37 |
| 20 | 266°40′ | 296.118 | Y1-D297 02:36 |
| 21 | 280°00′ | 310.316 | Y1-D311 06:57 |
| 22 | 293°20′ | 324.510 | Y1-D325 11:13 |
| 23 | 306°40′ | 338.725 | Y1-D339 15:57 |
| 24 | 320°00′ | 352.986 | Y1-D353 21:42 |
| 25 | 333°20′ | 367.314 | Y1-D368 06:54 |
| 26 | 346°40′ | 381.728 | Y1-D382 16:01 |
| 27 / return to 0° | 360° | 396.242 | Y2-D001 05:20 |

The sector crossing intervals are not all equal in time. Earth's orbital eccentricity makes the apparent solar longitude advance faster near periapsis and slower near apoapsis. The equal sectors are equal in angle, not equal in elapsed days.

This table is a first-order geometric solar crossing list. It is not an apparent ephemeris corrected for light-time, aberration, precession or perturbations.

---

## 8. PLANETARY SYNODIC PERIODS — REVISED YEAR

Using the revised Earth-2319 orbital period and the existing provisional orbital periods for the other planets:

| Planet | Provisional orbital period (Earth days) | Synodic period relative to Earth-2319 (Earth days) |
|---|---:|---:|
| I | 88.96 | 117.815 |
| II | 213.92 | 520.425 |
| IV | 684.48 | 773.890 |
| V | 4,331.15 | 396.471 |
| VI | 10,864.37 | 375.785 |
| VII | 30,729.09 | 367.567 |
| VIII | 60,318.08 | 365.423 |

These are ideal Keplerian conjunction-cycle estimates. They do not specify the exact dates or times of conjunctions, oppositions, stations or retrograde loops. Those require the full initial orbital elements and numerical ephemeris.

---

## 9. WHAT HAS BEEN RECALCULATED AND WHAT HAS NOT

### Recalculated analytically
- 396.2422-local-day target converted to hours and Earth-standard days.
- 128-year leap-cycle arithmetic.
- Sidereal rotation period from the revised solar day and year.
- Lunar sidereal period required for a 33-local-day synodic target.
- Indicative lunar distance scaling from the old calibration.
- First-order eclipse-year estimate using the old nodal rate as a sensitivity input.
- Astronomical season durations scaled to the revised year.
- 27 unnamed solar-longitude sector crossing times.
- Planetary synodic periods.

### Still requires new numerical integration
- Full star + eight planets + Earth-2319 + Moon N-body integration.
- New lunar semi-major-axis calibration and phase interval statistics.
- Updated lunar nodal and apsidal precession.
- New 100/1,000/10,000-year stability and sensitivity tests.
- Lunar sector crossings with eccentricity, inclination and perturbations.
- Exact solar/lunar eclipse events, magnitudes and visibility.
- Planetary station, conjunction, opposition and retrograde dates.
- Apparent-position corrections and navigation tables.
- Tropical-year correction after axial/equinox precession is defined.

The previous 363.000-day ephemerides and full-system lunar integration remain archived as historical test runs. They must not be presented as current results for the leap-year model.

---

## 10. DECISIONS STILL OPEN

1. Whether the 128-year leap rule is accepted as the final calendar correction.
2. Where in the civil year the intercalary day is placed.
3. Whether the 27 equal sectors are the final mathematical grid or only a reference grid before cultural mapping.
4. Whether the Moon's civil phase calendar is fixed-month or observed-lunation based.
5. The physical axial-precession model and exact tropical-year target.
6. Whether the rare 28th occurrence is triggered by a specific rare conjunction of independently recurring cycles.

No sector names, Nakshatra names, deity associations, meanings or weather claims are introduced in this report.

---

**End of report.**


## 11. SUPERSEDED / UPDATED BY THE 100-YEAR FULL-SYSTEM MODEL

The first-order semi-major axis of 0.996295 AU, 376,693 km indicative lunar distance, carried-forward nodal rate and analytic sector-crossing estimates in this report have been superseded where a corresponding 100-year result exists. The current provisional Earth-2319 semi-major axis is 0.996290 AU; the 100-year model measures a mean apparent solar-longitude cycle of 363.221996 Earth-standard days. The lunar semi-major axis is recalibrated to approximately 376,706 km, with mean synodic period 30.2499996 Earth-standard days. Updated nodal/apsidal rates and actual first-orbit lunar/solar sector crossings are recorded in [EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md](EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md). This report remains the first-order derivation and audit trail.

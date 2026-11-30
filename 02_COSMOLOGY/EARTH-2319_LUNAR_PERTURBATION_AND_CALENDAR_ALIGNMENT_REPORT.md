# EARTH-2319 — LUNAR PERTURBATION AND CALENDAR ALIGNMENT REPORT

**Department:** 02 — Cosmology  
**Status:** HISTORICAL MODEL — SUPERSEDED BY THE 100-YEAR LEAP-MODEL RECALIBRATION  
**Canon status:** NOT APPROVED — Creator review pending  
**Model:** Star + eight planets + Earth-2319's Moon, Newtonian point masses  
**Purpose:** Record the earlier lunar calibration; recalibrate under the revised 396.2422-local-day mean orbital year before using its results as current.

---

## 1. WHY THE ORIGINAL TWO-BODY DISTANCE NEEDED REVISION

The original two-body calculation gave a mean separation of approximately 374,296 km for the target 27.9231-day sidereal period. That calculation correctly applied Kepler's third law to the isolated Earth-2319–Moon pair.

However, Earth-2319's star strongly perturbs the Moon. A two-body orbit alone does not preserve the target mean phase cycle once the star's tidal gravity is included.

In a 30-year star–Earth-2319–Moon integration, the original 374,296 km semi-major axis produced a mean new-Moon-to-new-Moon interval of about 29.944 Earth days, not the 30.25-day target.

The old distance is therefore withdrawn as the calibrated value. It remains a valid isolated two-body estimate only.

---

## 2. RECALIBRATED LUNAR ORBIT

The lunar semi-major axis was varied and recalibrated against the actual mean synodic period in a full star + eight planets + Earth-2319 + Moon integration.

| Parameter | Current proposal |
|---|---:|
| Earth-2319 mass | 0.88 Earth masses |
| Moon mass | 0.0123 Earth masses |
| Lunar semi-major axis | **376,681 km** |
| Initial eccentricity | 0.055 |
| Initial inclination to planetary orbital plane | 5.145° |
| Initial longitude of ascending node | 0° |
| Initial argument of periapsis | 90° |
| Initial mean anomaly | 276.299357° |
| Target mean synodic period | 30.25 Earth days |
| Target local-day equivalent | 33.00 local days |
| Target mean sidereal period | 27.9231 Earth days |

The 376,681 km value is calibrated for the current proposed full planetary system and this specific Newtonian point-mass model. It must be recalculated if the star, planetary masses, Earth-2319 orbit, Moon mass or lunar orbital elements change.

### Calibration and timestep comparison

The 1,000-Earth-standard-year full-system integrations produced:

| Integration timestep | Mean synodic period |
|---|---:|
| 0.0625 Earth day | 30.2516 days |
| 0.03125 Earth day | 30.2500 days |

At 376,681 km, the finer 0.03125-day run gave a mean synodic period of 30.24996 Earth days, equivalent to 32.99996 local days. The mean sidereal period was 27.92307 Earth days and the measured apparent solar year was 363.00475 Earth days. This is a close match to the 30.25-day / 33-local-day design target.

---

## 3. LUNAR PHASE INTERVALS ARE NOT IDENTICAL

Although the mean synodic period is calibrated to 30.25 Earth days, individual new-Moon intervals vary because of the Moon's eccentric orbit and stellar perturbations.

In the 40-Earth-standard-year full-system test at 0.025-day timestep:

| Quantity | Result |
|---|---:|
| Mean sampled synodic interval | 30.2475 Earth days |
| Shortest sampled interval | 29.9417 Earth days |
| Longest sampled interval | 30.6102 Earth days |
| Standard deviation | 0.1796 Earth days |
| Mean local-day equivalent | 32.997 local days |

The 40-year sample covers about 40.25 Earth-2319 orbital years and has finite-window phase effects. The longer 1,000-year mean is the better calibration reference. Event times were interpolated from a 0.5-day output grid; min/max values are approximate.

**Important calendar implication:** a mean 33-local-day lunar month does not mean every actual lunation lasts exactly 33 local days. A calendar that follows observed conjunction dates can naturally have 32-, 33- and 34-day civil months depending on the time of conjunction relative to the local day boundary.

---

## 4. LUNAR NODAL AND APSIDAL PRECESSION

A 1,000-year full-system integration including the star, all eight planets, Earth-2319 and the Moon was used to track the Moon's osculating orbital plane and apsidal line.

| Quantity | 0.0625-day timestep | 0.03125-day timestep |
|---|---:|---:|
| Nodal regression rate | −20.0990°/year | −20.0990°/year |
| Nodal regression period | 17.9113 years | 17.9114 years |
| Apsidal longitude advance | +42.6762°/year | +42.8711°/year |
| Apsidal precession period | 8.4356 years | 8.3973 years |

The nodal line regresses (moves westward) while the longitude of periapsis advances (prograde). The finer-step integration gives very similar rates. The years in this table are Earth-standard years of 365.25 days; Earth-2319's proposed orbital year is 363 Earth days.

The argument of periapsis measured from the moving node is not the same quantity as the inertial longitude of periapsis. The report uses the latter for the apsidal precession period.

---

## 5. ORBITAL VARIATION IN THE PERTURBED MODEL

Across the 1,000-year, 0.03125-day full-system run:

| Quantity | Approximate range |
|---|---:|
| Osculating eccentricity | 0.0360–0.0951 |
| Osculating semi-major axis | 368,876–377,553 km |
| Instantaneous Earth–Moon distance | 340,007–402,090 km |
| Orbital inclination to reference plane | 4.828°–5.193° |

These are time-varying osculating values in the simplified model. They show why a fixed ellipse is not sufficient for the final lunar almanac.

---

## 6. HILL-SPHERE SCREENING

Using the proposed Earth-2319 mass and star distance, the approximate Hill radius is 1.428 million km.

The recalibrated lunar semi-major axis is about 0.264 of this Hill radius.

This is within a commonly used first-pass prograde satellite stability region, but Hill-radius screening is not a full stability proof. The Moon's long-term stability still requires integrations including all relevant planets, Earth's oblateness, tides and sensitivity tests.

---

## 7. WHAT THE MODEL INCLUDES AND EXCLUDES

Included:
- Newtonian gravity of the star, all eight planets, Earth-2319 and Moon.
- The proposed eccentric Earth-2319 orbit.
- Lunar eccentricity and inclination.
- Two timestep comparisons.
- New-Moon phase timing.
- First-pass nodal and apsidal precession.

Not included:
- Earth-2319's oblateness and equatorial bulge.
- Tidal dissipation and long-term lunar recession.
- Solar radiation pressure.
- Relativistic corrections.
- High-precision apparent-position corrections.

This is a much more complete first-pass lunar model, but not a complete long-term lunar ephemeris.

---

## 8. CALENDAR CONCLUSION

The proposed 33-local-day mean lunar phase cycle can be retained, but the civil calendar should not assume every lunation has exactly the same duration.

Two separate design choices are available:

1. **Fixed civil calendar:** keep all months at 33 local days; lunar conjunctions move slightly within the month.
2. **Observed-lunation calendar:** begin months from observed new-Moon conjunctions; civil months may be 32, 33 or 34 days. A separate correction rule is then required to keep the annual year aligned to the 396-local-day solar calendar.

The creator's proposed rare 28th auspicious occurrence may be investigated as a special calendar-correction marker, but it must not be confused with a narrow angular interval that the Moon crosses every sidereal orbit.

See the companion [Variable Month and Intercalation Model](EARTH-2319_VARIABLE_MONTH_AND_INTERCALATION_MODEL.md).

---

## 9. NEXT TESTS

1. Add Earth-2319's oblateness and tidal evolution.
2. Extend the full-system lunar integration to 100,000 years and test sensitivity to initial conditions.
3. Calculate eclipses and eclipse visibility from the refined nodal cycle.
4. Generate a full apparent lunar ephemeris with phase, latitude, distance and rise/set data.
5. Test the calendar correction rule against the full 396-local-day solar year.
6. Define the special 28th event only after its astronomical trigger and recurrence rate have been tested.

---

## 10. METHOD NOTE

The model uses direct numerical integration of Newtonian point-mass equations with a fixed-step leapfrog method. The reported calibration and precession values are results of this specified simplified model. They are proposals for the fictional system, not measurements of a real astronomical body.


## 11. FIRST-PASS ECLIPSE CYCLES

Using the measured nodal regression rate and the proposed 363-Earth-day orbital year gives these approximate derived cycles:

| Cycle | Approximate period |
|---|---:|
| Mean sidereal lunar month | 27.9231 Earth days |
| Mean synodic lunar month | 30.25 Earth days |
| Mean draconic month (node-to-node) | 27.804 Earth days |
| Mean anomalistic month (perigee-to-perigee) | 28.180 Earth days |
| Eclipse year (Sun returns to same node) | 343.92 Earth days |
| Separation between eclipse seasons | 171.96 Earth days |

The eclipse-year estimate uses the first-order relation for a retrograding node. It suggests two eclipse seasons per eclipse year, separated by about 171.96 Earth days (approximately 187.59 local days). Actual eclipse visibility and duration depend on the Moon's latitude, distance, apparent sizes and the detailed orbit; those must be calculated from a higher-resolution ephemeris.

These are derived first-pass cycle estimates, not a completed eclipse catalogue.


## 12. FULL-SYSTEM 40-YEAR MONTH-LENGTH TEST

A separate 40-Earth-standard-year integration including the star, all eight planets, Earth-2319 and the Moon was used to test the civil date assigned to each new-Moon conjunction.

- Mean sampled conjunction interval: 30.2475 Earth days over this finite 40-year window.
- Date-to-date month lengths: 32 local days (37 occurrences), 33 local days (411 occurrences), 34 local days (35 occurrences).
- Forty consecutive twelve-lunation blocks: 29 blocks totalled 396 local dates, six totalled 395, and five totalled 397.

The mean across the 40 blocks was 395.975 local days. The 1,000-year mean phase period remains the better calibration measure; the 40-year block results demonstrate why a correction rule is required if every civil year must be exactly 396 days.

The Year 1 lunar phase event table has also been refreshed using the full planetary model. Its thirteenth new-Moon marker occurs on Calendar Day 396 at approximately 17:42 local time, about 4 hours 18 minutes before the next 396-day year boundary. This is a first-year phase offset in the current epoch configuration, not a permanent annual rule.


## 13. EXTENDED 10,000-YEAR FULL-SYSTEM LUNAR STABILITY TEST

The full star + eight planets + Earth-2319 + Moon model was extended to 10,000 Earth-standard years using a 0.0625-day fixed-step leapfrog integration. State vectors were saved every 100 Earth days for long-term diagnostics.

| Diagnostic | Result |
|---|---:|
| Integration timestep | 0.0625 Earth day (90 minutes) |
| Duration | 10,000 Earth-standard years |
| Integration steps | 58.44 million |
| Maximum sampled relative total-energy deviation | 1.54 × 10⁻⁹ |
| Smallest sampled planet–planet separation | 0.2647 AU (Planet II–Earth-2319) |
| Smallest sampled separation including the Moon | 0.002273 AU (Earth-2319–Moon; about 340,052 km) |

No planet ejection, planet crossing or close planet–planet encounter was detected in the saved trajectory samples. The Moon remained bound to Earth-2319 throughout the sampled integration.

The 10,000-year sampled lunar orbital-element ranges were:

| Quantity | Approximate range |
|---|---:|
| Osculating eccentricity | 0.03615–0.09483 |
| Osculating semi-major axis | 368,876–377,528 km |
| Instantaneous Earth–Moon distance | 340,052–402,046 km |
| Inclination to reference plane | 4.740°–5.287° |
| Nodal regression period | 17.913 Earth-standard years |
| Apsidal precession period | 8.438 Earth-standard years |

These long-term ranges are sampled every 100 days, so the listed minimum distances are sampled minima, not exact continuous-time extrema. The 10,000-year run is a strong point-mass stability screen, not a geological-time proof. Earth-2319's oblateness, tidal dissipation and relativistic corrections remain absent.


## 10. STATUS AFTER THE LEAP-YEAR REVISION

This report's 376,681 km lunar semi-major axis, phase-event timing, nodal and apsidal periods, and long-term integrations were calibrated against the earlier Earth-2319 orbit of 363.000 Earth-standard days (396 exactly 22-hour solar days). The new leap-year proposal changes the mean orbital period to approximately 363.2220167 Earth-standard days and the semi-major axis to approximately 0.996295 AU. The former lunar results are retained as a documented historical numerical run, but must be recalibrated and re-integrated against the revised orbit before being treated as current. The target of a mean 33-local-day synodic phase cycle remains a design objective, not a result yet re-certified under the new year.


## 14. SUPERSEDED BY THE 100-YEAR LEAP-MODEL RECALIBRATION

This report's 376,681 km lunar semi-major axis, 30.24996-day calibration, nodal/apsidal rates and 10,000-year lunar stability screen belong to the former 363-day Earth-2319 orbit. They are retained as a historical model run. The revised 0.996290-AU orbit has a new 100-year point-mass calibration: lunar semi-major axis approximately 376,706 km, mean synodic interval 30.2499996 Earth-standard days (32.9999996 local days), nodal regression period approximately 17.9319 Earth-standard years and apsidal precession period approximately 8.4000 Earth-standard years. See [EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md](EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md). The old 10,000-year stability result does not transfer automatically to the revised orbit; a new long-term integration remains required.

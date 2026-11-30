# EARTH-2319 — LUNAR PERTURBATION AND CALENDAR ALIGNMENT REPORT

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS NUMERICAL MODEL — PROPOSAL  
**Canon status:** NOT APPROVED — Creator review pending  
**Model:** Star + Earth-2319 + Moon, Newtonian point masses  
**Purpose:** Recalibrate the Moon's orbit under stellar perturbations and test the 33-local-day phase-cycle target.

---

## 1. WHY THE ORIGINAL TWO-BODY DISTANCE NEEDED REVISION

The original two-body calculation gave a mean separation of approximately 374,296 km for the target 27.9231-day sidereal period. That calculation correctly applied Kepler's third law to the isolated Earth-2319–Moon pair.

However, Earth-2319's star strongly perturbs the Moon. A two-body orbit alone does not preserve the target mean phase cycle once the star's tidal gravity is included.

In a 30-year star–Earth-2319–Moon integration, the original 374,296 km semi-major axis produced a mean new-Moon-to-new-Moon interval of about 29.944 Earth days, not the 30.25-day target.

The old distance is therefore withdrawn as the calibrated value. It remains a valid isolated two-body estimate only.

---

## 2. RECALIBRATED LUNAR ORBIT

The lunar semi-major axis was varied and recalibrated against the actual mean synodic period in a star–Earth-2319–Moon integration.

| Parameter | Current proposal |
|---|---:|
| Earth-2319 mass | 0.88 Earth masses |
| Moon mass | 0.0123 Earth masses |
| Lunar semi-major axis | **376,697 km** |
| Initial eccentricity | 0.055 |
| Initial inclination to planetary orbital plane | 5.145° |
| Initial longitude of ascending node | 0° |
| Initial argument of periapsis | 90° |
| Initial mean anomaly | 276.299357° |
| Target mean synodic period | 30.25 Earth days |
| Target local-day equivalent | 33.00 local days |
| Target mean sidereal period | 27.9231 Earth days |

The 376,697 km value is a calibrated semi-major axis for this particular simplified three-body model, not a universal exact value. It must be recalculated if the star, planetary mass, Earth-2319 orbit, Moon mass or lunar orbital elements change.

### Calibration and timestep comparison

The 40-Earth-standard-year integrations produced:

| Integration timestep | Mean synodic period |
|---|---:|
| 0.05 Earth day | 30.2510 days |
| 0.025 Earth day | 30.2500 days |

The finer-step result is within approximately 0.001 Earth day (about 1.4 minutes) of the coarser run. The target is therefore met to the precision of this first-pass model.

---

## 3. LUNAR PHASE INTERVALS ARE NOT IDENTICAL

Although the mean synodic period is calibrated to 30.25 Earth days, individual new-Moon intervals vary because of the Moon's eccentric orbit and stellar perturbations.

In the 40-year test at 0.025-day timestep:

| Quantity | Result |
|---|---:|
| Mean synodic interval | 30.2500 Earth days |
| Shortest sampled interval | 29.9442 Earth days |
| Longest sampled interval | 30.6116 Earth days |
| Standard deviation | 0.1798 Earth days |
| Local-day equivalent of mean | 33.000 days |
| Local-day equivalent of sampled range | 32.666–33.394 days |

The event times were interpolated from a 0.5-day output grid. The min/max values are therefore approximate, not precision eclipse/almanac predictions.

**Important calendar implication:** a mean 33-local-day lunar month does not mean every actual lunation lasts exactly 33 local days. A calendar that follows observed conjunction dates can naturally have 32-, 33- and 34-day civil months depending on the time of conjunction relative to the local day boundary.

---

## 4. LUNAR NODAL AND APSIDAL PRECESSION

A 30-year star–Earth-2319–Moon integration was used to track the Moon's osculating orbital plane and apsidal line.

| Quantity | 0.05-day timestep | 0.025-day timestep |
|---|---:|---:|
| Nodal regression rate | −20.1000°/year | −20.0998°/year |
| Nodal regression period | 17.9104 years | 17.9106 years |
| Apsidal longitude advance | +42.7793°/year | +42.9042°/year |
| Apsidal precession period | 8.4153 years | 8.3908 years |

The nodal line regresses (moves westward) while the longitude of periapsis advances (prograde). The finer-step integration gives very similar rates. The years in this table are Earth-standard years of 365.25 days; Earth-2319's proposed orbital year is 363 Earth days.

The argument of periapsis measured from the moving node is not the same quantity as the inertial longitude of periapsis. The report uses the latter for the apsidal precession period.

---

## 5. ORBITAL VARIATION IN THE PERTURBED MODEL

Across the 30-year, 0.025-day run:

| Quantity | Approximate range |
|---|---:|
| Osculating eccentricity | 0.0361–0.0949 |
| Osculating semi-major axis | 368,879–377,543 km |
| Instantaneous Earth–Moon distance | 340,103–402,098 km |
| Orbital inclination to reference plane | 4.843°–5.175° |

These are time-varying osculating values in the simplified model. They show why a fixed ellipse is not sufficient for the final lunar almanac.

---

## 6. HILL-SPHERE SCREENING

Using the proposed Earth-2319 mass and star distance, the approximate Hill radius is 1.428 million km.

The recalibrated lunar semi-major axis is about 0.264 of this Hill radius.

This is within a commonly used first-pass prograde satellite stability region, but Hill-radius screening is not a full stability proof. The Moon's long-term stability still requires integrations including all relevant planets, Earth's oblateness, tides and sensitivity tests.

---

## 7. WHAT THE MODEL INCLUDES AND EXCLUDES

Included:
- Newtonian gravity of the star, Earth-2319 and Moon.
- The proposed eccentric Earth-2319 orbit.
- Lunar eccentricity and inclination.
- Two timestep comparisons.
- New-Moon phase timing.
- First-pass nodal and apsidal precession.

Not included:
- Perturbations from the other seven planets.
- Earth-2319's oblateness and equatorial bulge.
- Tidal dissipation and long-term lunar recession.
- Solar radiation pressure.
- Relativistic corrections.
- High-precision apparent-position corrections.

This is a physically meaningful next-step model, but not a complete long-term lunar ephemeris.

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

1. Add the other seven planets and major perturbing bodies to the lunar integration.
2. Add Earth-2319's oblateness and tidal evolution.
3. Extend the Moon's integration to 1,000, 10,000 and longer years, checking numerical convergence.
4. Calculate eclipse seasons from the nodal cycle.
5. Generate a full apparent lunar ephemeris with phase, latitude, distance and rise/set data.
6. Test the calendar correction rule against the full 396-local-day solar year.
7. Define the special 28th event only after its astronomical trigger and recurrence rate have been tested.

---

## 10. METHOD NOTE

The model uses direct numerical integration of Newtonian point-mass equations with a fixed-step leapfrog method. The reported calibration and precession values are results of this specified simplified model. They are proposals for the fictional system, not measurements of a real astronomical body.


## 11. FIRST-PASS ECLIPSE CYCLES

Using the measured nodal regression rate and the proposed 363-Earth-day orbital year gives these approximate derived cycles:

| Cycle | Approximate period |
|---|---:|
| Mean sidereal lunar month | 27.923 Earth days |
| Mean synodic lunar month | 30.25 Earth days |
| Mean draconic month (node-to-node) | 27.804 Earth days |
| Mean anomalistic month (perigee-to-perigee) | 28.180 Earth days |
| Eclipse year (Sun returns to same node) | 343.92 Earth days |
| Separation between eclipse seasons | 171.96 Earth days |

The eclipse-year estimate uses the first-order relation for a retrograding node. It suggests two eclipse seasons per eclipse year, separated by about 171.96 Earth days (approximately 187.59 local days). Actual eclipse visibility and duration depend on the Moon's latitude, distance, apparent sizes and the detailed orbit; those must be calculated from a higher-resolution ephemeris.

These are derived first-pass cycle estimates, not a completed eclipse catalogue.

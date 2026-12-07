# EARTH-2319 — LEAP-YEAR AND SOLAR-DAY CALIBRATION

**Department:** 02 — Cosmology  
**Status:** UPDATED PROPOSAL — initial analytic calibration superseded by 100-year point-mass model in Section 11  
**Canon status:** NOT APPROVED — creator review pending  
**Purpose:** Test a leap-year mechanism while preserving the creator-established 22-hour local solar day and the 12-month 2/8/2 month distribution.

---

## 1. IMPORTANT EARTH REFERENCE CORRECTION

Earth's commonly quoted rotation period of about 23 hours 56 minutes is the **sidereal day**: one rotation relative to distant stars. It is not the average civil solar day.

Earth's average solar day is approximately 24 hours. Its tropical year is approximately 365.2422 mean solar days. The fractional 0.2422 day accumulates, so the Gregorian calendar uses leap days to keep civil dates aligned with the seasons.

Earth-2319 should use the same underlying principle: compare its actual orbital period with its local mean solar day, then account for the fractional day in the civil calendar.

---

## 2. CREATOR-ESTABLISHED / SELECTED CALENDAR INPUTS

- Local mean solar day: **22 hours**.
- Calendar months: **12**.
- Common-year month distribution: **2 × 32 days, 8 × 33 days, 2 × 34 days**.
- Common civil year: **396 local days**.
- Five seasonal framework: Spring, Summer, Monsoon, Autumn and Winter.

The 22-hour solar day and 396-day common-year month structure are retained in this proposal. The orbital period is recalibrated so that the astronomical year is slightly longer than 396 local solar days.

---

## 3. TARGET MEAN YEAR AND LEAP-DAY FRACTION — MODEL B UPDATE

The active Model B orbit uses a = **0.996290 AU** around a one-solar-mass star. The isolated two-body period, including Earth-2319's mass in the gravitational parameter, is approximately **363.225781 standard Earth days**.

At 22 hours per local solar day:

- Mean orbital period = **396.246307 local days**.
- Common civil year = 396 local days.
- Required fractional correction = approximately **0.246307 local day per year**.

This replaces the earlier 396.2422-day target, which was tied to a superseded orbital calibration.

## 4. RECOMMENDED LEAP RULE — 256-YEAR CYCLE

A simple every-four-years rule would add 64 days in 256 years (0.25 day/year), slightly too many. A close and easy-to-remember correction is:

1. Add one intercalary day every fourth year.
2. The 256th year of each 256-year cycle is not a leap year.
3. All other years divisible by four are leap years.

This produces **63 leap days in 256 years**.

| Quantity | Result |
|---|---:|
| Common-year days | 396 |
| Leap-year days | 397 |
| Leap days in 256 years | 63 |
| Total civil days in 256 years | 101,439 |
| Mean calendar year | 396.24609375 local days |
| Model B two-body orbital target | 396.24630655 local days |
| Difference | 0.00021280 local day/year |
| Drift | approximately 16.85 seconds/year |
| Accumulated drift over 256 years | approximately 72 minutes |

This is a practical approximation, not a claim that the orbital year remains perfectly constant for 256 years. It is much closer to the current Model B two-body period than the former 31/128 rule.

The leap day should remain an **intercalary day outside the twelve months**, preserving the common-year 2 × 32 + 8 × 33 + 2 × 34 structure. Its cultural name and placement are deferred.

## 5. ACTIVE ORBITAL BASELINE — MODEL B

The active orbit is retained at **a = 0.996290 AU**, with eccentricity **e = 0.0167**, around SUN-1268 at 1.00 solar mass. This is the current Model B proposal; do not replace it merely to force an isolated two-body period to match the civil calendar.

Using the active Earth-2319 mass (0.64 Earth masses) and the Gaussian dynamical-year convention:

- Isolated two-body Keplerian period: **363.225781 standard Earth days**.
- Equivalent 22-hour local days: **396.246307**.
- Mean orbital distance scale: approximately **149.043 million km**.
- Periapsis: approximately **146.554 million km**.
- Apoapsis: approximately **151.532 million km**.

The two-body period is not the same as the full-system apparent solar-longitude cycle or the tropical year. A previous 100-year result near 363.221996 days is retired because its underlying mass model was not the active 0.64-Earth-mass Model B configuration.

The mean irradiance at the semi-major axis around a one-solar-luminosity star is approximately 1.00746 Earth solar constants; the orbit-averaged inverse-square flux including eccentricity is approximately 1.00760. This is a geometric estimate, not a climate result.

## 6. SIDEREAL ROTATION PERIOD

The 22-hour value is the **mean solar day**, not the sidereal rotation period.

For a prograde planet:

`1/P_sidereal = 1/P_solar + 1/P_year`

Using P_solar = 22/24 standard Earth days and the current two-body P_year = 363.225781 standard Earth days gives:

**21 hours, 56 minutes, 40.6 seconds** (approximately).

This is a first-order conversion. The final civil-day definition and spin rate should be checked against the adopted apparent-solar and tropical-year model.

## 7. MONTHS AND LUNAR PHASES

The common-year month distribution remains:
- Two 32-day months.
- Eight 33-day months.
- Two 34-day months.

The leap day is outside the months in this proposal.

The Moon's phase cycle remains a separate astronomical observation. A civil month must not be assumed to begin exactly at new Moon. The lunar semi-major axis, synodic interval, phase-event list, eclipse cycle and lunar perturbation integration must all be recalculated or revalidated against the revised orbital period.

The mean 33-local-day lunar phase target may still be retained as a design objective, but it is not certified by this calendar calculation alone.

---

## 8. WHAT MUST BE REGENERATED

Changing the planet's orbital period invalidates datasets that used the earlier 363.000-day year as an exact input. The following are marked for regeneration or revalidation:
- Orbital-elements and epoch register.
- 396-day geometric ephemeris and its date mapping.
- 27-sector boundary-crossing timestamps.
- Year 1 lunar phase-event calendar.
- Year 1 planetary station and solar-aspect event dates.
- Lunar perturbation and calendar-alignment integration.
- Eclipse-season timing and eclipse catalogue.
- Astronomical season boundaries and month-order fit.
- Planetary navigation tables and sky snapshots.
- Any long-term integrations that used the previous Earth-2319 orbital period.

The previous calculations remain useful as historical test runs, but they must not be presented as final outputs for the revised leap-year model.

---

## 9. SCIENTIFIC LIMITATIONS

- The 396.24609375-local-day leap-cycle mean is a calendar approximation to the active two-body reference, not a measured tropical year.
- The 63/256 rule is a close rational approximation to the current two-body year; the final seasonal correction awaits tropical-year modelling.
- Real orbital elements evolve under planetary perturbations; the year is not perfectly constant over geological time.
- The tropical year, sidereal year and anomalistic year are not identical. The civil calendar should ultimately track the chosen seasonal reference, normally the tropical year.
- Long-term tidal evolution changes the Moon's orbit and may alter lunar phase timing.
- A full precision model needs a defined reference epoch, orbital orientation, planetary masses/elements, planetary oblateness and a documented numerical integrator.

**End of report.**


## 10. TROPICAL YEAR VERSUS SIDEREAL ORBITAL PERIOD — PRECISION NOTE

The calendar must stay aligned with the seasons, so its target is properly a **tropical year** (for example, vernal equinox to vernal equinox). Kepler's third law gives the planet's **sidereal orbital period** relative to an inertial direction. These are not exactly identical because the equinox reference direction can precess. The 363.2220167-Earth-day value used above is therefore a first-order approximation in which the tropical and sidereal year are treated as equal. Before finalising the system, select the axial-precession and apsidal-precession model, calculate the resulting tropical year, and make a small final adjustment to the semi-major axis if necessary. This refinement does not change the leap-calendar arithmetic; it refines the orbital input that realises the chosen seasonal year.


## 11. MODEL B CALIBRATION STATUS — HISTORICAL 100-YEAR RESULT RETIRED

An earlier 100-year apparent-solar-longitude result of 363.221996 standard Earth days was generated under a superseded planetary mass/model configuration. It is **not valid evidence for current Model B** and must not be used to calibrate the calendar.

The active Model B first-pass reference is the isolated two-body period of approximately 363.225781 standard Earth days at a = 0.996290 AU, equivalent to approximately 396.246307 local days. The 63/256 leap rule averages 396.24609375 local days and differs by about 16.85 seconds per year.

The final civil calendar should track the tropical year (seasonal equinox-to-equinox year), not blindly equate it with the sidereal two-body period. The current leap rule is a practical baseline; refine only after a Model B apparent-solar-longitude/tropical-year integration with documented convergence and spin-axis precession. Do not reuse the retired 100-year output.


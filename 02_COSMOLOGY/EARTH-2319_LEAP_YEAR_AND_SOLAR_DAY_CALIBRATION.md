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

## 5. ORBITAL RECALIBRATION

For the one-solar-mass star, Kepler's third law gives the semi-major axis from the orbital period.

The earlier proposal used:
- Orbital period: 363.000 Earth-standard days.
- Semi-major axis: approximately 0.995889 AU.

The leap-year target changes the orbital period to approximately 363.2220167 Earth-standard days. Keeping the same one-solar-mass star, the recalculated semi-major axis is approximately:

**0.996295 AU**

With eccentricity held at 0.0167:
- Mean orbital scale: approximately 149.044 million km.
- Periapsis: approximately 146.555 million km.
- Apoapsis: approximately 151.533 million km.

The mean top-of-atmosphere stellar irradiance becomes approximately 1.00745 times Earth's present solar constant for a one-solar-luminosity star. The periapsis and apoapsis values are approximately 1.04196 and 0.97463 Earth solar constants respectively.

These are first-order Keplerian values. The complete planetary and lunar ephemerides must be regenerated using the revised Earth-2319 orbit.

---

## 6. SIDEREAL ROTATION PERIOD

The 22-hour value is the **mean solar day**, not the sidereal rotation period.

For a prograde planet, the relationship is:

1 / sidereal rotation period = 1 / solar day + 1 / orbital period

Using a 22-hour solar day and a 363.2220167-Earth-day orbital period gives a sidereal rotation period of approximately:

**21 hours, 56 minutes, 40.6 seconds**

This is close to the earlier estimate, but it is recalculated against the revised year. The sidereal period is the rotation relative to distant stars; the solar day is the interval relevant to sunrise-to-sunrise civil time.

---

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

- The 396.2422-day target is a calendar design choice, not a measured property.
- The 128-year rule is a close rational approximation to the chosen fractional day.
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


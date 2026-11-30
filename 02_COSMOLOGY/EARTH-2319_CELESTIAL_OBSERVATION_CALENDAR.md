# EARTH-2319 — CELESTIAL OBSERVATION CALENDAR

**Department:** 02 — Cosmology  
**Status:** PROPOSAL — First geometric calendar  
**Canon status:** NOT APPROVED — Creator review pending  
**Data sources:** 396-day geometric ephemeris, 27-sector crossing event table, Year 1 lunar phase events and full-system lunar perturbation report.

---

## 1. PURPOSE

This document translates the current geometric ephemeris into a usable observation framework. It records what can be calculated now and what must wait for a higher-fidelity model.

The current system uses:
- 22-hour local solar day.
- 396 local days per proposed year.
- 12 civil months: two 32-day, eight 33-day and two 34-day months (month order pending).
- 27 unnamed equal ecliptic divisions, each 13°20′.
- A proposed northern vernal-equinox epoch at Year 1 Day 1.
- A provisional Moon with a mean 33-local-day synodic cycle; individual observed lunations vary.

No division names are assigned.

---

## 2. DATA FILES

1. [396-day geometric ephemeris](EPHEMERIS/EARTH-2319_396_DAY_GEOMETRIC_EPHEMERIS.csv) — 396 daily samples of geocentric ecliptic longitude, latitude, sector IDs and simplified daylight estimates.
2. [27-sector boundary crossings](EPHEMERIS/EARTH-2319_27_SECTOR_BOUNDARY_CROSSINGS.csv) — interpolated times when the star, Moon and planets cross sector boundaries.
3. [Year 1 lunar phase events](EPHEMERIS/EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS.csv) — 49 phase events from the full star + eight planets + Earth-2319 + Moon model.
4. [Year 1 planetary stations and solar aspects](EPHEMERIS/EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_SOLAR_ASPECTS.csv) — 32 approximate planetary stationary points and solar longitude conjunction/opposition events.
5. [Lunar perturbation report](EARTH-2319_LUNAR_PERTURBATION_AND_CALENDAR_ALIGNMENT_REPORT.md) — full-system 1,000-year lunar calibration, precession and phase-cycle variation.
6. [Ephemeris archive README](EPHEMERIS/README.md) — data dictionary and limitations.

The updated crossing file contains 463 events from the full-system Year 1 integration, sampled every 0.5 Earth day and linearly interpolated between samples. Times are approximate and should be refined with a higher-resolution apparent ephemeris later.

---

## 3. SOLAR TURNING POINTS

The first geometric model gives the following approximate solar ecliptic longitude milestones:

| Solar longitude | Astronomical event (northern hemisphere) | Approximate calendar time |
|---:|---|---|
| 0° | Vernal equinox — reference epoch | Year 1, Day 1 |
| 90° | Northern summer solstice | Day 101 + 13 h 26 min |
| 180° | Autumnal equinox | Day 203 + 02 h 36 min |
| 270° | Northern winter solstice | Day 300 + 10 h 41 min |
| 360° / 0° | Next vernal equinox | Day 396 boundary |

These dates are not evenly spaced at 99-day intervals because the proposed orbit is eccentric and the periapsis direction is offset from the equinox direction.

The southern hemisphere experiences the opposite seasonal interpretation. Local climate seasons, especially monsoon, do not automatically begin on these astronomical markers.

---

## 4. LUNAR PHASES

The mean phase cycle is calibrated to 30.24996 Earth-standard days, equivalent to 32.99996 local days, using a 1,000-year Newtonian model including the star and all eight planets. Because the Moon's orbit is eccentric and perturbed by the star and planets, the exact apparent phase intervals are not equal quarter-month blocks. The full-system calibrated semi-major axis is approximately 376,681 km; earlier two-body and star–planet-only estimates are superseded.

The first-pass ephemeris supports phase tracking through the difference between lunar and solar apparent longitude. A 40-year three-body test calibrated the mean synodic period to 30.25 Earth days, while individual lunations varied. A Year 1 phase-event table is now recorded in [EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS.csv](EPHEMERIS/EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS.csv). In that first-year sample, the 12th lunation completes with the next new Moon about 3 hours 43 minutes before the 396-local-day year boundary. This is a first-pass result and demonstrates that a fixed 33-day month will not always place the new Moon at the same local clock time.

Do not use fixed assumptions such as first quarter always on Day 8 or full Moon always on Day 16. Those are only rough teaching/calendar approximations.

---

## 5. PLANETARY MOTION AND STATIONS

The geocentric positions allow the identification of direct and retrograde apparent motion. A planet may:
- Move eastward/direct relative to the stellar background.
- Slow near a stationary point.
- Reverse into apparent retrograde motion.
- Reach a second stationary point and resume direct motion.

The event file currently records sector-boundary crossings and direction of crossing. It does not yet publish a final stationary-point almanac. Stationary points should be calculated from a smooth, high-resolution apparent-longitude curve and checked against the integrated dynamical model.

---

## 6. HOW THE CALENDAR CAN BE USED

Once refined, this calendar can support:
- Agricultural and seasonal records.
- Celestial observation logs.
- Traditional sky interpretation and cultural calendars.
- Historical dating and navigation.
- Tracking conjunctions, oppositions, eclipses and planetary stations.
- Comparison with recorded rainfall and regional weather patterns.

The calendar itself does not prove that celestial positions physically cause weather. Any weather connection must first be tested against meteorological mechanisms and historical records. A supernatural effect, if the creator later chooses one, must be treated as a separate fictional rule.

---

## 7. LIMITATIONS AND NEXT STEPS

Current outputs are geometric and simplified. They omit light-time, aberration, gravitational deflection, full perturbations, precession/nutation and uncertainty propagation.

Next:
1. Verify orbital element consistency and reference epoch.
2. Complete initial-condition sensitivity tests for the outer-planet resonance candidates.
3. Add Earth-2319's oblateness and tidal evolution to the full planetary lunar model.
4. Refine the 32 first-pass planetary station/aspect events from a higher-resolution apparent ephemeris and distinguish inferior/superior conjunctions for inner planets.
5. Add apparent-position corrections.
6. Define the reference meridian and time standard.
7. Build an eclipse, occultation and visibility catalogue.
8. Finalise the variable-month correction rule and special 28th event trigger.
9. Build a regional weather-observation framework only after the climate model exists.

All dates are proposal outputs, not approved canon.


## 8. VARIABLE MONTHS AND THE SPECIAL 28TH

The creator has proposed a rare auspicious 28th occurrence and a non-linear calendar rhythm. The calendar work now distinguishes a fixed angular division from a rare calendar event.

A first-pass 40-year full planetary lunar integration shows that conjunction-based date-to-date months can fall on 32, 33 or 34 local days. Twelve-lunation blocks can total 395, 396 or 397 local dates. If every civil year must remain exactly 396 local days, a correction rule is required.

The creator has selected the working annual distribution:
- 2 × 32-day months.
- 8 × 33-day months.
- 2 × 34-day months.

This totals exactly 396 local days. The order of the short, standard and long months remains open pending the lunar phase and seasonal-boundary tests.

Two 34-day months without shorter months would produce 398 days and therefore cannot be inserted into a 396-day year without a balancing adjustment.

The narrow historical 28th angular interval is crossed once per sidereal lunar orbit; it is not rare by itself. A separate rare event or calendar-correction condition could be associated with it, but its trigger and recurrence rate remain undecided.

See:
- [27 Plus Special 28th Celestial Division Model](EARTH-2319_27_PLUS_SPECIAL_28TH_CELESTIAL_DIVISION_MODEL.md)
- [Variable Month and Intercalation Model](EARTH-2319_VARIABLE_MONTH_AND_INTERCALATION_MODEL.md)
- [Lunar Perturbation and Calendar Alignment Report](EARTH-2319_LUNAR_PERTURBATION_AND_CALENDAR_ALIGNMENT_REPORT.md)

The selected 2/8/2 month-count distribution is a creator-approved design direction; the detailed month order, correction rule and seasonal placement remain proposals.


## 9. YEAR 1 PLANETARY EVENT TEST

A full-system Year 1 integration (star + eight planets + Earth-2319 + Moon) was sampled every 0.5 Earth day. A first-pass event extraction identified 32 planetary events:
- Geocentric longitude conjunctions with the star.
- Solar oppositions for outer planets.
- Direct-to-retrograde stationary points.
- Retrograde-to-direct stationary points.

The event table is [EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_SOLAR_ASPECTS.csv](EPHEMERIS/EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_SOLAR_ASPECTS.csv).

These times are approximate. Stationary points were estimated from changes in the sign of apparent geocentric longitude rate. The table does not yet distinguish inferior from superior conjunction for inner planets, and it is not a precision navigation almanac.


## 10. SEASONAL TIMING AND VARIABLE MONTH PLACEMENT

The 396-day civil year is not automatically divided into four equal astronomical seasons. With eccentricity 0.0167, the time between equinoxes and solstices depends on the direction of periapsis relative to the equinoxes. A provisional Earth-like orientation test gives northern astronomical season lengths of approximately 100.61, 101.51, 97.37 and 96.51 local days. These are sensitivity-test values only; the orbital orientation has not yet been approved or locked.

The creator-selected 2 × 32, 8 × 33, 2 × 34 distribution can be arranged around the year to place month boundaries near observed solar turning points. A provisional sequence of 33,33,34 / 33,33,34 / 32,33,33 / 32,33,33 creates civil blocks of 100,100,98,98 days. In the current periapsis sensitivity case, these cumulative boundaries fall within about 2.2 local days of the astronomical season boundaries. The sequence remains a candidate until orbital orientation is selected. The civil months should not automatically be equated to lunar lunations: actual lunar phases will be recorded independently until a mapping rule is demonstrated. Monsoon remains a climatic season with regional onset and duration, not a fifth equal astronomical quarter.

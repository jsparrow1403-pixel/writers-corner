# EARTH-2319 — MODEL B CROSS-DOCUMENT CONSISTENCY CHECK

**Audit date:** 2026-12-07  
**Model:** B — selective Solar System mirror  
**Purpose:** Check that the current generator, Moon register, calendar, eclipse screen and celestial-sector framework describe the same reference system.

## 1. Moon parameter reconciliation

The active generator's Moon tuple is:
- Mass: 0.007872 Earth masses.
- Semi-major axis: 336,425.083 km (0.002248 AU).
- Eccentricity: 0.055.
- Inclination: 5.1°.
- Ascending node: 30°.
- Argument of periapsis: 60°.
- Mean anomaly at epoch: 276.29935677463675°.

The mass is 0.0123 of Earth-2319's 0.64-Earth-mass value, so the intended Moon-to-parent mass ratio is preserved. With Earth mass = 5.9722 × 10²⁴ kg as the reference, the Moon mass is approximately 4.701 × 10²² kg, consistent with the master blueprint. A lunar-like density of about 3.34 g/cm³ gives a diameter close to 2,995 km.

Using Newton's two-body relation with the current parent and satellite masses:
- Sidereal orbital period ≈ 27.924412 standard Earth days.
- Synodic period against the 363.225781-day isolated orbital-year reference ≈ 30.250000 standard days.
- In 22-hour local days, the synodic month is exactly 33.000000 local days to the precision of the selected inputs.

The satellite architecture document's 336,424 km and the generator's 336,425.083 km differ by about 1 km and are rounding/precision variants, not a material physical disagreement. Use 336,425.083 km as the current generator input and retain rounded values in prose.

## 2. Important eclipse-count audit flag

The Year 1 eclipse report says that twelve full-Moon alignments were examined. The active mean synodic month is 30.25 standard days, while the reference year is 363.225781 standard days. This gives approximately 12.007 synodic cycles per standard-year? **Correction:** the year is 363.225781 standard days, and 363.225781 / 30.25 = 12.0075 cycles. Thus twelve full-Moon alignments is consistent with the current reference year.

Do not confuse standard Earth days with local 22-hour days in this check. In local days, the year is 396.2463 and the synodic month is 33, again approximately 12.0075 cycles.

The eclipse report's count is therefore not inherently inconsistent. However, the exact count of conjunctions/oppositions depends on the phase at the starting epoch and event-window boundaries; retain the actual event list and root-finding interval in the reproducibility record.

## 3. Coordinate and sector convention

The 27-sector atlas defines equal 13°20′ sectors in an epoch-fixed ecliptic longitude frame, with the vernal-equinox direction as 0°. The numerical ephemeris generator computes geocentric longitude from the same fixed XY reference plane and uses:
`sector = floor(longitude / (360/27)) + 1`.

This is consistent for the project's frozen Year 1 geometric atlas. It is not a precessing-of-date coordinate system, and it is not an apparent-place catalogue. Keep the fixed-epoch sector grid separate from any later apparent coordinates or stellar proper-motion corrections.

## 4. Ephemeris endpoint and calendar distinction

The daily generator integrates to 396.24630654545456 local days, the isolated two-body reference period converted to 22-hour days. It samples local days 0 through 396 plus that fractional endpoint, producing 398 records.

That endpoint is **not** defined by an interacting-system vernal-equinox crossing. The calendar document correctly labels the 63/256 leap rule as a close approximation to the isolated two-body period and leaves tropical-year calibration open. Preserve that distinction in all summaries.

The ephemeris's 29 columns comprise one elapsed-time field, 27 coordinate/sector fields for nine observed objects (star, seven other planets and Moon), and one Moon–star elongation field. Earth-2319 is the observing origin, not a geocentric target.

## 5. Model scope that must remain explicit

The current daily generator and eclipse screen use a ten-body Newtonian point-mass model: SUN-1268, eight planets and the Moon. They do not yet include:
- Earth-2319 J₂ and the other planets' oblateness harmonics.
- Tidal dissipation and orbital migration.
- General relativity.
- Light-time and aberration.
- Precession/nutation of the equinox or spin axis.
- A surface observer, parallax and atmospheric refraction.
- Asteroids, other moons or ring particles.

Consequently, use terms such as **geometric geocentric ephemeris**, **first-pass eclipse candidate** and **Newtonian stability screen**. Do not call the data a precision apparent almanac.

## 6. Outstanding action list

1. Generate and commit the 398-record Year 1 CSV using the archived generator.
2. Validate the CSV against the acceptance protocol and record software versions, solver evaluations and file hash.
3. Reproduce the eclipse event list from the same archived initial state and preserve all new/full phase roots, not only the candidate minima.
4. Compute the next northward solar-longitude 0° crossing from the interacting integration using root refinement; use that as the first numerical tropical-year estimate.
5. Repeat with a smaller maximum step and tighter tolerances to quantify convergence.
6. Only after steps 4–5, assess whether 63/256 remains the best civil leap rule.
7. Keep the 27-sector grid fixed at the fictional epoch; apply precession only in a separately versioned future coordinate transformation.

## 7. Audit conclusion

The core Moon mass/orbit, 33-local-day synodic target, calendar conversion and 27-sector geometry are mutually compatible at the current first-pass level. The key unresolved issue is not a contradiction among these inputs; it is the missing reproducible interacting-system tropical-year measurement and the unarchived full daily CSV.

This document is an audit note, not a claim that those remaining computations have been executed.

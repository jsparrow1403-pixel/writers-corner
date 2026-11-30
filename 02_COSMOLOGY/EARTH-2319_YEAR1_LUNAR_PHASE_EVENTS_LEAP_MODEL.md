# EARTH-2319 — YEAR 1 LUNAR PHASE EVENTS (LEAP-MODEL UPDATE)

**Department:** 02 — Cosmology  
**Status:** NUMERICAL EVENT TABLE — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Model:** 100-year Newtonian point-mass integration, star + eight planets + Moon  
**Reference epoch:** New Moon at the northern vernal-equinox reference instant  
**Time unit:** 22-hour local solar days; event times interpolated from 0.25-Earth-day model output.

---

## 1. MODEL SUMMARY

The revised 100-year model calibrates the Moon to approximately 376,706 km semi-major axis. At a 0.00625-Earth-day integration step, 1,207 sampled lunations produced a mean synodic interval of 30.2499996 Earth-standard days, equivalent to 32.9999996 local days.

The actual phase intervals vary. The table below records the first-year phase events from the 100-year model; it does not assume exact equal quarter-month spacing.

---

## 2. YEAR 1 PHASE EVENT TABLE

| Lunation marker | Phase | Elapsed local days | Approximate civil date/time |
|---:|---|---:|---|
| 01 | New Moon | 0.000 | Y1-D001 00:00 |
| 01 | First Quarter | 7.747 | Y1-D008 16:26 |
| 01 | Full Moon | 15.370 | Y1-D016 08:09 |
| 01 | Last Quarter | 24.319 | Y1-D025 07:01 |
| 02 | New Moon | 32.971 | Y1-D033 21:22 |
| 02 | First Quarter | 40.337 | Y1-D041 07:25 |
| 02 | Full Moon | 48.396 | Y1-D049 08:43 |
| 02 | Last Quarter | 57.659 | Y1-D058 14:30 |
| 03 | New Moon | 65.783 | Y1-D066 17:14 |
| 03 | First Quarter | 72.960 | Y1-D073 21:07 |
| 03 | Full Moon | 81.486 | Y1-D082 10:41 |
| 03 | Last Quarter | 90.849 | Y1-D091 18:40 |
| 04 | New Moon | 98.490 | Y1-D099 10:47 |
| 04 | First Quarter | 105.683 | Y1-D106 15:02 |
| 04 | Full Moon | 114.632 | Y1-D115 13:54 |
| 04 | Last Quarter | 123.857 | Y1-D124 18:51 |
| 05 | New Moon | 131.158 | Y1-D132 03:28 |
| 05 | First Quarter | 138.559 | Y1-D139 12:18 |
| 05 | Full Moon | 147.812 | Y1-D148 17:52 |
| 05 | Last Quarter | 156.691 | Y1-D157 15:12 |
| 06 | New Moon | 163.851 | Y1-D164 18:44 |
| 06 | First Quarter | 171.620 | Y1-D172 13:38 |
| 06 | Full Moon | 180.987 | Y1-D181 21:43 |
| 06 | Last Quarter | 189.392 | Y1-D190 08:38 |
| 07 | New Moon | 196.625 | Y1-D197 13:44 |
| 07 | First Quarter | 204.872 | Y1-D205 19:10 |
| 07 | Full Moon | 214.110 | Y1-D215 02:25 |
| 07 | Last Quarter | 222.024 | Y1-D223 00:32 |
| 08 | New Moon | 229.520 | Y1-D230 11:27 |
| 08 | First Quarter | 238.285 | Y1-D239 06:17 |
| 08 | Full Moon | 247.150 | Y1-D248 03:18 |
| 08 | Last Quarter | 254.661 | Y1-D255 14:32 |
| 09 | New Moon | 262.566 | Y1-D263 12:27 |
| 09 | First Quarter | 271.777 | Y1-D272 17:05 |
| 09 | Full Moon | 280.109 | Y1-D281 02:23 |
| 09 | Last Quarter | 287.375 | Y1-D288 08:14 |
| 10 | New Moon | 295.771 | Y1-D296 16:57 |
| 10 | First Quarter | 305.217 | Y1-D306 04:46 |
| 10 | Full Moon | 313.010 | Y1-D314 00:13 |
| 10 | Last Quarter | 320.221 | Y1-D321 04:52 |
| 11 | New Moon | 329.108 | Y1-D330 02:23 |
| 11 | First Quarter | 338.483 | Y1-D339 10:38 |
| 11 | Full Moon | 345.878 | Y1-D346 19:19 |
| 11 | Last Quarter | 353.228 | Y1-D354 05:01 |
| 12 | New Moon | 362.497 | Y1-D363 10:56 |
| 12 | First Quarter | 371.517 | Y1-D372 11:23 |
| 12 | Full Moon | 378.723 | Y1-D379 15:54 |
| 12 | Last Quarter | 386.390 | Y1-D387 08:35 |
| 13 | New Moon | 395.820 | Y1-D396 18:03 |

The thirteenth New Moon marker closes the twelfth lunation from the epoch. It occurs late on common-year Day 396, approximately 0.42 local day before the 396.2422-day mean astronomical-year boundary in this first-year simulation.

---

## 3. WHAT THIS MEANS FOR THE CIVIL MONTHS

- The mean lunar phase cycle is close to 33 local days.
- Actual conjunction intervals are not exactly 33 days.
- Twelve observed lunations do not necessarily occupy exactly 396 civil days in every finite year.
- The 32/33/34-day month distribution can be useful for mapping observed lunar months, but a precise assignment rule is still required.
- The leap day corrects seasonal-year drift; it does not automatically make every lunar phase fall at a month boundary.
- The phase table must be regenerated for leap years and later years after the full ephemeris is built.

The Moon's observed phase should remain a separate data stream from the civil calendar until the creator selects the month-start rule.

---

## 4. LIMITATIONS

This is a geometric numerical phase table from a Newtonian point-mass model. It excludes:
- Earth-2319 oblateness.
- Tidal dissipation and lunar recession.
- Relativistic corrections.
- Light-time and aberration.
- Atmospheric refraction and topocentric parallax.

The phase times are therefore suitable for system design and comparison, not a final precision almanac.

---

**End of report.**

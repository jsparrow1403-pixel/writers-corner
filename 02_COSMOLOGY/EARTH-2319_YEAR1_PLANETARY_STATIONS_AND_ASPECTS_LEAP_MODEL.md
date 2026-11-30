# EARTH-2319 — YEAR 1 PLANETARY STATIONS AND SOLAR ASPECTS (LEAP-MODEL UPDATE)

**Department:** 02 — Cosmology  
**Status:** FIRST-YEAR NUMERICAL EVENT TABLE — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Model:** 100-year Newtonian point-mass integration, star + eight planets + Moon  
**Calendar:** 22-hour local solar day; 396-day common year; leap-year model under review  
**Event times:** Geometric geocentric longitude, interpolated from 0.25-Earth-day output samples. No light-time, aberration or relativistic corrections.

---

## 1. METHOD

For each planet, geocentric ecliptic longitude was calculated from its position relative to Earth-2319. Stationary events were found where the time derivative of geocentric longitude changes sign.

Solar aspects were found from the difference between the planet's geocentric ecliptic longitude and the apparent star longitude:
- Conjunction: longitude difference 0° modulo 360°.
- Opposition: longitude difference 180° modulo 360°.

For inner planets, both inferior and superior conjunctions occur at geocentric longitude conjunction; this table does not distinguish the two without an additional distance / three-dimensional geometry test.

The event times are converted from Earth-standard days to 22-hour local-day units. Year 1 is measured from the proposed reference epoch.

---

## 2. PLANETARY STATION EVENTS

| Planet | Event | Elapsed local days | Approximate Year 1 date/time |
|---|---|---:|---|
| I | Stationary — retrograde begins | 12.090 | Y1-D013 01:58 |
| I | Stationary — direct begins | 114.575 | Y1-D115 12:39 |
| I | Stationary — retrograde begins | 140.247 | Y1-D141 05:27 |
| I | Stationary — direct begins | 244.018 | Y1-D245 00:24 |
| I | Stationary — retrograde begins | 268.929 | Y1-D270 20:26 |
| I | Stationary — direct begins | 372.866 | Y1-D373 19:04 |
| II | Stationary — direct begins | 123.709 | Y1-D124 15:36 |
| II | Stationary — retrograde begins | 169.419 | Y1-D170 09:13 |
| IV | No station during the first common year | — | — |
| V | Stationary — direct begins | 261.225 | Y1-D262 04:58 |
| V | Stationary — retrograde begins | 391.407 | Y1-D392 08:57 |
| VI | Stationary — direct begins | 165.565 | Y1-D166 12:26 |
| VI | Stationary — retrograde begins | 315.897 | Y1-D316 19:44 |
| VII | Stationary — direct begins | 105.694 | Y1-D106 15:16 |
| VII | Stationary — retrograde begins | 270.251 | Y1-D271 01:31 |
| VIII | Stationary — retrograde begins | 167.082 | Y1-D168 01:49 |
| VIII | Stationary — direct begins | 393.230 | Y1-D394 05:06 |

The table uses the direction of geocentric longitude motion immediately before and after the stationary point. It does not imply a physical reversal of the planet's heliocentric orbit.

---

## 3. CONJUNCTION AND OPPOSITION EVENTS

| Planet | Event | Elapsed local days | Approximate Year 1 date/time |
|---|---|---:|---|
| I | Conjunction | 64.887 | Y1-D065 19:31 |
| I | Conjunction | 127.285 | Y1-D128 06:17 |
| I | Conjunction | 191.139 | Y1-D192 03:04 |
| I | Conjunction | 256.659 | Y1-D257 14:31 |
| I | Conjunction | 320.244 | Y1-D321 05:22 |
| I | Conjunction | 385.193 | Y1-D386 04:13 |
| II | Conjunction | 146.678 | Y1-D147 14:55 |
| IV | Conjunction | 153.675 | Y1-D154 14:50 |
| V | Conjunction | 110.408 | Y1-D111 08:58 |
| V | Opposition | 326.161 | Y1-D327 03:33 |
| VI | Conjunction | 33.393 | Y1-D034 08:40 |
| VI | Opposition | 242.001 | Y1-D243 00:01 |
| VII | Opposition | 189.263 | Y1-D190 05:47 |
| VII | Conjunction | 386.005 | Y1-D387 00:07 |
| VIII | Opposition | 79.903 | Y1-D080 19:53 |
| VIII | Conjunction | 281.426 | Y1-D282 09:23 |

No planetary opposition is expected for the two inner planets in this geocentric longitude-aspect definition. Planetary conjunctions are longitude alignments; true three-dimensional angular separation and apparent angular distance should be calculated in the later apparent-ephemeris stage.

---

## 4. LIMITATIONS

- This table comes from a 100-year Newtonian point-mass integration of the current proposed system.
- It is a first-year geometric event table, not a precision almanac.
- The fixed ecliptic plane is used; axial/equinox precession is not included.
- Light-time, aberration, relativistic deflection, atmospheric refraction and topocentric parallax are not included.
- Stationary points are based on finite-difference longitude derivatives and interpolation.
- The event dates are provisional and may shift when oblateness, tides, apparent-position corrections and refined initial conditions are introduced.

---

**End of report.**

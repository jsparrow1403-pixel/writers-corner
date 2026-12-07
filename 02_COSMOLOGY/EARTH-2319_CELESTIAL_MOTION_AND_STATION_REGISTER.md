# EARTH-2319 — CELESTIAL MOTION AND STATION REGISTER

**Model:** B — selective scaling, Solar System mirror  
**Status:** First-pass interacting-system ephemeris and station events  
**Epoch:** Year 1 Day 1, northern vernal equinox  
**Reference integration:** SUN-1268 + eight planets + Earth-2319 Moon; Newtonian point masses  
**Related files:** `EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_GEOMETRIC.csv`, `RESEARCH_ARCHIVE/EARTH-2319_MODEL_B_NUMERICAL_VERIFICATION_REPORT.md`

## 1. METHOD AND PRECISION

A fresh ten-body DOP853 integration was run across one complete Model B two-body year:
- Duration: 396.246307 local days.
- Bodies: SUN-1268, eight planets and the proposed Earth-2319 Moon.
- Newtonian point-mass gravity.
- rtol = 5 × 10⁻¹¹; atol = 5 × 10⁻¹³.
- Maximum step = 0.00004 Gaussian dynamical year.
- The current reproducible ephemeris generator completes successfully (299,528 force evaluations in the archived run); an earlier event-finding run reported a different evaluation count, so the count is implementation-run-specific and not used as a physical result.

Geocentric longitude was calculated from the interacting integration's positions. Stationary points were located by finding roots of the geocentric longitude rate. These event times therefore include mutual Newtonian perturbations among the ten modelled bodies.

Still excluded: J₂, tidal dissipation, general relativity, light-time, aberration, precession/nutation and small bodies. These are geometric geocentric positions, not full apparent topocentric positions.

## 2. YEAR-1 STATIONARY POINTS — INTERACTING TEN-BODY MODEL

Elapsed local days are measured from the fictional Year 1 Day 1 epoch. The event direction indicates the apparent longitude trend immediately before and after the station.

### Planet I
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 12.0909 | 352.455° | Retrograde → direct |
| 114.6043 | 120.245° | Direct → retrograde |
| 140.2620 | 106.527° | Retrograde → direct |
| 244.1105 | 237.237° | Direct → retrograde |
| 269.0469 | 223.514° | Retrograde → direct |
| 373.0117 | 357.472° | Direct → retrograde |

### Planet II
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 123.8652 | 139.724° | Direct → retrograde |
| 169.5239 | 121.640° | Retrograde → direct |

### Planet IV
No geocentric stationary point occurs within this Year 1 interval for the selected epoch and elements.

### Planet V
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 260.8273 | 119.872° | Direct → retrograde |
| 390.8985 | 109.833° | Retrograde → direct |

### Planet VI
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 165.3706 | 39.594° | Direct → retrograde |
| 315.5015 | 32.909° | Retrograde → direct |

### Planet VII
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 105.6199 | 350.400° | Direct → retrograde |
| 269.6483 | 346.294° | Retrograde → direct |

### Planet VIII
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 166.9323 | 250.269° | Retrograde → direct |
| 392.7762 | 255.478° | Direct → retrograde |

These values supersede the earlier independent two-body station estimates in the previous version of this register. They are event roots from the interacting ten-body model, but they remain first-pass geometric geocentric events.

## 3. WHAT RETROGRADE MOTION MEANS

Retrograde motion is an apparent line-of-sight effect caused by the relative orbital motions of Earth-2319 and another planet. The planet does not physically reverse its orbit around SUN-1268.

- Inner planets can show multiple loops during one local year.
- Outer planets generally show a retrograde interval around opposition.
- A station is the instant the geocentric longitude rate changes sign.
- A station does not imply a force, weather effect or resonance.
- Sector ingress/egress and stationary points are separate observations: a planet can cross a sector boundary while direct or retrograde.

## 4. EPHEMERIS STATUS

The existing `EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_GEOMETRIC.csv` remains the older independent-Kepler planning ephemeris. A new ten-body Newtonian integration has now generated a compact 10-local-day sampled geometric geocentric ephemeris in `EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_NUMERICAL_10DAY_SAMPLE.csv`. The full-resolution daily output can be regenerated with `RESEARCH_ARCHIVE/MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py`. Neither dataset includes light-time, aberration, J₂, tides, GR or observer/topocentric effects.

## 5. REMAINING PRECISION WORK

1. Generate and archive the full-resolution daily CSV from the interacting ten-body integration; the current 10-day sample is a compact preview.
2. Add light-time and aberration to generate apparent geocentric positions.
3. Add an observer location and horizon/refraction model for rise/set and visibility.
4. Add the local background-star catalogue and proper motions.
5. Add long-term precession/nutation once the spin-axis and torque model are selected.
6. Preserve the 27-sector coordinate grid; names and cultural interpretations remain deferred.

## 6. REFERENCES

- NASA/JPL Horizons Manual: https://ssd.jpl.nasa.gov/horizons/manual.html
- NASA/JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html
- Murray & Dermott, *Solar System Dynamics* (1999).
- U.S. Naval Observatory — Astronomical Applications: https://aa.usno.navy.mil/


# EARTH-2319 — CELESTIAL MOTION AND STATION REGISTER

**Model:** B — Solar System mirror  
**Status:** First-pass geometric two-body ephemeris and station events  
**Epoch:** Year 1 Day 1, northern vernal equinox  
**Related CSV:** `EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_GEOMETRIC.csv`

## 1. PURPOSE

This register turns the first-pass orbital elements into observable sky motion across one Earth-2319 year. It records approximate geocentric stationary points and the geometric ephemeris sampling schedule.

The calculations use independent two-body Kepler orbits around SUN-1268, with the active Model B masses in each planet's gravitational parameter. They do **not** include mutual perturbations, light-time, aberration, general relativity, J₂ or precession. The positions are therefore a geometric planning almanac, not a precision apparent ephemeris.

## 2. YEAR-1 EPHEMERIS FILE

The companion CSV contains **398 rows**:
- Elapsed local days 0 through 396, sampled once per local day.
- One additional row at the isolated two-body year endpoint, 396.246307 local days.
- Geocentric ecliptic longitude, latitude and 27-sector index for SUN-1268, all seven other planets, and the Moon.
- Moon–star angular elongation.

The Moon's longitude/latitude are geocentric. Planetary longitudes/latitudes are geocentric vectors formed by subtracting Earth-2319's heliocentric position from each planet's heliocentric position.

**Important:** The CSV is generated from the current orbital-element register using an independent Kepler solution for each orbit. It is not the output of the 100-year interacting N-body integration. Use it for first-pass sky mapping, not precision navigation or final event times.

## 3. STATIONARY POINTS — YEAR 1

A stationary point occurs when a planet's geocentric ecliptic longitude momentarily stops increasing or decreasing. The planet then reverses its apparent east-west direction against the background.

Times below are elapsed local days after Year 1 Day 1. Longitude is geocentric ecliptic longitude. The event direction describes the apparent motion immediately before and after the station.

### Planet I
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 12.083 | 352.460° | Retrograde → direct |
| 114.582 | 120.179° | Direct → retrograde |
| 140.246 | 106.460° | Retrograde → direct |
| 243.983 | 236.788° | Direct → retrograde |
| 268.935 | 223.063° | Retrograde → direct |
| 372.873 | 356.912° | Direct → retrograde |

Planet I is an inner planet with a short orbital period; it can produce several apparent loops in one Earth-2319 year.

### Planet II
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 123.728 | 139.560° | Direct → retrograde |
| 169.421 | 121.457° | Retrograde → direct |

### Planet IV
No stationary point occurs within the sampled Year 1 interval for this epoch configuration.

### Planet V
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 261.240 | 119.915° | Direct → retrograde |
| 391.387 | 109.871° | Retrograde → direct |

### Planet VI
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 165.590 | 39.606° | Direct → retrograde |
| 315.886 | 32.920° | Retrograde → direct |

### Planet VII
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 105.728 | 350.403° | Direct → retrograde |
| 269.999 | 346.296° | Retrograde → direct |

### Planet VIII
| Elapsed local day | Longitude | Change |
|---:|---:|---|
| 167.100 | 250.268° | Retrograde → direct |
| 393.226 | 255.481° | Direct → retrograde |

The station times are numerical roots of the two-body geocentric longitude rate, refined from a quarter-local-day scan. They should be rounded for cultural calendars and replaced by integrated apparent positions when a precision almanac is built.

## 4. INTERPRETATION

- Retrograde motion is an apparent line-of-sight effect caused by the relative orbital motions of Earth-2319 and the other planet. It does not mean the planet physically reverses its orbit.
- Inner planets have multiple loops because their orbital angular rates differ substantially from Earth's.
- Outer planets typically show one retrograde loop around opposition.
- Stationary points are useful observational markers for the celestial atlas, but they do not prove resonance or exert a physical influence on weather.
- A planet can cross a sector boundary while moving direct or retrograde. The sector index is a longitude bin, not a dynamical state.

## 5. NEXT PRECISION PASS

To upgrade this to a precision ephemeris:
1. Sample the interacting N-body integration at a declared time cadence.
2. Add the Moon and later relevant satellites.
3. Convert geometric vectors to apparent positions with light-time and aberration corrections.
4. Apply the selected precession/nutation model and local observing site.
5. Recompute station events from apparent longitude, with uncertainty and event-time convergence checks.
6. Build sector ingress/egress tables for the star, Moon and all planets.
7. Add rise/set and visibility windows only after a latitude and horizon/atmosphere model are specified.

## 6. REFERENCES

- NASA/JPL Horizons Manual: https://ssd.jpl.nasa.gov/horizons/manual.html
- NASA/JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html
- Murray & Dermott, *Solar System Dynamics* (1999).
- U.S. Naval Observatory — Astronomical Applications: https://aa.usno.navy.mil/


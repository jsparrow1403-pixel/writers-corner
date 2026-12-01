# EARTH-2319 — 27-SECTOR GEOMETRY AND CELESTIAL REFERENCE FRAME

**Department:** 02 — Cosmology  
**Status:** TECHNICAL FRAMEWORK — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Naming:** Explicitly deferred; numerical labels only  
**Purpose:** Define how many regular angular divisions are required, their geometry, and the reference-frame decisions needed before assigning traditional names or cultural meanings.

---

## 1. CURRENT WORKING ANSWER: 27 REGULAR DIVISIONS

The current working framework uses **27 equal divisions** around the ecliptic.

A full circle contains 360°:

360° ÷ 27 = 13⅓° = **13°20′ per division**.

This is a complete, gap-free and non-overlapping partition of the 360° ecliptic longitude circle.

| Quantity | Value |
|---|---:|
| Full circle | 360° |
| Regular divisions | 27 |
| Width of each division | 13°20′ |
| Width in decimal degrees | 13.333333…° |
| Width in arcminutes | 800′ |
| Width in arcseconds | 48,000″ |

No traditional names are assigned. The labels are Sector 01 through Sector 27 only.

---

## 2. BOUNDARY AND INDEX RULE

For a longitude λ normalised to the interval [0°, 360°):

- Sector index (zero-based) = floor(λ ÷ 13⅓°).
- Human-readable sector number = index + 1.
- The start boundary belongs to the new sector.
- The end boundary does not belong to the sector being left; it belongs to the next sector.
- 360° is normalised to 0°.

Examples:
- 0° to less than 13°20′ → Sector 01.
- 13°20′ to less than 26°40′ → Sector 02.
- 346°40′ to less than 360° → Sector 27.
- Exactly 360° → Sector 01 after normalisation.

The Moon, star, planets, comets and any other body with a meaningful geocentric ecliptic longitude can be assigned to the same grid. Multiple bodies can occupy the same sector simultaneously.

Ecliptic latitude is recorded separately; sector membership is determined by longitude only in this first framework.

---

## 3. WHAT THE 27 DIVISIONS MEASURE

The sectors are angular coordinates along the ecliptic, not 27 equal time periods.

A celestial body does not spend exactly the same amount of time in every sector:
- Orbital eccentricity changes angular speed.
- Planetary perturbations change instantaneous motion.
- Different planets have different orbital periods and apparent motions.
- Retrograde loops can make a body cross a boundary more than once.

Therefore, the sector count is a geometric property. Crossing dates and times must be calculated separately for each body.

The Moon's approximately 33-local-day mean synodic phase cycle is not the same as its sidereal passage around the ecliptic. A 27-sector grid is crossed according to the Moon's geocentric longitude; lunar phases are determined by the angular relationship between the Moon and star.

---

## 4. CRITICAL REFERENCE-FRAME DECISION

A 27-sector grid can be measured against different zero points. They are not interchangeable.

### Tropical reference
The zero point is the moving vernal equinox. This is useful for seasons and a calendar tied to the solar year.

### Sidereal reference
The zero point is anchored to a defined stellar reference direction. This is useful for a star-referenced sky grid. Because the equinox precesses, tropical and sidereal longitudes slowly diverge.

### Current repository status
The first numerical sector-crossing tests use a fixed ecliptic reference plane and a zero-longitude direction set at the proposed vernal-equinox epoch. They do not yet implement a complete precession model or a historically anchored stellar zero point.

This is adequate for a first geometric test, but it is not yet a complete sidereal coordinate framework.

### Recommendation for the next precision stage
Keep two coordinate values for each celestial body:
1. **Tropical longitude** — measured from the equinox reference; used for seasons and the civil solar calendar.
2. **Sidereal longitude** — measured from a fixed stellar zero point; used for the star-referenced 27-sector grid.

The angular offset between the two systems must be explicitly calculated from the chosen epoch and precession model. With the equinox regressing westward relative to the fixed stellar frame, tropical longitude = sidereal longitude + accumulated precession offset; sidereal longitude = tropical longitude − accumulated precession offset (modulo 360°). No star or sector names are needed to do this.

The exact stellar anchor and precession convention remain open. Do not silently treat the vernal equinox as a permanently fixed star reference.

---

## 5. THE SPECIAL 28TH — KEEP THE QUESTIONS SEPARATE

There are two mathematically different possibilities:

**A. Twenty-eight regular divisions:** 360° divided into 28 equal intervals, each 12°51′25.714…″. This would replace the 27-sector grid; it is not an extra interval added to 27 equal sectors.

**B. Twenty-seven regular divisions plus a rare 28th occurrence:** the 27-sector geometry remains unchanged, while a separate exceptional event or calendar observance is recognised only when a defined condition occurs.

The creator's auspicious/rare 28th idea is currently being investigated as possibility B. It must not be silently treated as a 28th equal angular sector.

The narrow additional interval found in some historical 28-member traditions is yet another distinct arrangement: it is not equivalent to 28 equal sectors and is not automatically a rare calendar event.

### Current recommendation
Retain 27 regular divisions as the numerical working grid. Investigate the special 28th as a separate rare event with a measurable trigger and recurrence calculation. Do not assign names, meaning or a day-count correction yet.

---

## 6. WHAT HAS ALREADY BEEN TESTED

The 100-year leap-model full-system lunar report includes:
- The Moon's first 27 boundary crossings from the reference epoch.
- The star's first 27 apparent-longitude crossings.
- A 33-local-day mean synodic lunar target in the point-mass model.
- A refined J₂ lunar phase table.
- Updated nodal, apsidal and eclipse-year estimates.

The first-year planetary stations/aspects report includes planetary stationary points and conjunction/opposition events. It is not yet a complete all-planet, all-sector crossing catalogue.

The original daily CSV ephemeris remains historical because it was generated under the old 363-day orbit. It must not be presented as the current leap-model almanac.

---

## 7. NEXT REQUIRED COMPUTATIONS

1. Fix the epoch and define the sidereal zero-point convention.
2. Include axial/equinox precession and calculate the tropical–sidereal offset.
3. Generate geocentric tropical and sidereal longitudes for all seven visible planets, the star and the Moon.
4. Calculate all sector ingress/egress events, including repeated crossings during retrograde loops.
5. Generate a full 396-day common-year event catalogue and a 397-day leap-year catalogue.
6. Recalculate events with the selected J₂ model and, later, the selected tidal scenario.
7. Quantify uncertainty from timestep, output cadence and omitted apparent-position corrections.
8. Only after this blueprint is stable should the creator name the divisions and decide cultural interpretations.

---

## 8. STATUS AND CREATOR CONTROL

- 27 equal divisions: current working technical framework, pending creator approval.
- Sector labels: numerical only.
- Sidereal zero point: unresolved.
- Tropical–sidereal conversion: pending precession model.
- Special 28th: separate rare-event proposal, trigger unresolved.
- Names and cultural interpretations: deferred by creator instruction.

**End of framework.**


## 9. FIRST-PASS GEOMETRIC CROSSING TEST

A 397-local-day geometric ephemeris and unnamed sector-crossing CSVs have been generated. In the current first-pass test, the star crosses 27 sector boundaries; the Moon crosses 351 boundaries using a constant calibrated mean sidereal period; Planet I crosses 34 (including four retrograde recrossings); Planet II crosses 26 (including one retrograde recrossing); Planet IV crosses 20; Planet V crosses 3; Planet VI crosses 0; Planet VII crosses 2; and Planet VIII crosses 1. These are geometric Keplerian results for the selected initial orbital elements, not final apparent positions or a perturbation-complete almanac. The exact datasets and method limitations are documented in [EARTH-2319_TROPICAL_SIDEREAL_PRECESSION_AND_27_SECTOR_CADENCE.md](EARTH-2319_TROPICAL_SIDEREAL_PRECESSION_AND_27_SECTOR_CADENCE.md).

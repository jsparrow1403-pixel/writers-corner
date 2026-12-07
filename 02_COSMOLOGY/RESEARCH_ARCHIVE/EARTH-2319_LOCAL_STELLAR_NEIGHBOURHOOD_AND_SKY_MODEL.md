# EARTH-2319 — LOCAL STELLAR NEIGHBOURHOOD AND SKY MODEL

**Central star:** SUN-1268 (solar-twin baseline)  
**Galactic placement:** Outer half of a Milky-Way-like barred spiral; approximately 26,000 light-years from galactic centre and 60 light-years above the disk mid-plane (working proposal)  
**Status:** Statistical neighbourhood framework; individual star catalogue intentionally not fabricated  
**Canon status:** Framework proposal pending creator review

## 1. PURPOSE

The celestial atlas needs a believable background sky, not a list of invented stars with unsupported distances and brightnesses. SUN-1268 is provisionally a solar twin and its galactic location is intended to resemble the Sun's broad galactic environment. The most defensible first pass is therefore to use local Solar-neighbourhood stellar statistics as a baseline, then generate a fictional but statistically plausible local catalogue.

This is not a claim that the Earth-2319 galaxy is the Milky Way or that its exact stellar census matches ours.

## 2. LOCAL STELLAR DENSITY REFERENCE

A published compilation by Eric Mamajek, drawing on nearby-star census work, gives an approximate solar-neighbourhood stellar number density of **0.0984 ± 0.0068 stars per cubic parsec**, including white dwarfs but excluding brown dwarfs, neutron stars and black holes.

For a uniform-density first-order estimate, the expected number inside a sphere of radius R is:

`N = n (4\pi R^3/3)`

| Radius around SUN-1268 | Sphere volume (pc³) | Expected stars at 0.0984 pc⁻³ | Density-only 1σ range |
|---:|---:|---:|---:|
| 5 pc | 523.6 | 51.5 | ±3.6 |
| 10 pc | 4,188.8 | 412.2 | ±28.5 |
| 25 pc | 65,449.8 | 6,440.3 | ±445.0 |
| 50 pc | 523,598.8 | 51,522.1 | ±3,560.7 |

These are expected counts under a uniform-density approximation, not exact star counts. Real stellar density varies with galactic height, local structure, binaries, incompleteness and stellar population. A 25 pc catalogue is a useful nearby 3-D reference volume; a 10 pc subset can serve as the close-neighbourhood core.

## 3. PROPOSED LOCAL CATALOGUE VOLUMES

Use three nested volumes:

- **Core neighbourhood: 10 pc** — nearby systems relevant to close stellar encounters, long-term comet-reservoir perturbations and the brightest background stars.
- **Local reference volume: 25 pc** — principal statistical catalogue and sky-background source.
- **Extended context: 50 pc** — useful for broader local density gradients and rare bright-star candidates; do not model every object dynamically.

The 10 pc and 25 pc catalogues should contain star systems as well as individual stellar components. Binary and multiple systems must be represented as bound systems, not counted as unrelated isolated points when calculating close approaches.

## 4. STELLAR POPULATION MIX

A plausible local field should be dominated by low-mass main-sequence stars, especially M dwarfs, with fewer K dwarfs, G dwarfs and F/A stars. White dwarfs form a smaller remnant population. Massive O/B stars are rare and short-lived; they should not be scattered randomly through the immediate neighbourhood.

Recommended qualitative distribution:
- M dwarfs: numerically dominant; many are faint and invisible to the unaided eye at typical local distances.
- K dwarfs: common, longer-lived and often brighter than M dwarfs.
- G dwarfs: less numerous; SUN-1268 itself is a G-type solar analogue.
- F/A stars: relatively uncommon but can contribute bright distant sky objects.
- White dwarfs: include in the census but treat separately from main-sequence stars.
- Brown dwarfs: may be included in a separate substellar catalogue, not in the cited 0.0984 pc⁻³ stellar density baseline.
- Neutron stars and black holes: rare remnants; omit from the ordinary naked-eye star atlas unless a specific story or scientific purpose requires them.

This mix is a broad population guide, not a hard-coded percentage table. A final synthetic catalogue should use a stated initial mass function, age distribution, metallicity distribution and binary fraction.

## 5. WHAT BELONGS IN THE NAKED-EYE SKY

Do not confuse the local 3-D stellar census with the number of stars visible to an observer.

Visibility depends on:
- Absolute luminosity and spectral energy distribution.
- Distance and interstellar extinction.
- Atmospheric transparency, elevation, humidity and sky brightness.
- Observer eyesight and limiting magnitude.
- Whether the star is variable or part of an unresolved multiple system.

The atlas should have two layers:
1. **Physical neighbourhood catalogue:** 3-D positions, velocities, masses, luminosities, spectral types, multiplicity and uncertainties.
2. **Observed sky catalogue:** apparent coordinates, apparent magnitudes, colours and visibility classes from the surface of Earth-2319.

A star can belong to the 25 pc physical catalogue yet be too faint to see without a telescope. Conversely, a luminous star farther away may be conspicuous.

## 6. GALACTIC FRAME AND COORDINATES

Before generating star positions, define a right-handed galactocentric frame:
- Origin: centre of the E-2319 galaxy.
- Galactic plane: X-Y plane.
- +Z: north galactic pole.
- SUN-1268 location: galactocentric radius approximately 26,000 light-years, height approximately +60 light-years (provisional).
- Local catalogue coordinates: convert each star's relative Cartesian position to distance, galactic longitude and latitude.

The existing planetary ephemeris frame is heliocentric/barycentric ecliptic and is not a substitute for the galactic frame. The two coordinate systems must be connected by an explicit rotation matrix once the galactic orientation and ecliptic pole are fixed.

## 7. PROPER MOTION AND RADIAL VELOCITY

For the long-term sky atlas, every nearby star needs a 3-D velocity:
- Radial velocity along the line of sight.
- Two transverse velocity components (proper motion converted using distance).
- Uncertainties and a reference epoch.

A static star map is acceptable for the first visual atlas, but a navigation or long-timescale sky model must propagate proper motions. Binary orbital motion and stellar encounters must be treated separately from centre-of-mass motion.

## 8. STELLAR ENCOUNTERS AND THE DISTANT COMET RESERVOIR

The local stellar field matters dynamically because passing stars can perturb very distant comet reservoirs. However:
- Do not claim a specific past or future close stellar encounter without an actual 3-D trajectory calculation.
- Do not infer an Oort-like cloud's exact size or mass from the local star density alone.
- Use the local stellar catalogue and velocity distribution as inputs to a later encounter-rate model.
- Galactic tides also matter for distant comet orbits; they require a galactic potential model, not only a star list.

## 9. PRACTICAL FIRST-PASS CATALOGUE SPECIFICATION

When the local synthetic catalogue is generated, each record should contain:

| Field | Meaning |
|---|---|
| Catalogue ID | Neutral identifier; proper names deferred |
| System ID | Common identifier for binaries/multiples |
| X, Y, Z | Position relative to SUN-1268 (pc) |
| Distance | 3-D distance from SUN-1268 (pc) |
| Vx, Vy, Vz | Relative space velocity (km/s) |
| Mass | Stellar mass (solar masses) |
| Spectral type | Approximate stellar classification |
| Luminosity | Solar luminosities |
| Absolute magnitude | Intrinsic brightness in a stated band |
| Apparent magnitude | Brightness at Earth-2319, with extinction assumption |
| Metallicity | [Fe/H] or stated population proxy |
| Age | Estimate or population assignment |
| Multiplicity | Single, binary, triple, etc. |
| Uncertainty | Position/velocity/photometric uncertainty |
| Provenance | Statistical rule or source for generated properties |

Do not assign exact orbital elements to a binary unless the pair's orbit is explicitly generated and internally consistent.

## 10. CURRENT DECISION AND OPEN WORK

**Working decision:** model the immediate neighbourhood as a statistically ordinary thin-disk stellar field, using 0.0984 ± 0.0068 stars pc⁻³ as a provisional number-density baseline. Use a 25 pc reference sphere, with a 10 pc close-neighbourhood subset.

**Not yet generated:** individual star records, sky coordinates, magnitudes, proper motions, binary orbits, local extinction map or stellar encounter histories.

**Why not generate a random named star list now:** random exact coordinates and luminosities would look authoritative but have no defensible provenance. The next stage should generate a seeded synthetic catalogue from an explicit mass function, age/metallicity distribution, binary fraction and velocity distribution. Proper names should be assigned only after the physical catalogue is accepted.

## 11. REFERENCES

- Eric Mamajek, *Number Densities of Stars of Different Types in the Solar Vicinity*: https://www.pas.rochester.edu/~emamajek/memo_star_dens.html
- Gaia Collaboration / Gaia Catalogue of Nearby Stars (GCNS): https://www.cosmos.esa.int/web/gaia/edr3-gaia-catalogue-of-nearby-stars
- Lutsenko et al. (2025), *Counting Mass with Gaia: Mass Density of Stars and Stellar Remnants in the Solar Neighborhood*, ApJ 990, 88: https://doi.org/10.3847/1538-4357/adec66

The cited solar-neighbourhood density is a Milky Way reference. Applying it to the fictional E-2319 galaxy is an explicit mirror-world assumption, not a measured property of that galaxy.

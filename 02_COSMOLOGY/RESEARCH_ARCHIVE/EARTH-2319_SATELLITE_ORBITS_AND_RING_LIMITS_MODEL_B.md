# EARTH-2319 — SATELLITE ORBITS AND RING LIMITS (MODEL B FIRST-PASS)

**Model:** B — Solar System mirror  
**Status:** Analogue-based orbital register and Roche-limit screening  
**Canon status:** Working proposals; all final moon names deferred  
**Parent:** `EARTH-2319_MOON_SYSTEMS_AND_RING_ARCHITECTURE_FIRST_PASS.md`

> The seven analogue planets retain the masses of their Solar System counterparts. Therefore, when we copy a Solar System satellite's mean semi-major axis and its parent mass is unchanged, the first-order Keplerian satellite period also remains the same. This is a mirror-system starting point, not a claim that the fictional satellites have been observed.

## 1. METHOD

For a satellite of negligible mass compared with its parent:

`P ≈ 2π √(a³ / (G M_parent))`

The listed periods are copied from the JPL mean-element reference for the Solar System analogue. Because Model B retains the analogue parent masses, these periods are the appropriate first-pass Keplerian references. Mutual satellite perturbations, oblateness, tides and resonances still need system-specific integration.

JPL explicitly warns that its satellite mean elements are not intended for precise ephemeris computation; they describe general orbital shape/orientation. We use them here as architecture references only.

## 2. PLANET IV — TWO SMALL MARTIAN-STYLE MOONS

| Temporary ID | Analogue | Semi-major axis (km) | Eccentricity | Period (standard days) | Approx. pericentre/apocentre (km) |
|---|---|---:|---:|---:|---:|
| IV-S1 | Phobos-like | 9,375 | 0.015 | 0.3187 | 9,234 / 9,516 |
| IV-S2 | Deimos-like | 23,457 | 0.000 | 1.2625 | ~23,457 / ~23,457 |

Both are tiny compared with Planet IV's approximate 529,000 km prograde Hill screening limit. The inner moon is extremely close to the planet and must be checked against Planet IV's Roche limit and tidal decay; it is not assumed to be indefinitely stable without that work.

## 3. PLANET V — JOVIAN-STYLE REGULAR MOONS

| Temporary ID | Analogue | Semi-major axis (km) | Eccentricity | Period (days) | Role |
|---|---|---:|---:|---:|---|
| V-S1 | Metis-like | 128,000 | ~0.000 | 0.294779 | Inner ring-associated moon |
| V-S2 | Adrastea-like | 129,000 | ~0.000 | 0.298260 | Inner ring-associated moon |
| V-S3 | Amalthea-like | 181,400 | 0.003 | 0.499918 | Inner irregular-shaped moon |
| V-S4 | Thebe-like | 221,900 | 0.018 | 0.676105 | Inner regular moon |
| V-S5 | Io-like | 421,800 | 0.004 | 1.762732 | Volcanically active rocky world |
| V-S6 | Europa-like | 671,100 | 0.009 | 3.525463 | Ice shell / subsurface-ocean candidate |
| V-S7 | Ganymede-like | 1,070,400 | 0.001 | 7.155588 | Large differentiated moon |
| V-S8 | Callisto-like | 1,882,700 | 0.007 | 16.690440 | Ancient icy/rocky moon |

The four large inner-to-outer satellites preserve the familiar Laplace-resonance family as a **candidate architecture**. Their periods are close to the 1:2:4 pattern for the first three major moons; the exact resonant critical angles must be checked after a full system integration. Do not call the resonance confirmed merely from the period ratios.

The regular moons lie well inside Planet V's approximate 26.0-million-km prograde Hill screening boundary. Distant irregular moons can be added later as captured populations; do not assign every known Solar System irregular satellite a direct copy.

## 4. PLANET VI — SATURNIAN-STYLE MOONS

| Temporary ID | Analogue | Semi-major axis (km) | Eccentricity | Period (days) | Role |
|---|---|---:|---:|---:|---|
| VI-S1 | Mimas-like | 186,000 | 0.020 | 0.942422 | Inner icy moon |
| VI-S2 | Enceladus-like | 238,400 | 0.005 | 1.370218 | Active icy/ocean-world candidate |
| VI-S3 | Tethys-like | 295,000 | 0.001 | 1.887802 | Icy regular moon |
| VI-S4 | Dione-like | 377,700 | 0.002 | 2.736916 | Icy regular moon |
| VI-S5 | Rhea-like | 527,200 | 0.001 | 4.517503 | Large icy moon |
| VI-S6 | Titan-like | 1,221,900 | 0.029 | 15.945448 | Major moon with thick atmosphere |
| VI-S7 | Hyperion-like | 1,481,500 | 0.105 | 21.276658 | Irregularly shaped, chaotic-rotation candidate |
| VI-S8 | Iapetus-like | 3,561,700 | 0.028 | 79.331002 | Distant regular/outer moon |
| VI-S9 | Phoebe-like | 12,929,400 | 0.164 | 550.303910 | Distant retrograde captured moon |

The first eight form the regular/major satellite family. VI-S9 is a retrograde captured-body analogue; its inclination and long-term orbit must be modelled separately from the regular moons.

The regular family and the Phoebe-like orbit lie inside the approximate 32.1-million-km prograde screening scale, but the 0.49 Hill rule is not a retrograde stability criterion. The Phoebe-like satellite requires its own retrograde stability analysis.

## 5. PLANET VII — URANIAN-STYLE MOONS

| Temporary ID | Analogue | Semi-major axis (km) | Eccentricity | Period (days) |
|---|---|---:|---:|---:|
| VII-S1 | Puck-like | 86,004 | ~0.000 | 0.761833 |
| VII-S2 | Miranda-like | 129,846 | 0.001 | 1.413479 |
| VII-S3 | Ariel-like | 190,929 | 0.001 | 2.520379 |
| VII-S4 | Umbriel-like | 265,986 | 0.004 | 4.144177 |
| VII-S5 | Titania-like | 436,298 | 0.002 | 8.705869 |
| VII-S6 | Oberon-like | 583,511 | 0.002 | 13.463237 |

These are equatorial-plane mean elements for the Uranus analogue. Planet VII retains the Uranus-like extreme axial tilt, so its equatorial satellite plane is highly tilted relative to the system's orbital plane. The table's distances and periods can be retained as the initial mirror; reference-plane transformations must be handled explicitly in the full integration.

## 6. PLANET VIII — NEPTUNIAN-STYLE MOONS

| Temporary ID | Analogue | Semi-major axis (km) | Eccentricity | Period (days) | Orbit type |
|---|---|---:|---:|---:|---|
| VIII-S1 | Naiad-like | 48,200 | ~0.000 | 0.293980 | Inner regular |
| VIII-S2 | Thalassa-like | 50,100 | ~0.000 | 0.311078 | Inner regular |
| VIII-S3 | Despina-like | 52,500 | ~0.000 | 0.334656 | Inner regular |
| VIII-S4 | Galatea-like | 62,000 | ~0.000 | 0.428744 | Inner regular / ring interaction |
| VIII-S5 | Larissa-like | 73,500 | 0.001 | 0.554989 | Inner regular |
| VIII-S6 | Proteus-like | 117,600 | ~0.000 | 1.122315 | Large inner regular |
| VIII-S7 | Triton-like | 354,800 | ~0.000 | 5.876994 | Large retrograde captured moon |
| VIII-S8 | Nereid-like | 5,513,900 | 0.751 | 360.133039 | Distant eccentric irregular moon |

The Triton-like retrograde satellite is a major dynamical feature. Its capture may have reshaped the earlier satellite system and can drive tidal evolution. The Nereid-like orbit is highly eccentric; its pericentre/apocentre are approximately 1.38 million / 9.65 million km. It is well inside the simple Hill-radius scale but requires a multi-body stability test, especially with the massive retrograde Triton analogue.

## 7. ROCHE-LIMIT SCREEN FOR GIANT-PLANET RINGS

For a fluid satellite/ring-particle approximation, use:

`d_R ≈ 2.456 R_p (ρ_p/ρ_s)^(1/3)`

where (R_p) and (ρ_p) are parent-planet radius and mean density, and (ρ_s) is the particle density. This is a first-pass fluid Roche limit; rigid-body strength, particle cohesion, ring self-gravity, collisions and planetary harmonics alter the actual boundary.

Using the Model B giant-planet reference radii/densities:

| Parent | Reference radius (km) | Mean density (g/cm³) | Fluid Roche estimate for 0.9 g/cm³ icy particles (km) | For 2.5 g/cm³ rocky particles (km) |
|---|---:|---:|---:|---:|
| Planet V | 71,492 | 1.3262 | 199,806 | 142,138 |
| Planet VI | 60,268 | 0.6871 | 135,282 | 96,237 |
| Planet VII | 25,559 | 1.2700 | 70,409 | 50,087 |
| Planet VIII | 24,764 | 1.6380 | 74,257 | 52,825 |

These values are measured from the planet centre. They are screening radii, not final ring edges.

### 7.1 Ring architecture recommendation

| Parent | Proposed ring family | Physical starting point |
|---|---|---|
| Planet V | Faint dusty ring | Mostly dark fine dust/rock; optically thin, close to planet |
| Planet VI | Prominent bright ring | Predominantly water ice; broad main rings near the fluid Roche zone |
| Planet VII | Narrow dark rings | Dark, low-reflectivity particles; narrow bands within the Roche region |
| Planet VIII | Faint narrow rings/arcs | Dark dust/ice; shepherding and resonances likely needed to confine arcs |

A practical initial radial envelope, pending detailed particle and moon modelling:
- Planet V: approximately 1.4–2.3 planetary radii (about 100,000–164,000 km).
- Planet VI: approximately 1.1–2.3 planetary radii (about 66,000–139,000 km).
- Planet VII: approximately 1.5–2.0 planetary radii (about 38,000–51,000 km).
- Planet VIII: approximately 1.7–2.5 planetary radii (about 42,000–62,000 km).

These are deliberately broad analogue-inspired envelopes. For Planet V, the outer part of the suggested envelope may exceed the simple rocky-particle fluid Roche estimate; it is acceptable only for low-density dusty material or dynamically maintained material and must be revisited once particle properties are selected. Planet VI's outer envelope lies near the icy fluid Roche estimate, as expected for a Saturn-like ring system.

## 8. HILL-SPHERE CHECK

The earlier Model B Hill-screening report gives approximate prograde satellite outer screens:
- Planet IV: 529,000 km.
- Planet V: 25.996 million km.
- Planet VI: 32.107 million km.
- Planet VII: 34.326 million km.
- Planet VIII: 56.861 million km.

All regular moons listed above are well inside their parent's approximate prograde screen. The more distant irregular moons also fit within the raw distance scale, but high eccentricity, inclination and retrograde motion mean the 0.49-Hill rule cannot certify their stability.

## 9. DECISIONS AND REMAINING CHECKS

**First-pass architecture now specified**
- Planet IV: two small moons.
- Planet V: four large Galilean-style moons plus four inner ring-associated moons.
- Planet VI: eight major/regular moons plus a distant retrograde captured moon.
- Planet VII: six principal moons.
- Planet VIII: six inner moons, a Triton-like retrograde moon and a Nereid-like eccentric outer moon.
- Giant-planet ring zones estimated from Roche-limit physics and Solar System analogues.

**Still open before any moon becomes final canon**
1. Select each satellite's final physical mass/radius/composition; use JPL physical parameters as reference.
2. Integrate each complete satellite system with its parent J₂ and all major sibling moons.
3. Check resonant critical angles (especially Jupiter-like 1:2:4 and Saturnian moon resonances).
4. Add tidal dissipation and spin evolution for inner moons and Triton-like capture.
5. Refine ring particle sizes, density, optical depth, mass and shepherd moons.
6. Run long-term stability checks with the full satellite families.
7. Assign names only after the physical and observational registers are reviewed.

## 10. SOURCES

- NASA/JPL Solar System Dynamics — Planetary Satellite Mean Elements: https://ssd.jpl.nasa.gov/sats/elem/
- NASA/JPL Solar System Dynamics — Planetary Satellite Physical Parameters: https://ssd.jpl.nasa.gov/sats/phys_par/
- NASA Voyager Fact Sheet — Jupiter's major moons and distances: https://science.nasa.gov/mission/voyager/fact-sheet/
- NASA Solar System Exploration — Saturn's Rings: https://science.nasa.gov/saturn/rings/
- NASA Solar System Exploration — Moons: https://science.nasa.gov/solar-system/moons/

JPL warns that mean satellite elements describe general orbital shape and orientation and are not intended as precision ephemerides. The values above are first-pass mirror references, not exact simulated Earth-2319 moon orbits.

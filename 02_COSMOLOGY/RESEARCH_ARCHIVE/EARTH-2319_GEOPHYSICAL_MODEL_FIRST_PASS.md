# EARTH-2319 — GEOPHYSICAL MODEL (FIRST PASS)

**Project:** Writer's Corner  
**Model:** Model B — selective scaling  
**Status:** First-pass physically constrained model; proposed interior, not creator canon  
**Related active files:**  
- `../EARTH-2319_PLANETARY_DATA_AND_MOONS.md`
- `../EARTH-2319_COSMOS_MASTER_BLUEPRINT.md`

> This is a transparent two-layer density screen, not a full planetary equation-of-state solution. Its purpose is to establish a plausible direction and expose the consequences, not to pretend that we have seismic data for a fictional planet.

---

## 1. FIXED INPUTS

| Parameter | Earth-2319 working value | Basis |
|---|---:|---|
| Mean radius | 5,096.80672 km | 0.80 Earth |
| Mean diameter | 10,193.61344 km | Calculated |
| Mass | 3.8221888 × 10²⁴ kg | 0.64 Earth |
| Mean density | 6.89175 g/cm³ | Calculated from mass and volume |
| Equatorial gravity | approximately 9.80 m/s² | 0.64 / 0.80² |
| Escape velocity | approximately 10.01 km/s | 0.8944 Earth escape speed |
| Rotation | 22-hour mean solar day | Creator-established |
| Axial tilt | 23.44° | Working near-Earth analogue |
| Star/orbit | 1 L☉; a = 0.996290 AU | Active provisional baseline |

The target density is the difficult constraint. A simple scaled-down Earth with Earth's composition would not automatically reach 6.89 g/cm³. Earth-2319 needs a more metal-rich bulk composition, or another high-density compositional mechanism.

## 2. INTERIOR MODEL — TWO-LAYER SCREEN

### 2.1 Chosen first-pass composition

Use a differentiated iron-alloy core surrounded by a silicate mantle and thin crust. For a simple transparent estimate, assume:

- Mean core density: 10.5 g/cm³.
- Mean mantle density: 4.2 g/cm³.
- Target bulk density: 6.89175 g/cm³.

These are **effective layer-average densities** for this back-of-envelope model. They are not surface-pressure mineral densities and are not substitutes for pressure/temperature-dependent equations of state.

For a two-layer body, the core mass fraction f is estimated from:

`1/ρ_bulk = f/ρ_core + (1-f)/ρ_mantle`

Solving gives:

- Core mass fraction: **65.10%**.
- Mantle mass fraction: **34.90%**.
- Core mass: **2.4881 × 10²⁴ kg**.
- Mantle mass: **1.3341 × 10²⁴ kg**.

The core's volume fraction is smaller than its mass fraction because it is denser. Under the same simple layer-average assumptions:

- Core radius: approximately **3,839 km**.
- Core radius / planetary radius: approximately **0.753**.
- Silicate mantle thickness: approximately **1,258 km**, before adding a crust.

### 2.2 What this means physically

Earth-2319 is a **metal-rich terrestrial planet**, more Mercury-like in core proportion than Earth, but with a larger silicate mantle in absolute terms. A core containing roughly 65% of the planet's mass is a major departure from Earth's approximately one-third core mass fraction.

A plausible formation route is substantial early mantle stripping during one or more giant impacts, leaving a metal-rich remnant that later re-accreted some silicate material. This is a formation hypothesis, not a proven history. It must be compatible with the retained Moon-forming event and the planet's volatile inventory.

**Important limitation:** A real interior model must integrate hydrostatic balance, mass conservation and pressure-dependent equations of state from centre to surface. The simple two-layer result gives a useful starting architecture, but the precise core fraction and boundary radius could shift materially once iron-alloy compression, mantle mineral phases, temperature and light elements are included.

## 3. CORE STATE AND MAGNETIC FIELD

### 3.1 Proposed core structure

Working architecture:
1. Iron-nickel alloy core, with a modest amount of lighter alloying elements such as sulfur, silicon and oxygen.
2. A substantial electrically conducting **liquid outer-core region**.
3. A possible solid inner core, but its size and even its existence at the present epoch are not fixed yet.
4. Silicate mantle above the core; thin crust at the surface.

Do not force an Earth-sized solid inner core into Earth-2319. Its smaller mass and different composition mean the pressure-temperature path and freezing point can differ. A liquid conducting core can power a dynamo through thermal convection even before a solid inner core forms; compositional buoyancy from inner-core growth can strengthen or sustain convection later.

### 3.2 Dynamo conditions

A long-lived intrinsic magnetic field requires more than the presence of iron. It requires:
- A sufficiently large region of electrically conducting liquid.
- Sustained fluid motion, usually convection.
- A continuing energy source: secular cooling, latent heat and compositional buoyancy during crystallisation, or a combination.
- Rotation that helps organise the flow into a dynamo regime.

Earth-2319's 22-hour day is fast enough to make rotational organisation plausible. Its high core fraction gives it a large metal reservoir. Neither fact alone proves that a dynamo operates for billions of years; mantle heat extraction and core thermal history control that outcome.

**Working decision:** design Earth-2319 with an active but variable magnetic dynamo in its present era. Treat field strength, dipole tilt, reversals and secular variation as unresolved outputs of its geodynamo history—not arbitrary constants.

## 4. ROTATION AND FIGURE

The dimensionless rotational parameter is:

`q = ω²R³/(GM)`

Using the 22-hour solar day as a first approximation to spin rate gives:

- q ≈ **0.00327**.

This is close to Earth's rotational parameter (roughly 0.00346). Despite the smaller radius, the shorter day and lower mass largely compensate. Earth-2319 should therefore have a rotationally oblate figure of broadly Earth-like order, not a perfect sphere.

Do **not** assign Earth's J₂ coefficient directly. J₂ depends on the internal density distribution as well as spin. The metal-rich core changes the moment of inertia and gravitational harmonics. The first-pass rotational parameter is a screening result; a layered hydrostatic figure model is needed for J₂ and the exact equatorial/polar radii.

## 5. CRUST, MANTLE AND GEOLOGICAL ACTIVITY

A thinner silicate mantle than Earth's is a likely consequence of the metal-rich model. This does not automatically mean a dead planet. It changes the thermal and tectonic regime.

First-pass design:
- Differentiated silicate mantle with a solid lithosphere.
- Internal radiogenic heating from long-lived isotopes.
- Secular cooling from formation.
- Volcanism and tectonic activity are plausible, but global Earth-style plate tectonics is not guaranteed.
- A thinner mantle may transport heat differently; a stagnant-lid regime, episodic resurfacing or regional mobile-lid tectonics are all candidates.

**Working direction:** keep the planet geologically active enough to replenish its atmosphere and recycle volatiles, but do not canonise Earth-identical plate tectonics yet. The model needs a thermal-evolution check before selecting a definitive tectonic regime.

## 6. ATMOSPHERE — RETENTION AND PRESSURE

### 6.1 Escape-speed check

Earth-2319's escape velocity is approximately 10.01 km/s, lower than Earth's approximately 11.19 km/s. Its Earth-like surface gravity does not mean identical atmospheric escape behaviour: thermal escape depends on molecular mass and upper-atmosphere temperature, and non-thermal escape depends on stellar wind, ionospheric processes and magnetic interaction.

- Hydrogen and helium are difficult to retain over geological time in a warm terrestrial atmosphere.
- Nitrogen, oxygen, argon and heavier molecules are much easier to retain.
- Water can be replenished and lost through the hydrological and upper-atmosphere cycles.
- Geological outgassing and surface sinks/sources affect long-term atmospheric composition.

A magnetic field helps shape the magnetosphere and space-weather environment, but it is not a magic airtight shield. Atmospheric retention cannot be decided from magnetic-field presence alone.

### 6.2 Surface pressure and atmospheric mass

If the creator's intention is to retain **Earth-like atmospheric composition and the same surface pressure**, the total atmospheric mass does not need to equal Earth's.

Hydrostatic surface pressure is approximately:

`P_surface ≈ M_atm g / (4πR²)`

With Earth-2319 surface gravity approximately equal to Earth's and surface area equal to 0.80² = 0.64 Earth, the atmospheric mass required for the same surface pressure is approximately:

- **0.64 Earth atmospheric mass**, for the same mean surface pressure and gravity.
- Same dry-air composition can be retained as a separate composition choice.

If instead the intention is literally to place the **same total atmospheric mass** as Earth's onto the smaller surface, the first-order surface pressure becomes about **1/0.64 = 1.5625 times Earth's**. These are different design choices and must not be conflated.

**Recommended working choice:** preserve Earth's dry-air composition as the starting reference and use approximately Earth-like surface pressure. This implies approximately 64% of Earth's total atmospheric mass, before accounting for topography and atmospheric structure. This recommendation is a proposal pending creator confirmation.

### 6.3 Scale height

For an isothermal atmosphere, scale height is:

`H = kT/(m g)`

At the same temperature, mean molecular mass and gravity, Earth-2319 has approximately Earth's atmospheric scale height. Its smaller radius does not by itself make the atmosphere proportionally shorter or thinner vertically.

## 7. WATER AND HABITABILITY CONSEQUENCES

The orbit receives approximately 0.76% more mean stellar flux than Earth's current reference, a small difference. It does not determine surface temperature by itself.

The water cycle and climate still depend on:
- Atmospheric pressure and greenhouse-gas composition.
- Ocean fraction, depth and basin geometry.
- Cloud and ice albedo.
- Axial tilt and orbital eccentricity.
- Ocean and atmospheric circulation.
- Land distribution, topography and volcanic outgassing.

The established five-season concept can remain: Spring, Summer, Monsoon, Autumn and Winter. Monsoon is a regional climatic regime, not an equal fifth astronomical season. The Wetland's variable rainfall and the Wasteland's occasional rain can emerge from circulation, topography, ocean proximity and seasonal migration of rain belts. No special physics is needed.

## 8. FIRST-PASS MODEL DECISIONS

| Topic | First-pass working direction | Confidence |
|---|---|---|
| Bulk composition | Metal-rich differentiated terrestrial planet | Strongly implied by target density |
| Core mass fraction | ~65% in the illustrative two-layer model | Low-to-moderate; EOS needed |
| Core radius | ~3,839 km in the illustrative model | Low; depends on layer densities |
| Mantle thickness | ~1,258 km before crust | Low; depends on layer densities |
| Core state | Conducting liquid outer region; inner-core state open | Physically plausible |
| Magnetic field | Active present-day dynamo as a worldbuilding target | Plausible, not yet thermally demonstrated |
| Crust/tectonics | Active geology; exact tectonic regime open | Open |
| Rotation parameter q | ~0.00327 | Calculated first-pass |
| J₂ | Do not assign yet | Requires layered figure model |
| Atmosphere | Earth-like composition and near-Earth pressure recommended | Proposal |
| Atmospheric mass at same pressure | ~0.64 Earth atmosphere mass | Calculated hydrostatic scaling |
| Water/climate | Earth-like liquid-water cycle; circulation shaped by geography | Broad proposal |

## 9. WHAT WOULD MAKE THIS MODEL MORE REALISTIC

The next level of precision would require:
1. A pressure-dependent iron-alloy and silicate equation of state.
2. Radial integration of hydrostatic equilibrium and mass conservation.
3. A thermal evolution model for core and mantle.
4. A geodynamo feasibility assessment using core heat flux and rotation.
5. A hydrostatic figure calculation for flattening and J₂.
6. Atmospheric escape modelling for the selected stellar activity and upper-atmosphere temperature.
7. A climate-energy balance using the final atmosphere, oceans and geography.

This first-pass model does not claim those computations have been completed.

## 10. SOURCES

- NASA, Facts About Earth — layer structure and planetary overview: https://science.nasa.gov/earth/facts/
- NASA, Earth's Magnetosphere — liquid iron-nickel outer core and geodynamo: https://science.nasa.gov/science-research/earth-science/earths-magnetosphere-protecting-our-planet-from-harmful-space-energy/
- USGS, The Interior of the Earth — seismic constraints, core and mantle evidence: https://pubs.usgs.gov/gip/interior/index.html
- Tikoo & Evans (2022), *Dynamos in the Inner Solar System*, Annual Review of Earth and Planetary Sciences: https://doi.org/10.1146/annurev-earth-032320-102418
- Valencia, O'Connell & Sasselov (2006), *Internal structure of massive terrestrial planets*: https://doi.org/10.1016/j.icarus.2005.11.021
- Sotin, Jackson & Seager (2010), *Terrestrial Planet Interiors*: https://web.gps.caltech.edu/~jackson/pdf/SotinJacksonSeager2010_Exoplanets.pdf
- NASA NSSDC, Earth Fact Sheet — atmospheric composition, pressure and mass reference: https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
- Schnepf et al. (2025), *Atmospheric Mass Flux as a Function of Ionospheric Emission on Unmagnetized Earth*: https://doi.org/10.1029/2024JA033663

The references establish the physical framework; they do not independently validate the fictional planet's exact interior or long-term evolution.

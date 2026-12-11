# EARTH-2319 — WORKING SYSTEM DYNAMICAL ARCHITECTURE

**Department:** 02 — Cosmology  
**Status:** ACTIVE TECHNICAL BASELINE FOR WORLD BUILDING; numerical certification remains limited  
**Model:** Model B — selective scaling  
**Central star:** SUN-1268  
**Reference epoch:** Year 1, Day 1, northern vernal equinox (existing fictional epoch)  
**Authority:** Creator-approved names and world constraints; technical orbital values below are the active engineering proposal, not a claim of completed full-system integration.

> **Archive protection:** This document is additive. It does not replace, delete, or rewrite historical Model A/B comparisons, old satellite catalogues, earlier orbital elements, numerical screens, agent reviews, or failed calibration runs. Older records remain available as historical evidence. Where they conflict with the active Model B input set, the conflict is explicitly identified.

## 1. Active system definition

- SUN-1268 is a single G2V, solar-twin baseline: 1.000 solar mass, 1.000 solar radius, 1.000 solar luminosity, approximately 5,772 K, approximate solar-age analogue.
- The system contains eight major planets in the established order.
- All eight planets orbit SUN-1268 in the same prograde orbital direction.
- Each planet rotates about its own axis. Planetary spin direction is independent of orbital direction.
- The system is in ANTARIKSH-0314. AGNI-9001 and MEGHAVAN-9002 are separate galactic objects, not members of the SUN-1268 planetary system.
- The main asteroid belt is between MANGAL-7682 and BRIHASPATI-1432.
- YAMA-6821, RAHU-3553 and KETU-4958 are canon dwarf-planet names. Their orbital placements are set as working technical positions in Section 8.

## 2. Critical model reconciliation

The active Model B physical register specifies EARTH-2319 as 0.80 Earth radii and 0.64 Earth masses, with approximately Earth-like surface gravity. SUN-1268 is 1.00 solar mass.

Some later numerical reports instead used 0.88 Earth masses and a 5,989 km radius, with a 376,706 km Moon. Those runs are valuable historical experiments but do not validate the active Model B physical model. The active Model B Moon solution is approximately 336,425 km for the 33-local-day mean synodic target.

**Rule for new work:** use 0.64 Earth masses, 0.80 Earth radii, 1 solar mass star, a=0.996290 AU and the 336,425 km Moon as the active Model B inputs. Preserve 0.88-mass / 376,706-km runs as separate historical branches.

## 3. Planetary orbital architecture

The following osculating elements retain the existing common reference epoch and the orbital-element register's chosen orientations and phases. a is semi-major axis; e eccentricity; i inclination to EARTH-2319's reference orbital plane; Ω ascending node; ω argument of periapsis; M₀ mean anomaly at epoch. For EARTH-2319, the reference plane defines i=0 and longitude of periapsis ϖ is used.

| Planet | a (AU) | e | i | Ω / ω / M₀ (degrees) | Mass (Earth) | Kepler period | Local 22-h days | Approx. equatorial gravity | Sidereal spin | Obliquity | Spin |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| BUDH-2311 | 0.39 | 0.02 | 0.7° | 35 / 110 / 35 | 0.055274 M⊕ | 88.960 d | 97.047 local d | 3.70 | 58.6462 h/d | 0.034° | prograde |
| SHUKRA-9058 | 0.7 | 0.025 | 1.1° | 82 / 245 / 118 | 0.814999 M⊕ | 213.917 d | 233.364 local d | 8.87 | -243.018 h/d | 177.36° | retrograde |
| EARTH-2319 | 0.99629 | 0.0167 | 0° | — / ϖ=102 / 76.1331 | 0.64 M⊕ | 363.226 d | 396.246 local d | 9.80 | 0.9143591 h/d | 23.44° | prograde |
| MANGAL-7682 | 1.52 | 0.035 | 1.6° | 140 / 35 / 250 | 0.107447 M⊕ | 684.485 d | 746.711 local d | 3.71 | 1.02595676 h/d | 25.19° | prograde |
| BRIHASPATI-1432 | 5.2 | 0.045 | 1° | 210 / 160 / 75 | 317.828361 M⊕ | 4329.086 d | 4722.640 local d | 24.79 | 0.41354 h/d | 3.13° | prograde |
| SHANI-7714 | 9.6 | 0.035 | 2° | 260 / 300 / 190 | 95.160888 M⊕ | 10862.836 d | 11850.367 local d | 10.44 | 0.44401 h/d | 26.73° | prograde |
| ARUN-1332 | 19.2 | 0.05 | 1.2° | 320 / 70 / 320 | 14.535738 M⊕ | 30728.460 d | 33521.956 local d | 8.87 | -0.71833 h/d | 97.77° | retrograde/extreme obliquity |
| VARUN-3324 | 30.1 | 0.04 | 1.8° | 15 / 220 / 15 | 17.147737 M⊕ | 60316.619 d | 65799.948 local d | 11.15 | 0.67125 h/d | 28.32° | prograde |

All orbital periods are two-body Kepler estimates using the 1-solar-mass star and the listed planet mass. They are not measured N-body mean periods. The eight planet orbital elements are inherited from the existing active Model B epoch register; no orbital orientation or epoch phase has been silently changed.

### 3.1 Perihelion, aphelion and Hill radii

| Planet | Perihelion (AU) | Aphelion (AU) | Approx. Hill radius (million km) |
|---|---:|---:|---:|
| BUDH-2311 | 0.3822 | 0.3978 | 0.222 |
| SHUKRA-9058 | 0.6825 | 0.7175 | 0.979 |
| EARTH-2319 | 0.97965 | 1.01293 | 1.285 |
| MANGAL-7682 | 1.4668 | 1.5732 | 1.081 |
| BRIHASPATI-1432 | 4.9660 | 5.4340 | 53.108 |
| SHANI-7714 | 9.2640 | 9.9360 | 65.591 |
| ARUN-1332 | 18.2400 | 20.1600 | 70.124 |
| VARUN-3324 | 28.8960 | 31.3040 | 116.160 |

Hill radius is a first-order sphere-of-influence scale, not the actual stable boundary for every satellite orbit. Prograde satellite stability is usually more restrictive than the full Hill radius; eccentricity, inclination, oblateness and perturbations matter.

### 3.2 Adjacent-planet spacing screen

Using the active Model B masses and nominal semi-major axes, adjacent planets are widely separated in mutual Hill radii:

| Adjacent pair | Nominal spacing (mutual Hill radii) |
|---|---:|
| BUDH–SHUKRA | 59.55 |
| SHUKRA–EARTH | 30.82 |
| EARTH–MANGAL | 45.85 |
| MANGAL–BRIHASPATI | 16.04 |
| BRIHASPATI–SHANI | 7.98 |
| SHANI–ARUN | 13.92 |
| ARUN–VARUN | 13.97 |

This is a geometric spacing screen only. It is reassuring for a first-pass architecture, but it is not a substitute for integrating the active Model B masses and common-epoch phases. BRIHASPATI–SHANI is the tightest pair by this metric and remains the priority pair for future resonance/phase sensitivity checks.

### 3.3 Candidate period ratios

- BRIHASPATI / SHANI: approximately 2.509; near but not exactly 5:2. Existing 100,000-year test did not confirm stable resonant libration.
- ARUN / VARUN: approximately 1.963; near 2:1. Existing 100,000-year test found tested 2:1 angles circulating, not librating.
- Do not describe either pair as locked in resonance. They are near-commensurate only.

## 4. Rotation, seasons and the meaning of a day

The 22-hour EARTH-2319 day is the **mean solar day**, not its spin period relative to distant stars. The active first-order sidereal spin is approximately 21 h 56 min 40.6 s. All other rotation periods in the table are sidereal spin periods inherited from the planetary physical register.

- All planetary orbital motion is prograde around SUN-1268.
- SHUKRA rotates retrograde.
- ARUN has an extreme 97.77° obliquity; its spin is effectively tipped onto its side and is retrograde under the standard convention.
- The other planets rotate prograde.
- Axial obliquities are measured relative to each planet's orbital normal. For ARUN, moon inclinations must be measured relative to its highly tilted equatorial plane when describing regular satellites.
- EARTH-2319's 23.44° obliquity and e=0.0167 give a familiar seasonal starting geometry. Long-term obliquity/precession cycles still depend on spin-axis dynamics and satellite torques.

## 5. EARTH-2319 and CHANDRA-2357

| Property | Active Model B value |
|---|---:|
| Planet mean radius | 5,096.807 km |
| Planet mass | 0.640000 Earth masses |
| Mean density | 6.8917 g/cm³ |
| Mean solar day | 22 hours |
| Sidereal rotation | 21 h 56 min 40.6 s |
| Axial obliquity | 23.44° |
| Solar-orbit a / e | 0.996290 AU / 0.0167 |
| Moon semi-major axis | 336,425 km |
| Moon eccentricity | 0.055 |
| Moon pericentre / apocentre | approximately 317,921 / 354,929 km |
| Moon sidereal period | 27.9245 standard days |
| Moon mean synodic period | 30.25 standard days = 33 local days |
| Moon mass | approximately 0.007872 Earth masses |
| Moon mean diameter | approximately 2,995 km at lunar-like density |

The Moon's orbit is about 0.262 of the planet's approximate Hill radius, inside a rough prograde stability envelope and well outside a first-pass fluid Roche limit. The 33-local-day value is a mean synodic target, not a fixed duration for every lunation.

The 396.246307-local-day isolated Keplerian sidereal year is close to the 63/256 civil-calendar mean of 396.24609375 local days (about 16.85 seconds difference per year). This is **not yet a validated tropical/equinox-year match**. The existing one-year N-body calibration report found the first solar-longitude return earlier than the target; that run used the conflicting 0.88-mass Earth model. The active 0.64-mass Model B must receive a fresh multi-year equinox-return calibration before a precision civil almanac is published.

## 6. Moon orbital architecture — all named moons

The catalogue below assigns every canon-named moon a working semi-major axis, eccentricity, inclination and two-body orbital period. Distances are measured from the centre of the parent planet, in kilometres. For regular giant-planet moons, inclination is relative to the parent equatorial plane; for irregular moons it is relative to that same plane, with values above 90° indicating retrograde motion. CHANDRA's inclination retains the existing ecliptic-reference convention. The period is a Kepler estimate using the parent mass; satellite masses are neglected except for CHANDRA and KALA where a small correction is included.

**The orbital values are a complete initial layout for worldbuilding and a future N-body starting model. They are not claimed as already integrated or proven stable.** The phase seeds (Ω, ω, M₀) in the companion CSV are deterministic initial guesses only. They are not observational facts and must be adjusted if a full mutual-satellite integration reveals close approaches or resonance problems.

| Parent | Moon | a (km) | e | i | Kepler period | Orbital family | Reference plane |
|---|---|---:|---:|---:|---:|---|---|
| EARTH-2319 | CHANDRA-2357 | 336,425 | 0.055 | 5.10° | 28.096 d | Single major moon | heliocentric reference plane |
| MANGAL-7682 | RAKTIMA-4216 | 12,000 | 0.015 | 1.00° | 0.462 d | Inner irregular prograde | parent equator |
| MANGAL-7682 | CHHAYA-8073 | 34,000 | 0.025 | 1.80° | 2.203 d | Outer irregular prograde | parent equator |
| BRIHASPATI-1432 | DEVIKA-1001 | 420,000 | 0.001 | 0.30° | 1.759 d | Principal regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | SOMIRA-1002 | 670,000 | 0.003 | 0.20° | 3.543 d | Principal regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | VAJRA-1003 | 1,070,000 | 0.002 | 0.40° | 7.151 d | Principal regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | AMRITA-1004 | 1,880,000 | 0.004 | 0.50° | 16.655 d | Principal regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | TARINI-1005 | 2,400,000 | 0.002 | 0.20° | 24.022 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | KIRANA-1006 | 2,600,000 | 0.003 | 0.35° | 27.087 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | VAYUNI-1007 | 2,800,000 | 0.004 | 0.50° | 30.272 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | MEGHIKA-1008 | 3,000,000 | 0.005 | 0.65° | 33.572 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | PRANAVI-1009 | 3,200,000 | 0.002 | 0.80° | 36.985 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ARUNIKA-1010 | 3,400,000 | 0.003 | 0.20° | 40.506 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | JYOTSNA-1011 | 3,600,000 | 0.004 | 0.35° | 44.132 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | DHARINI-1012 | 3,800,000 | 0.005 | 0.50° | 47.860 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | NIRALI-1013 | 4,000,000 | 0.002 | 0.65° | 51.688 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | RUCHIRA-1014 | 4,200,000 | 0.003 | 0.80° | 55.613 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ISHANI-1015 | 4,400,000 | 0.004 | 0.20° | 59.632 d | Inner regular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | AVYUKTA-1016 | 6,000,000 | 0.005 | 3.00° | 94.957 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | KALINDI-1017 | 6,400,000 | 0.008 | 5.00° | 104.609 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | SHAILI-1018 | 6,800,000 | 0.011 | 7.00° | 114.568 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | MRINALI-1019 | 7,200,000 | 0.014 | 9.00° | 124.824 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | TANVI-1020 | 7,600,000 | 0.005 | 11.00° | 135.370 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | VARNIKA-1021 | 8,000,000 | 0.008 | 13.00° | 146.196 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | KAVERI-1022 | 8,400,000 | 0.011 | 3.00° | 157.297 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ANVITA-1023 | 8,800,000 | 0.014 | 5.00° | 168.665 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | RITIKA-1024 | 9,200,000 | 0.005 | 7.00° | 180.295 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | AHALYA-1025 | 9,600,000 | 0.008 | 9.00° | 192.180 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | SARIKA-1026 | 10,000,000 | 0.011 | 11.00° | 204.315 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | NAYANA-1027 | 10,400,000 | 0.014 | 13.00° | 216.696 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | KAMALA-1028 | 10,800,000 | 0.005 | 3.00° | 229.317 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | VASUNDHARA-1029 | 11,200,000 | 0.008 | 5.00° | 242.174 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | MALLIKA-1030 | 11,600,000 | 0.011 | 7.00° | 255.263 d | Middle irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ADHIRA-1031 | 12,500,000 | 0.005 | 10.00° | 285.539 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | BHAVIKA-1032 | 12,800,000 | 0.007 | 13.00° | 295.880 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | CHANDRIKA-1033 | 13,100,000 | 0.009 | 16.00° | 306.343 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | DEEPTI-1034 | 13,400,000 | 0.011 | 19.00° | 316.926 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ESHANA-1035 | 13,700,000 | 0.005 | 22.00° | 327.629 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | GAURI-1036 | 14,000,000 | 0.007 | 25.00° | 338.449 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | HARINI-1037 | 14,300,000 | 0.009 | 28.00° | 349.386 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | INDIRA-1038 | 14,600,000 | 0.011 | 10.00° | 360.438 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | JIVIKA-1039 | 14,900,000 | 0.005 | 13.00° | 371.604 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | KALYANI-1040 | 15,200,000 | 0.007 | 16.00° | 382.883 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | LAVANYA-1041 | 15,500,000 | 0.009 | 19.00° | 394.274 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | MADHAVI-1042 | 15,800,000 | 0.011 | 22.00° | 405.776 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | NANDINI-1043 | 16,100,000 | 0.005 | 25.00° | 417.388 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | OJASVI-1044 | 16,400,000 | 0.007 | 28.00° | 429.108 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | PADMAJA-1045 | 16,700,000 | 0.009 | 10.00° | 440.936 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | QIRANI-1046 | 17,000,000 | 0.011 | 13.00° | 452.871 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | RASHMI-1047 | 17,300,000 | 0.005 | 16.00° | 464.911 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | SAMIRA-1048 | 17,600,000 | 0.007 | 19.00° | 477.057 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | TRISHALA-1049 | 17,900,000 | 0.009 | 22.00° | 489.306 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | URVASHI-1050 | 18,200,000 | 0.011 | 25.00° | 501.658 d | Outer irregular prograde | BRIHASPATI equator |
| BRIHASPATI-1432 | VEDIKA-1051 | 19,000,000 | 0.002 | 150.00° | 535.095 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | YAMINI-1052 | 19,233,333 | 0.003 | 153.00° | 544.983 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ZARINA-1053 | 19,466,667 | 0.004 | 156.00° | 554.930 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ABHIRA-1054 | 19,700,000 | 0.005 | 159.00° | 564.937 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | BHAIRAVI-1055 | 19,933,333 | 0.006 | 162.00° | 575.004 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | CHITRALI-1056 | 20,166,667 | 0.002 | 165.00° | 585.130 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | DAKSHINI-1057 | 20,400,000 | 0.003 | 150.00° | 595.314 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ESHITA-1058 | 20,633,333 | 0.004 | 153.00° | 605.557 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | FALGUNI-1059 | 20,866,667 | 0.005 | 156.00° | 615.858 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | GUNJIKA-1060 | 21,100,000 | 0.006 | 159.00° | 626.217 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | HEMALI-1061 | 21,333,333 | 0.002 | 162.00° | 636.633 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ILAVATI-1062 | 21,566,667 | 0.003 | 165.00° | 647.106 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | JANHAVI-1063 | 21,800,000 | 0.004 | 150.00° | 657.636 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | KSHAMA-1064 | 22,033,333 | 0.005 | 153.00° | 668.223 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | LEKHIKA-1065 | 22,266,667 | 0.006 | 156.00° | 678.865 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | MOKSHITA-1066 | 22,500,000 | 0.002 | 159.00° | 689.564 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | NIRUPAMA-1067 | 22,733,333 | 0.003 | 162.00° | 700.318 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | PARINITA-1068 | 22,966,667 | 0.004 | 165.00° | 711.128 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | RANJANA-1069 | 23,200,000 | 0.005 | 150.00° | 721.993 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | SHARVANI-1070 | 23,433,333 | 0.006 | 153.00° | 732.912 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | TULIKA-1071 | 23,666,667 | 0.002 | 156.00° | 743.886 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | VAIDEHI-1072 | 23,900,000 | 0.003 | 159.00° | 754.914 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | YASHASVI-1073 | 24,133,333 | 0.004 | 162.00° | 765.997 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | ANURADHA-1074 | 24,366,667 | 0.005 | 165.00° | 777.132 d | Distant irregular retrograde | BRIHASPATI equator |
| BRIHASPATI-1432 | BHUMIKA-1075 | 24,600,000 | 0.006 | 150.00° | 788.322 d | Distant irregular retrograde | BRIHASPATI equator |
| SHANI-7714 | NIRJARA-2101 | 186,000 | 0.002 | 0.30° | 0.947 d | Regular prograde | parent equator |
| SHANI-7714 | PRATYUSHA-2102 | 238,000 | 0.003 | 0.40° | 1.371 d | Regular prograde | parent equator |
| SHANI-7714 | SHAILENDRA-2103 | 295,000 | 0.004 | 0.50° | 1.892 d | Regular prograde | parent equator |
| SHANI-7714 | TAMRA-2104 | 377,000 | 0.005 | 0.60° | 2.733 d | Regular prograde | parent equator |
| SHANI-7714 | KSHITIJ-2105 | 527,000 | 0.006 | 0.70° | 4.517 d | Regular prograde | parent equator |
| SHANI-7714 | VAIRAGI-2106 | 1,220,000 | 0.028 | 0.30° | 15.911 d | Regular prograde | parent equator |
| SHANI-7714 | RUDRANI-2107 | 1,480,000 | 0.015 | 0.50° | 21.260 d | Regular prograde | parent equator |
| SHANI-7714 | HIMANI-2108 | 1,860,000 | 0.012 | 0.80° | 29.953 d | Regular prograde | parent equator |
| SHANI-7714 | ARANYA-2109 | 3,560,000 | 0.030 | 1.20° | 79.313 d | Regular prograde | parent equator |
| SHANI-7714 | VISHALA-2110 | 8,000,000 | 0.120 | 12.00° | 267.179 d | Irregular; direction per inclination convention | parent equator |
| SHANI-7714 | MRIGANKA-2111 | 12,900,000 | 0.160 | 150.00° | 547.082 d | Irregular; direction per inclination convention | parent equator |
| SHANI-7714 | SUDARSHAN-2112 | 18,000,000 | 0.200 | 158.00° | 901.730 d | Irregular; direction per inclination convention | parent equator |
| ARUN-1332 | NILAYA-3101 | 130,000 | 0.001 | 0.20° | 1.416 d | Regular equatorial prograde | parent equator |
| ARUN-1332 | VAMIKA-3102 | 191,000 | 0.002 | 0.30° | 2.522 d | Regular equatorial prograde | parent equator |
| ARUN-1332 | SHARADA-3103 | 266,000 | 0.003 | 0.40° | 4.145 d | Regular equatorial prograde | parent equator |
| ARUN-1332 | TARAKSHI-3104 | 436,000 | 0.004 | 0.50° | 8.698 d | Regular equatorial prograde | parent equator |
| ARUN-1332 | HIMADRI-3105 | 584,000 | 0.005 | 0.60° | 13.483 d | Regular equatorial prograde | parent equator |
| ARUN-1332 | PRAVIRA-3106 | 1,900,000 | 0.080 | 12.00° | 79.124 d | Irregular satellite | parent equator |
| ARUN-1332 | KETAKI-3107 | 4,300,000 | 0.120 | 25.00° | 269.390 d | Irregular satellite | parent equator |
| ARUN-1332 | YUVIKA-3108 | 7,500,000 | 0.180 | 155.00° | 620.541 d | Irregular satellite | parent equator |
| VARUN-3324 | JALADHI-4101 | 70,000 | 0.001 | 0.20° | 0.515 d | Regular equatorial prograde | parent equator |
| VARUN-3324 | NEERJA-4102 | 85,000 | 0.002 | 0.30° | 0.689 d | Regular equatorial prograde | parent equator |
| VARUN-3324 | SINDHURA-4103 | 105,000 | 0.003 | 0.40° | 0.946 d | Regular equatorial prograde | parent equator |
| VARUN-3324 | VARSHA-4104 | 125,000 | 0.004 | 0.50° | 1.229 d | Regular equatorial prograde | parent equator |
| VARUN-3324 | SAGARI-4105 | 150,000 | 0.006 | 0.70° | 1.616 d | Regular equatorial prograde | parent equator |
| VARUN-3324 | AMBUDHI-4106 | 355,000 | 0.010 | 0.50° | 5.884 d | Regular equatorial prograde | parent equator |
| VARUN-3324 | TARANGINI-4107 | 7,500,000 | 0.200 | 157.00° | 571.328 d | Outer captured retrograde | parent equator |
| YAMA-6821 | KALA-6822 | 20,000 | 0.010 | 1.00° | 6.978 d | Small prograde satellite | YAMA equator |

### 6.1 Satellite-system checks

- **EARTH-2319:** CHANDRA's 336,425 km orbit is approximately 0.262 Hill radii.
- **MANGAL-7682:** both small moons lie very close to the planet compared with its Hill radius; their orbital distances are comfortably outside the rough Roche limit for small rocky bodies.
- **BRIHASPATI-1432:** the 75 moons are divided into four principal regular moons, 11 inner regular moonlets, 15 middle irregular prograde bodies, 20 outer irregular prograde bodies and 25 distant irregular retrograde bodies. The outermost retrograde semi-major axis is 24.6 million km; this is about 0.463 of BRIHASPATI's Hill radius. Its eccentricity makes apocentre more important than semi-major axis alone, so this group requires the highest-priority satellite N-body check. The 20 outer prograde bodies remain inside 13.6 million km (~0.256 Hill radii).
- **SHANI-7714:** nine named regular moons are placed inside 3.56 million km; three outer bodies occupy more distant irregular orbits. Their inclinations and directions are specified in the catalogue.
- **ARUN-1332:** five regular moons orbit near the equatorial plane; three more distant irregular satellites are included. Because ARUN's obliquity is 97.77°, the regular moon plane is highly tilted relative to the heliocentric orbital plane.
- **VARUN-3324:** six inner regular moons are followed by one distant retrograde captured moon.
- **YAMA-6821:** KALA-6822 is a small satellite at 20,000 km; the exact moon mass and size remain a minor-body physical-design input.

The 75 BRIHASPATI satellites and other moon systems have assigned orbital geometry, but no individual moon masses/diameters have been assigned for every small satellite. A true all-moon N-body certification needs those masses, parent J₂ values, spin poles, and complete epoch states. The architecture deliberately avoids claiming that such a run has already been performed.

## 7. SHANI-7714 — VIRAJ VALAYA ring architecture

VIRAJ VALAYA is the canon ring-system name. VIRAJ-2199 is the canon former moon in the fictional tidal-disruption history.

- SHANI mean radius is approximately 58,232 km.
- Adopt a working ring zone from 70,000 to 140,000 km from SHANI's centre, entirely inside the approximate icy Roche boundary.
- VIRAJ-2199 is disrupted after orbital evolution brings it inside the Roche region; debris spreads into a flattened equatorial ring.
- Ring particles are predominantly water ice with dust and rocky contamination.
- The ring plane follows SHANI's equator.
- The five canon divisions are retained in radial order:

| Division | Working radial zone (km from centre) |
|---|---:|
| PRATHAM | 70,000–82,000 |
| MADHYAM | 82,000–98,000 |
| DEEPTA | 98,000–112,000 |
| SHWETA | 112,000–128,000 |
| ANANT | 128,000–140,000 |

These are design zones, not measured sharp edges. Gaps, optical depth, particle-size distribution, shepherd moons, total ring mass and lifetime remain uncalculated. The named moons begin outside the main ring zone.

For scientific context: all four Solar System giant-planet analogues can possess rings. SHANI's rings are the dominant bright and visually obvious system. BRIHASPATI may have a very faint dusty ring; ARUN may have narrow dark rings; VARUN may have faint dusty rings/arcs. These additional rings are not separately named and are not intended to rival VIRAJ VALAYA in prominence.

## 8. Dwarf planets and their orbital placements

The three canon dwarf-planet names are retained. The following orbital placements are the active working design:

| Dwarf planet | Region | a (AU) | e | i | Perihelion (AU) | Aphelion (AU) | Period | Orbital rationale |
|---|---|---:|---:|---:|---:|---:|---:|---|
| YAMA-6821 | HIM-VARTUL | 39.40 | 0.250 | 17° | 29.55 | 49.25 | 247.31 yr | Pluto-like 3:2 resonance candidate with VARUN |
| RAHU-3553 | HIM-VARTUL | 47.78 | 0.080 | 8° | 43.96 | 51.60 | 330.27 yr | Near 2:1 period commensurability with VARUN |
| KETU-4958 | VIKSHIPTA-MANDAL | 65.00 | 0.180 | 22° | 53.30 | 76.70 | 524.05 yr | Detached/scattered outer orbit; avoids direct radial overlap with RAHU's nominal path |

The YAMA–VARUN 3:2 and RAHU–VARUN 2:1 labels are **resonance candidates**, not proven resonant captures. A resonance is confirmed only if the relevant critical angle librates in a converged integration. YAMA's perihelion crosses VARUN's radial band in a simple radial plot; a stable Pluto-like configuration therefore depends on genuine 3:2 resonant phase protection. That protection is not yet numerically verified. KETU's perihelion is beyond RAHU's nominal aphelion, reducing simple radial overlap.

Dwarf-planet masses, radii, densities, spin states and exact moon dynamics remain to be assigned or confirmed. Their low masses mean they are not expected to materially alter the eight major planets, but their own mutual and resonance stability must still be tested.

## 9. Small-body regions, Trojans and comets

### 9.1 Named populations

| Population | Canon name | Working heliocentric placement |
|---|---|---|
| Main asteroid belt | ASHMA-PATTI | approximately 2.1–3.4 AU |
| Kuiper Belt analogue | HIM-VARTUL | broad classical/resonant population beyond VARUN; roughly 35–50 AU |
| Scattered disc | VIKSHIPTA-MANDAL | scattered/detached trans-Neptunian population, including KETU |
| Oort-cloud analogue | ANANT-MEGH | distant, approximately spherical comet reservoir; broad thousands to tens of thousands of AU |

The asteroid belt is not a solid band. Jupiter's resonances produce depleted zones. Approximate major inner-belt resonance gaps include the 3:1 (~2.50 AU), 5:2 (~2.82 AU), 7:3 (~2.96 AU) and 2:1 (~3.28 AU) commensurabilities with BRIHASPATI.

Trojans may occupy the stable L4/L5 regions about 60° ahead of and behind BRIHASPATI, and possibly other giant planets. Centaurs occupy dynamically unstable transition orbits among the giant planets. Near-Earth objects can approach or cross EARTH-2319's orbit.

### 9.2 Recurring named visitors

Keplerian semimajor axes below are inferred from the canon recurrence periods around a one-solar-mass star. They assume the recurrence period is the object's orbital period.

| Object | Recurrence | Implied a (AU) | Working perihelion q (AU) | Implied e | Notes |
|---|---:|---:|---:|---:|---|
| DHUNI'S TARA | 75.5 yr | 17.86 | 0.80 | 0.9552 | Highly eccentric, active/naked-eye comet |
| PANGA | 133.5 yr | 26.12 | 1.00 | 0.9617 | Debris stream intersects Earth's orbital region |
| DAMAK | 264 yr | 41.15 | 0.90 | 0.9781 | Large body from the outer-system region; recurrence is a design target |
| MHRA | 6.5 yr | 3.48 | 0.90 | 0.7416 | Asteroid-belt-derived visitor; gravitational encounters can perturb fragments |

These are derived first-pass orbital scales. Exact inclination, node, perihelion argument and epoch phase remain open. PANGA's particles may be perturbed by Earth during close encounters; gravitational perturbation does not mean that Earth automatically captures every fragment. DAMAK's claimed first appearance about 15 million years ago is a chronology fact in the setting, not a consequence of the 264-year orbital period.

## 10. Galactic objects — not solar-system members

- **AGNI-9001:** ancient supernova remnant, provisionally about 25,000 light-years from the SUN-1268 system within ANTARIKSH-0314.
- **MEGHAVAN-9002:** separate star-forming nebula elsewhere in ANTARIKSH-0314; no exact distance assigned.
- **DHRUV-TARA:** named northern navigation star visible from EARTH-2319; precise galactic coordinates and proper-motion data remain open.

No planet or moon orbit is assigned to AGNI-9001 or MEGHAVAN-9002. They are distant galactic objects.

## 11. What is numerically checked, and what is not

### Checked analytically in this technical pass
- Keplerian periods for the eight planets using active Model B masses.
- Perihelion/aphelion distances from the inherited a/e values.
- First-order Hill radii and adjacent mutual-Hill spacing.
- Keplerian periods for all 106 named moons using the parent masses.
- Moon orbital radii and eccentricities assigned within broad parent Hill-sphere envelopes.
- Dwarf-planet orbital periods and perihelia/aphelia from their proposed a/e.
- Comet semimajor axes implied by their recurrence periods.

### Not yet certified
- A full active-Model-B N-body integration with the corrected 0.64 Earth-mass home world.
- A multi-year equinox/tropical-year calibration against the 396/397-day calendar.
- The complete 106-moon mutual-gravity model: minor-moon masses and sizes, parent J₂ values and all initial state vectors are not yet fixed.
- Resonance libration for BRIHASPATI–SHANI, ARUN–VARUN, YAMA–VARUN or RAHU–VARUN.
- Long-term tidal evolution of CHANDRA and all other moons.
- Ring mass, particle-size distribution, shepherd moon dynamics and lifetime.
- Billion-year or geological-time orbital stability.
- Precise comet apparition dates, impact probabilities and meteor-shower intensity.
- Exact galactic coordinates and stellar evolution of AGNI-9001 / MEGHAVAN-9002.

### Important archived conflict to retain

The 10,000-year and 100,000-year leap + J₂ screens used 0.88 Earth masses for EARTH-2319, not active Model B's 0.64. Their outputs remain historical exploratory results. They must not be cited as direct validation of this active configuration. The 100,000-year report also did not confirm stable BRIHASPATI–SHANI 5:2 or ARUN–VARUN 2:1 resonant libration.

The one-year N-body calibration report exposed a solar-longitude return mismatch and explicitly failed its calendar calibration gate. That result is also preserved; a fresh active-Model-B multi-year calibration is required before precision almanac use.

## 12. Geology handoff — what Earth geology can safely use

For the next EARTH-2319 geology chat, use this technical baseline:

1. SUN-1268: 1 solar mass and luminosity.
2. EARTH-2319: 0.64 Earth masses, 0.80 Earth radii, approximately 1g surface gravity.
3. Earth orbit: a=0.996290 AU, e=0.0167, inclination zero in the system reference plane.
4. Mean solar day: 22 hours; sidereal spin approximately 21 h 56 min 40.6 s.
5. Axial tilt: 23.44°.
6. CHANDRA-2357: a=336,425 km, e=0.055, mean 33-local-day synodic cycle.
7. Planetary orbital order and giant-planet perturbing bodies as listed in this document.
8. Treat exact Milankovitch cycles, lunar tidal heating and geological-time climate forcing as open until spin-axis and tidal integrations are reconciled.

This is sufficient for first-pass geology, interior modelling, tectonic framework and broad seasonal context. The geology project should not silently use the old 0.88-mass / 376,706-km Moon configuration.

---

**End of active working dynamical architecture.**  
**Continuity status:** Canon names preserved; technical positions assigned as working baseline; full numerical certification remains explicitly open.


---

# TECHNICAL ADDENDUM — STAR SPIN, DWARF-PLANET PHASES AND MOON ROTATION

## A. SUN-1268 rotation

- Sidereal equatorial rotation: approximately 25.4 standard Earth days (solar-analogue value).
- Differential rotation: equatorial regions rotate faster than high latitudes; the Sun does not have one rigid-body rotation period.
- Spin-axis inclination relative to the planetary reference/ecliptic plane: approximately 7.25° as a solar-analogue starting value.
- Planetary orbital direction remains prograde. Stellar spin is a separate angular-momentum vector.

These are solar-analogue working values, not a dedicated stellar-rotation evolution calculation.

## B. Dwarf-planet osculating phase seeds

The following phase choices make the orbital layout reproducible at the existing reference epoch. Angles use the same ecliptic reference convention as the planetary orbital-element register.

| Dwarf planet | a (AU) | e | i | Ω | ω | M₀ | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| YAMA-6821 | 39.40 | 0.250 | 17° | 100° | 113° | 84.667° | Chosen to place the nominal Pluto-like 3:2 critical angle near 180° at the epoch |
| RAHU-3553 | 47.78 | 0.080 | 8° | 210° | 70° | 225° | Near 2:1 period commensurability with VARUN; resonance not assumed |
| KETU-4958 | 65.00 | 0.180 | 22° | 245° | 45° | 130° | Detached/scattered outer orbit |

For YAMA, the candidate resonant angle is φ = 3λ_YAMA − 2λ_VARUN − ϖ_YAMA, with λ=M+Ω+ω and ϖ=Ω+ω. At the reference epoch these selected phases give approximately 180°. This is a deliberately chosen initial resonant phase, **not proof of libration or long-term resonance protection**. Because YAMA's perihelion is inside VARUN's aphelion range, a stable Pluto-like orbit depends on resonance protection; this is a priority validation target.

RAHU's orbit is non-crossing in a simple radial sense relative to VARUN's nominal circular distance, but its near-2:1 period ratio is only a candidate. KETU's perihelion is outside RAHU's nominal aphelion, reducing direct radial overlap in the initial design.

## C. Satellite rotation

- CHANDRA-2357 is synchronous: its sidereal spin period equals its sidereal orbital period to first order.
- Regular close-in major moons are assigned synchronous rotation as the default physical expectation, subject to each moon's tidal history.
- Distant irregular captured satellites are not automatically synchronous; their rotation states remain unspecified and may be rapid, slow or tumbling.
- The moon-orbit catalogue provides orbital periods, not a claim that every moon has a known rotation period.

## D. Interpretation of the 106-moon orbital catalogue

The companion CSV assigns a, e, i and reproducible angular phase seeds to each named moon. These are initial orbital elements, not a finished integration. Individual moon masses, diameters, densities, parent-planet J₂ values and spin-pole orientations must be assigned before the full satellite systems can be integrated together.

The outermost BRIHASPATI retrograde moon has a=24.6 million km and e=0.27, giving an apocentre of approximately 31.24 million km (about 0.59 of BRIHASPATI's approximate Hill radius). This is a deliberately wide retrograde candidate and requires explicit long-term stability testing; do not call it validated from the Hill-radius screen alone.


## 13. SATELLITE ORBIT CATALOGUE REFINEMENT — 11 DECEMBER 2026

A validation pass found that the first draft's BRIHASPATI inner regular moon group overlapped the four principal moons in radial distance. The moon CSV and Section 6 table have therefore been refined additively: the four principal moons remain at 0.42, 0.67, 1.07 and 1.88 million km; the 11 inner regular moons are now at 2.4–4.4 million km; the 15 middle irregular prograde moons at 6.0–11.6 million km; the 20 outer irregular prograde moons at 12.5–18.2 million km; and the 25 distant irregular retrograde moons at 19.0–24.6 million km with low eccentricities (0.002–0.006). Their Kepler periods have been recalculated using the active BRIHASPATI mass. This removes the obvious radial overlap in the earlier draft but does not prove mutual stability; the full 75-moon N-body test remains open.


## 14. Reference-plane and phase conventions

The planet orbital elements in Section 3 use the Earth-2319 reference ecliptic plane. All eight planets orbit SUN-1268 prograde. Their ascending node, argument of periapsis and mean anomaly are measured in that common inertial reference frame at Year 1 Day 1.

Moon orbital inclinations in the companion CSV are measured relative to the stated parent reference plane:
- CHANDRA-2357: Earth-2319 heliocentric reference plane (existing candidate Ω=30°, ω=60°, M₀=276.2994°).
- Regular moons of MANGAL, BRIHASPATI, SHANI, ARUN and VARUN: parent equatorial plane.
- Irregular moons: parent equatorial plane, with inclination above 90° indicating retrograde motion.
- KALA-6822: YAMA-6821 equatorial plane; YAMA's spin pole remains an open physical input.

The CSV's Ω, ω and M₀ columns are deterministic phase seeds in each row's stated reference plane. To create full inertial Cartesian initial states, rotate each parent-equatorial moon orbit by the parent's spin-pole orientation into the common heliocentric frame. The moon catalogue is not itself a complete Cartesian state-vector file until parent pole orientations, body radii and masses are supplied.

**CHANDRA period correction:** its two-body sidereal period must include the satellite mass in the planet–moon gravitational parameter. With Mmoon/Mearth-2319 = 0.0123, a=336,425 km, and Mearth-2319=0.64 Earth masses, the corrected period is approximately 27.92447 standard days. The CSV now records this value. The 33-local-day synodic target is 30.25 standard days and is not the sidereal orbital period.

## 15. Recurring visitors — orbital interpretation refinement

The recurrence periods are retained as canon observational/appearance intervals. The semimajor axes derived by treating each recurrence as a Keplerian orbital period are only first-pass interpretations.

- DHUNI'S TARA can use a Halley-type, high-eccentricity orbit with perihelion near 0.8 AU; its exact inclination, node and phase remain open.
- PANGA can use a high-eccentricity orbit with perihelion near 1 AU and a debris stream intersecting Earth's orbital path. Earth does not automatically capture its particles; close encounters and stream dynamics must be modelled.
- DAMAK is described as one large body from the outer VARUN region. To avoid an unnecessarily planet-crossing orbit for a large body, adopt a first-pass perihelion near 33 AU with a≈41.15 AU (e≈0.198), placing it in the trans-Neptunian region rather than sending it through the inner planetary system. Its 263–265-year observed recurrence is a canon visibility/return interval; its precise orbit and phase still require confirmation.
- MHRA's 6–7-year recurrence can be a short-period, high-eccentricity asteroid-belt-derived visitor with close planetary perturbations. Its recurrence should not be treated as an immutable Keplerian period after repeated encounters.

The recurrence periods and names are canon; the derived orbital elements are working trajectories and may be refined to fit the story and dynamics without renaming the objects.

## 16. Stellar and planetary spin conventions

SUN-1268 uses a solar-analogue spin: approximately 25.4-day equatorial sidereal rotation, differential rotation by latitude, and a spin pole inclined approximately 7.25° to the planetary reference plane. This is a working solar-twin assumption.

Planet orbital revolution and axial rotation are separate. All eight planets revolve prograde around SUN-1268. SHUKRA's axial rotation is retrograde. ARUN's 97.77° obliquity places its spin axis beyond 90° and gives it a retrograde spin convention; its regular moons can still orbit prograde relative to ARUN's equator. Do not confuse parent-equatorial satellite inclination with inclination to the heliocentric ecliptic.


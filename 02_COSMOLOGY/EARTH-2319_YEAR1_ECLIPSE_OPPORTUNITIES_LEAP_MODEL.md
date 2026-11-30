# EARTH-2319 — YEAR 1 ECLIPSE OPPORTUNITIES (LEAP-MODEL UPDATE)

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS NUMERICAL GEOMETRY — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Model:** 100-year Newtonian point-mass integration; star + eight planets + Moon  
**Purpose:** Identify Year 1 new/full Moon events that fall close enough to the lunar orbital plane's node line for a solar or lunar eclipse to be geometrically possible.

---

## 1. METHOD AND LIMITATIONS

For each new-Moon and full-Moon phase event in the first model year:
- Calculate geocentric ecliptic longitude and latitude of the Moon.
- Calculate Earth-2319–Moon distance.
- Estimate the relevant shadow / apparent-disk angular threshold from the adopted radii and distances.
- Flag an event as a candidate only when the Moon's absolute ecliptic latitude is within that approximate threshold.

Adopted approximate radii:
- Earth-2319 radius: 5,989 km.
- Moon radius: 1,737 km.
- Central star radius: 695,700 km.

Approximate geometric thresholds:
- Solar partial-eclipse opportunity: about 1.37°–1.56° in lunar ecliptic latitude over the sampled lunar distances.
- Lunar penumbral-eclipse opportunity: about 1.36°–1.58°.
- Lunar umbral-eclipse opportunity: about 0.84°–1.03°.

These thresholds are screening estimates. They are not contact calculations. A full eclipse prediction must calculate the three-dimensional shadow cones, apparent angular radii, geocentric and topocentric parallax, local visibility, terrain/horizon and event contacts.

---

## 2. YEAR 1 SOLAR-ECLIPSE CANDIDATES

| New-Moon event | Approx. civil time | Moon ecliptic latitude | Earth–Moon distance | Screening result |
|---|---|---:|---:|---|
| Epoch new Moon | Y1-D001 00:00 | 0.000° | 375,566 km | Strong alignment; solar eclipse geometrically possible |
| New Moon 7 | Y1-D197 13:44 | −0.393° | 352,868 km | Strong alignment; solar eclipse geometrically possible |
| New Moon 12 | Y1-D363 10:56 | −1.086° | 401,377 km | Near outer partial-eclipse threshold; marginal candidate |

Other Year 1 new-Moon events fall too far from the ecliptic plane for an eclipse under the screening thresholds.

The event at the reference epoch is close to central alignment in the simplified geometry. Whether the visible event is annular, total, partial or not visible from a given location depends on the exact apparent sizes, shadow geometry and topocentric location. No type is assigned here.

The third candidate lies close to the outer threshold and may fail a more exact apparent-contact calculation. It is deliberately marked marginal.

---

## 3. YEAR 1 LUNAR-ECLIPSE CANDIDATES

| Full-Moon event | Approx. civil time | Moon ecliptic latitude | Earth–Moon distance | Screening result |
|---|---|---:|---:|---|
| Full Moon 1 | Y1-D016 08:09 | −1.243° | 370,869 km | Penumbral eclipse geometrically possible; umbral eclipse not indicated |
| Full Moon 6 | Y1-D181 21:43 | −0.862° | 393,019 km | Near umbral threshold; grazing umbral candidate |
| Full Moon 12 | Y1-D379 15:54 | −0.258° | 342,396 km | Strong umbral and penumbral alignment candidate |

The second candidate is close to the estimated umbral threshold and must be treated as uncertain until a full shadow-cone calculation is performed.

---

## 4. ECLIPSE-SEASON RECURRENCE

The 100-year model gives:
- Mean nodal regression rate: approximately −20.0760° per Earth-standard year.
- Nodal regression period: approximately 17.9319 Earth-standard years.
- Mean apparent solar-longitude cycle: approximately 363.221996 Earth-standard days.
- Derived eclipse year: approximately 344.1372 Earth-standard days.
- Approximate separation between eclipse-season centres: 172.0686 Earth-standard days, or 187.711 local-day units.

An eclipse season is an interval when the Sun is sufficiently close to a lunar node for eclipses to be possible at new or full Moon. The Moon still has to reach the correct phase during that window.

The first-year candidate count is not a permanent yearly pattern. It depends on the reference epoch and the phase of the nodal cycle.

---

## 5. RELATION TO THE SPECIAL 28TH EVENT

The first-year model produces several eclipse opportunities, so an ordinary eclipse by itself is not sufficiently rare to serve as a unique trigger for the special 28th occurrence.

Possible future trigger combinations to test:
- A particular type of eclipse plus a specified lunar distance.
- An eclipse near a solstice or equinox.
- An eclipse coinciding with a defined planetary configuration.
- A repeated sequence involving both lunar nodes and a particular planetary aspect.

No trigger is selected. No rarity claim is made until recurrence is measured over a much longer integration and the creator approves the intended cultural significance.

---

## 6. NEXT REQUIRED WORK

1. Calculate exact solar and lunar shadow cones using the revised lunar orbit.
2. Calculate eclipse contact times and durations.
3. Calculate central paths, local visibility and magnitude by latitude/longitude.
4. Repeat across the common-year and leap-year date mappings.
5. Extend eclipse recurrence analysis over at least 1,000 years after the orbital model includes oblateness and tides.
6. Test rare combinations for the special 28th occurrence only after the physical recurrence is known.

---

**End of report.**


## 7. J₂-MODEL CROSS-CHECK

The first-year candidate screen was repeated using the 100-year J₂ integration with the retuned Moon (approximately 376,706.18 km). The same candidate pattern remains:

### Solar candidates in the J₂ run
- Y1-D001 00:00 — near-central alignment.
- Y1-D197 13:44 — strong alignment.
- Y1-D363 10:55 — marginal partial-eclipse candidate.

### Lunar candidates in the J₂ run
- Y1-D016 08:09 — penumbral candidate only.
- Y1-D181 21:42 — grazing umbral candidate.
- Y1-D379 15:54 — umbral candidate.

The candidate dates and approximate geometry are very close to the point-mass baseline. Exact contacts, magnitude and local visibility still require full shadow-cone and topocentric calculations. Tidal dissipation is not included in the J₂ run.

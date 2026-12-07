# EARTH-2319 — COSMOS DECISION & PROVENANCE LEDGER

**Created:** 2026-12-07  
**Purpose:** Preserve the history, reasoning, calculations, creator decisions and superseded results for the Earth-2319 cosmos. This ledger is append-only in intent: new findings add entries; older material is not silently erased.

## Creator's Law and preservation rule

1. The creator's established decisions remain authoritative unless the creator explicitly changes them.
2. Assistant-generated technical changes may correct calculations, code or documentation, but must not silently convert proposals into canon.
3. Superseded calculations remain in the archive with their original context. Mark them **superseded**, **historical**, or **invalid for active Model B** rather than deleting them.
4. Every substantive correction should state: what changed, why, affected files/results, commit reference and what must be rerun.
5. Never claim a simulation, validation, file generation or repository update unless the corresponding output/tool result exists.
6. Keep physics-established facts, calculated consequences, design proposals and creator-approved canon visibly distinct.

## Preserved creator direction

- Earth-2319 cosmos is a scientifically reasoned mirror of our Solar System, with controlled differences.
- Use established physics and the real Solar System as the reference architecture; do not invent arbitrary physical laws.
- Model B is the active working model.
- SUN-1268 is the central star.
- Earth-2319 diameter/radius scale is 80% of Earth; selected mass is 64% Earth mass to preserve approximately Earth-like surface gravity.
- Earth-2319 has a 22-hour mean solar day and a 396-local-day common calendar year under development.
- Planet names, moon names, Nakshatra names and galaxy proper name are deferred until the cosmos reference is ready.
- The creator prefers a coherent, defensible first version over endless perfection.
- Naming readiness is a milestone decision; unresolved high-precision work may be recorded as bounded future refinements, but core contradictions must be resolved first.

## Correction and provenance entries

### 2026-12-07 — Earth–Moon barycentric initial state

**Finding:** The numerical ephemeris generator previously placed the Moon at the parent planet's position plus the relative satellite vector without splitting the parent and Moon around their pair barycentre.

**Correction:** The generator now places the planet and Moon on opposite sides of the pair barycentre using their mass fractions, for both position and velocity, then recentres the complete system.

**Source commit:** `0c745b218bd0659d2a850715b5ded51936697088`

**Audit document:** `EARTH-2319_EARTH_MOON_BARYCENTRE_AUDIT.md`

**Impact:** Any ephemeris, eclipse or lunar integration generated from the prior initial-state implementation is historical/pre-correction and must not be silently treated as current. Regeneration and acceptance checks remain outstanding.

### 2026-12-07 — Daily ephemeris acceptance definition

**Finding:** The proposed 398-record output spans integer local days 0–396 plus a fractional endpoint at 396.24630654545456 local days. That endpoint is the isolated two-body orbital-period reference, not a measured interacting-system equinox.

**Action:** Added a test protocol defining row/column counts, finite coordinate checks, sector indexing, reproducibility metadata and the distinction between geometric geocentric positions and apparent/topocentric positions.

**Document:** `EARTH-2319_DAILY_EPHEMERIS_ACCEPTANCE_TEST.md`

**Status:** Specification only until the corrected script is run and its CSV and validation record are committed.

### 2026-12-07 — Calendar terminology

**Finding:** A sidereal orbital period and tropical/seasonal year are different quantities. A fixed inertial ecliptic plane without a moving equinox/spin-axis model cannot establish a fully physical tropical year.

**Action:** Continue to call 396.24630654545456 local days the isolated two-body reference period. Do not promote it to the definitive tropical year. The 63 intercalary days per 256 years remains a provisional arithmetic rule.

### 2026-12-07 — Year 1 eclipse screen

**Existing report:** `EARTH-2319_YEAR_1_ECLIPSE_GEOMETRY_SCREEN.md`

**Reported result:** Two partial solar-eclipse candidates and no lunar eclipse in the stated Year 1 geometric screen.

**Status after barycentre correction:** Historical/pre-correction until rerun from the corrected generator. Do not erase the earlier result; retain it as a comparison record.

## Active reference hierarchy

When values conflict, use this order:
1. Explicit creator-approved decisions in project records.
2. Latest active Model B input manifest and corrected source code, after review.
3. Latest audited calculation reports with reproducible methods and outputs.
4. Master blueprint as a readable summary, updated to match validated sources.
5. Older reports and historical tables, retained for provenance but not used as current values where superseded.

If two active authoritative records disagree, flag the conflict and resolve it; do not choose silently.

## Current execution queue

1. Run corrected numerical ephemeris generator and archive the actual CSV.
2. Verify Earth–Moon pair barycentre and total system barycentre at epoch.
3. Validate all 398 output records and record software versions, solver evaluations and output hash.
4. Rerun Year 1 syzygy/eclipses from the corrected state.
5. Reconcile calendar only after a well-defined solar-longitude/equinox model and convergence test are available.
6. Update master blueprint and completion audit from actual results.
7. Issue a naming-readiness decision with any remaining bounded refinements listed.

## Change log convention

Append future entries under this heading using:
- Date
- Finding/decision
- Evidence and calculation method
- Files affected
- Commit
- Status (active / proposal / canon / superseded / historical)
- Follow-up required

**Preservation promise:** Historical work remains part of the project's record. Corrections improve the active model; they do not erase the path that led us there.


### 2026-12-07 — Corrected ten-body Year 1 integration screen

**Finding:** The corrected Earth–Moon barycentric initial-state construction was independently reproduced and integrated with the eight planets, star and Moon using DOP853.

**Results:** 398 requested states returned successfully; 299,528 solver evaluations; maximum sampled relative energy deviation approximately 1.15e-14; maximum relative angular-momentum vector deviation approximately 4.45e-15. The fixed-reference-plane next solar-longitude crossing was estimated at 396.24784136 local days, about 121.56 seconds later than the isolated two-body endpoint.

**Limitations:** This is a fixed-inertial-plane geometric cycle, not a fully physical tropical year. Half-step convergence did not complete. The full CSV artifact has not yet been committed, and corrected eclipse events have not yet been recalculated.

**Report:** `EARTH-2319_CORRECTED_MODEL_B_YEAR_1_INTEGRATION_SCREEN.md`

**Commit:** `84028ad47d9575373ca48b28556f3a8e93515211`

**Status:** Corrected one-year integration screen completed; daily artifact, convergence, eclipse rerun and calendar closure remain open.

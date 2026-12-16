# Protocol: St John's swimming lagoon — spring ebb timing test

Tests U1 (window shifts later on springs) and U2/U3. Pre-registered; do not change the
interpretation after the trip. Do not recalibrate rules from a single session.

**When:** spring-like day (daily range ≥ 2.5 m) with daytime high water so that HW+1 to HW+4 h
fits the ferry schedule. Find days: `python src/trip_plan.py --outlook 30 --regime Spring-like`.

**Constants (keep identical across sessions):** same lagoon spot, Gardenia bread, same float rig
and leader, same chum rate. Stay out of the western reef (Sisters' Islands Marine Park).

**Coverage:** be fishing by **HW+1 h**, continue to **HW+4 h** (≥ 3 h effort). Arriving earlier is a
bonus — log it — but never leave before HW+4 h unless unsafe.

| Period | Objective |
|---|---|
| HW+1 to +2 h | Presence before the suggested window |
| HW+2 to +3 h | Rising availability or feeding? |
| HW+3 to +3.5 h | Within suggested window |
| HW+3.5 to +4 h | Does activity persist or decline? |

**Every 30 min** (row in `data/observations.csv`): adult DSM, juvenile mullet, milkfish, halfbeak
(0–3), chum response (0–3), bites, hookups, landed, wind, drift, notes. Print the schedule with
predicted levels: `python src/trip_plan.py <date> --protocol 0 4.5`.

**Outcomes:** see "Pre-registered interpretation" in `knowledge/hypotheses.md`.
Blank sessions are valid, valuable results — log them fully.

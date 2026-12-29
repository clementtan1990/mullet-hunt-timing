# Hypothesis & evidence register

Living register. The guide agent updates this after every analysed field session or
historical-data change. Evidence tiers (never blur them):

- **Established** — directly shown by the curated observations (existence claims, not optima).
- **Preliminary** — consistent pattern in a small or biased sample (catch-only, no effort data).
- **Untested** — plausible mechanism; no direct test yet.
- **Weakened / Rejected** — prospective evidence ran against it (record which sessions).

Each entry: ID · statement · tier · evidence for · evidence against · next test.

## Established
| ID | Statement | Evidence | Notes |
|---|---|---|---|
| E1 | DSM can be caught on both spring-like and neap-like days offshore | 2021 M subset: 6 catches at 1.4–1.9 m range, 9 at 2.6–3.1 m | Existence only; no preference implied |
| E2 | A 3 m high tide is not necessary offshore | Same subset (several days with daily high ≤ 2.7 m) | |
| E3 | NSRCC's ~3 m minimum workable level does not generalise to sheltered offshore lagoons | E2 + NSRCC field experience (C) | Site constraint, not species constraint |
| E4 | Availability, feeding willingness, bait acceptance and landing are separate success components | NSRCC observations: large DSM eat free bread but nibble hooked bread; break-offs on rocks | Log each component separately in field notes |

## Preliminary
| ID | Statement | For | Against / caveats | Next test |
|---|---|---|---|---|
| P1 | Moving water beats peak high water for DSM | 2 supplied-tide catches on ebb (Hantu 29 Aug 2021 HW+~70 min; 31 Oct 2024 mid-ebb); NSRCC bites HW+1–2 h; calculated tides for all 30 offshore DSM (21 sessions): ~60% session-weighted on a falling tide, early ebb the largest stage (~40%) | Catch-only: no effort data, daylight/ferry hours bias when anglers fish; Tanjong Pagar proxy, not on-site levels | St John's spring & neap protocols; compare against a 'fishable hours' baseline |
| P2 | Early-to-mid ebb is a promising window | As P1 | As P1 | As P1 |
| P3 | Tidal stage is more informative than spring/neap class | Catches in both regimes (E1) | Untested formally; needs intraday matching of all catches | Historical enrichment (backlog T1) |

## Untested
| ID | Statement | Discriminating observation |
|---|---|---|
| U1 | **Window shifts later after HW as daily range increases** (core question; encoded in `data/model_rules.json`) | Spring session: DSM first seen / first bites only after HW+2 h, while neap session shows activity from ~HW+0.5 h |
| U2 | Spring high water disperses fish across alternative feeding grounds | Low adult DSM counts near HW on spring days, rising as water falls |
| U3 | Receding water concentrates fish in accessible feeding margins | Counts in the lagoon rise during ebb |
| U4 | Neap tides allow earlier and longer productive windows | Neap session activity starts nearer HW and lasts longer |
| U5 | Hantu and eastern Southern Islands share tidal preferences (pooling valid) | Similar HW-relative catch/obs distributions once n allows |
| U6 | Moderate current beats slack or strong current | Needs real tidal-stream data (MPA Tide Tables / Digital Tidal Atlas); m/h water-level change is NOT current |
| U7 | Halfbeak activity is a proxy for general fish availability at a site | Co-occurrence of halfbeak level with DSM presence across sessions |
| U8 | Habitat: sheltered water + sandy margin + adjacent deep holding water + tidal exchange predicts DSM grounds | Scouting new sites against this checklist (see grounds.md) |

### Pre-registered interpretation for the St John's spring test (do not change after the trip)
- DSM appear only after HW+2 h → supports U1/U3 (delayed spring window).
- DSM present throughout but feed only later → supports feeding-activation rather than availability.
- DSM feed before HW+2 h → rules start too late on springs.
- DSM absent throughout HW+1 to +4 h → weakens U1 for this site (also note halfbeaks, conditions).
One session is an anecdote; require ≥ 2–3 consistent sessions per regime before recalibrating.

## Weakened / Rejected
_None yet._

## Prospective / field evidence so far
| Session | Regime | Coverage vs window | Result | Bearing |
|---|---|---|---|---|
| C-2026-10-13-StJohns | Spring-like (2.6 m, calculated tides), HW 12:18 | Fished ~10:00–12:30 = HW−2.3 to HW+0.2 h; window 13:55–15:45 → **window not fished** | Blank, no DSM seen | Consistent with U1 but **not a test of it** |
| C-2026-12-10-StJohns | Spring-like (2.5 m, borderline), HW 11:15 | Fished ~10:00–12:30 = HW−1.25 to HW+1.25 h; window 12:40–14:45 → **window not fished** | Blank, no DSM, hardly any halfbeaks | Consistent with U1 but **not a test of it**; low halfbeaks hints at low general availability (U7) |
| O1/O2-2026-12-23-Changi (other anglers) | Spring-like (2.8 m), HW 09:35 (unconfirmed reference location; Changi times may differ) | Effort not reported. Window 11:20–13:05 | O1: 2 DSM, 09:13 (HW−0.4 h, late flood) and 11:42 (HW+2.1 h, early ebb, **inside the window**). O2: about 5–6 DSM on both tides, untimed | Supports E1 (both tides). One timed fish inside the spring window fits U1 but can't separate it from 'fish all day': no effort or untimed spread. Mainland site, so not pooled with offshore |

## Change log
- 2026-12-29 — Changi 23 Dec 2026 (other anglers O1/O2) added as evidence at C's direction; replaces the earlier anecdote entry. Supports E1; no tier changes.
- 2026-12-16 — P1 evidence updated with calculated-tide matches for all 30 offshore DSM (build output). Tier stays Preliminary.
- 2026-12-16 — 13 Oct blank given tide context (calculated tides). Both St John's blanks fished only around/before spring HW; neither covered the provisional window. No tier changes.
- 2026-12-16 — Logged two St John's blanks (13 Oct, 10 Dec 2026). No tier changes.
- 2026-12-16 — Register created from ChatGPT handoff (sections 6–9). No recalibration made.

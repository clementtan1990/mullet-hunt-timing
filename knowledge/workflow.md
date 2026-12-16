# How the agents work together: the refinement loop

Goal: turn C's trips into steadily better decisions (which day, what time, where, how to present
the bait) for DSM and then milkfish. Every trip, including blanks, is one turn of this loop.

```
        ┌───────────────── 1. PLAN ─────────────────┐
        │ Guide: /plan-trip → day, site, arrive-by, │
        │ fish-until, what to record, pre-registered│
        │ outcomes (hypotheses.md)                  │
        └───────────────────┬───────────────────────┘
                            ▼
                  2. FISH (C, on site)
        30-min checks: adult DSM, juveniles, milkfish,
        halfbeak, chum response, bites, hookups, landed
                            ▼
        ┌──────────────── 3. LOG ───────────────────┐
        │ Guide (standing instruction): C tells it   │
        │ in plain words → sessions/observations/    │
        │ catches CSVs + field note, tide context,   │
        │ asks for gaps, commits & pushes            │
        └───────────────────┬───────────────────────┘
                            ▼
        ┌─────────────── 4. ANALYSE ─────────────────┐
        │ Guide: /analyse-trips → compare with the   │
        │ pre-registered outcomes; update evidence   │
        │ tiers (C agrees before a tier changes)     │
        └───────────────────┬───────────────────────┘
                            ▼
        ┌──────────── 5. RECALIBRATE (rare) ─────────┐
        │ Only after ≥2–3 consistent sessions per    │
        │ regime: propose model_rules.json change →  │
        │ C approves → decision_log → dashboard PR   │
        └───────────────────┬───────────────────────┘
                            └──────► back to 1

  Support, called by the guide when needed:
  • tide-data-engineer: tide tables, historical enrichment, engine checks, build fixes
  • field-researcher: literature, regulations, currents, reclamation, new-ground leads
  • GitHub Actions (no agent): daily tide refresh + dashboard rebuild
```

## Who does what
| Role | Owns | Never does |
|---|---|---|
| **C** | Fishing, observations, curation of `catches.csv`, approval of tier changes, rule changes and releases | — |
| **DSM Guide** (main agent) | Plans, logging, analysis, hypothesis register, recommendations, dashboard development, delegation | Recalibrate without evidence and C's OK; guess missing data |
| **tide-data-engineer** | Tide data quality and coverage | Fishing conclusions; rule or hypothesis edits |
| **field-researcher** | Sourced external knowledge in `knowledge/` | Hypothesis or rule edits; promote illegal spots |
| **GitHub Actions** | Daily tide refresh, build, deploy | Anything needing judgement |

## Skill progression (what "master mullet hunter" means here)
Each stage needs evidence from the one before; the guide tracks progress in `hypotheses.md`/`backlog.md`.
1. **Timing**: is the spring window later than the neap window? (St John's spring + neap protocols)
2. **Availability vs feeding**: when fish are present but not eating, what switches them on?
   (separate presence, chum response, bites, hookups in the 30-min logs)
3. **Presentation**: converting nibbles into hookups (bread form, float, leader, hook, drift
   control, wind) by changing one variable at a time across comparable sessions.
4. **Landing**: interception over sand, e.g. the NSRCC breakwater-to-beach strategy; record losses.
5. **Grounds**: transferable habitat model (U8); scouting new sheltered sandy pockets before
   reclamation closes current ones.
6. **Milkfish**: apply the same loop once DSM timing and presentation are reliable.

## Cadence
- **Before each trip**: plan (5 min).
- **Same day**: log by message (voice-note style is fine).
- **Every 2–3 trips**: analyse; check what the next trip should test.
- **When a stage's question is answered**: recalibrate or move to the next stage; release decision is C's.

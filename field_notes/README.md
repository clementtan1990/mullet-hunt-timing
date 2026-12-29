# Field notes

Every fishing or scouting session is logged, **including blanks**. Three layers:

1. **Structured session row** → `data/sessions.csv` (one row per angler per site visit).
2. **Interval observations** → `data/observations.csv` (about every 30 min).
3. **Narrative note** → `field_notes/YYYY-MM-DD-<site>.md` from `TEMPLATE.md` (behaviour,
   presentation, anything that does not fit a column).

Landed fish also go in `data/catches.csv` with the **same `session_id`**.

The easiest way: tell the guide agent what happened in plain words (voice-note transcript,
WhatsApp-style dump, photos' times). It will fill all three layers and ask only for what is missing.
Then run `python src/field_analysis.py`.

> This repository is public. Field notes are visible to anyone. Keep exact access routes and
> anything about other people out of the notes, or move notes to a private location.

## Reports from other anglers
Real catches reported to C by other anglers count as evidence (C, 2026-12-29). Log them like C/M
trips with an angler code `O1`, `O2`, … (assigned in order of first report; C keeps the
code-to-person key privately, never in the repo). Timed catches go in `catches.csv`; untimed or
approximate counts go in the session row's notes and the field note. Unreported fields stay blank,
which means unknown, not zero. No names or exact coordinates.

## session_id
`<angler>-<YYYY-MM-DD>-<site>`, e.g. `C-2026-12-25-StJohns`. Second visit same day: add `-2`.

## sessions.csv columns
| column | meaning |
|---|---|
| session_id, date, angler (C, M, O1, O2, …), location | location spelled as in catches.csv (e.g. `St Johns`, `Kusu South`, `NSRCC`) |
| start_sgt, end_sgt | HH:MM actually fishing (effort). Ferry/travel time excluded |
| rods | rods actually fishing (effort multiplier) |
| target | DSM / Milkfish / Both / Scout |
| bait, rig, chum | e.g. `Gardenia`, `float 2g, 0.8 fluoro leader, #8 hook`, `yes`/`no`/amount |
| spot_detail | coarse spot (e.g. `lagoon NE corner`) |
| wind, sea_state | e.g. `NE 10-15 km/h onshore`, `calm` / `chop` / `swell` |
| adult_dsm_seen, milkfish_seen | yes / no |
| halfbeak_level | 0 none · 1 few · 2 many · 3 nuisance |
| bites, hookups, landed_dsm, landed_milkfish, lost_fish | counts for the session |
| protocol | e.g. `spring-ebb`, `neap`, `scout`, blank if casual |
| notes | short; long text goes in the narrative note |

## observations.csv columns (each ~30 min)
| column | meaning |
|---|---|
| session_id, time_sgt | HH:MM |
| adult_dsm | approx. number seen (0 if none) |
| juvenile_mullet, milkfish | approx. number seen |
| halfbeak | 0–3 as above |
| chum_response | 0 none · 1 slight · 2 moderate · 3 strong (any fish rising to free bread) |
| bites, hookups, landed | counts in this interval |
| wind, drift | e.g. `NE 2`, `float drifting ashore` |
| notes | behaviour: inspecting/nibbling, feeding on free bread only, etc. |

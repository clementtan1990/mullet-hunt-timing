# Backlog & next trips

## Next trips
**Paused by C on 2026-12-17: don't plan or propose trips until C says otherwise.** (generated with `python src/trip_plan.py --outlook 18` on 2026-12-16)
Source: MSS published tides (reference location unconfirmed). Predictions end 30 Dec 2026.
- **Spring test candidates (St John's, protocol `field_notes/protocols/st-johns-spring-ebb.md`)**:
  24–27 Dec 2026, range 3.1–3.2 m, HW 10:24 / 11:13 / 12:01 / 12:52 → cover HW+1 to HW+4
  (e.g. 25 Dec: 12:13–15:13). Boats run hourly, so plan to stay to HW+4 h.
- **Neap comparison candidates**: 19 Dec (range 1.4 m, HW 06:24, window 07:00–09:50) and
  20 Dec (1.7 m, HW 07:15, window 07:50–10:45). Early ferry needed for St John's; NSRCC
  unworkable below ~3 m so a neap NSRCC session is not informative for the timing question.

## Data tasks
- [ ] T1 Historical tide enrichment: all 30 offshore DSM now have calculated-tide matches in the build.
      Remaining: cross-check against published tables (RSYC 2023, Raffles 2022, RSYC West Coast 2025
      PDFs) and decide on mainland catches (needs a validated eastern station). Never mix stations.
      → good job for the `tide-data-engineer` subagent.
- [ ] R0 Build a 'fishable hours' baseline (daylight × ferry hours × tide stage) to compare the
      catch-time stage distribution against, so the falling-tide share is not just when people fish.
- [ ] T2 Re-verify the 2021 daily ranges in `data/daily_ranges.csv` against original sources.
- [ ] T3 Re-validate C's 2025 tide estimates (previously Tanjong Changi reference).
- [x] T4 C's two blank St John's sessions logged (13 Oct 2026, 10 Dec 2026).
- [x] T4b Times for both blanks ~10:00–12:30; 13 Oct year 2026 confirmed. (Rods not recorded; assumed 1 in rod-hours.)
- [x] T4c 13 Oct blank now has tide context from calculated tides (published Oct 2026 table still
      not cached; optional cross-check).
- [ ] T5 Confirm MSS station identity and vertical datum; check redistribution terms.
- [x] T6 Actions build produces calculated tides (9,441 high/lows to Jan 2028); pilot check passes
      (2021 holdout: 4.8 min / 0.11 m; Dec 2026: 10 min / 0.05 m mean vs published).
- [x] T7 Coverage beyond the current month comes from calculated tides; local tools and offline
      builds now use them too (pip install -r requirements.txt). Published table remains first choice.
- [ ] T8 Test live photo ingestion with OPENAI_API_KEY.
- [ ] T10 Changi 23 Dec 2026 (O1/O2): if possible, get fishing start/end and rods (effort), bait/rig,
      wind, and O2's catch times and exact count. Times would let O2's fish enter catches.csv.
- [ ] T9 Decide on privacy: public repo exposes per-catch times/locations.

## Research tasks
- [ ] R1 After ≥ 2 spring + 2 neap sessions: compare HW-relative presence/bite curves (U1).
- [ ] R2 Obtain MPA tidal-stream data for a station near St John's for U6.
- [ ] R3 Milkfish behaviour literature.
- [ ] R4 Scout new sheltered sandy pockets (Changi, Southern Islands) with the habitat checklist.
      Lead: Changi east-coast boardwalk by a canal mouth (O1/O2 catches 23 Dec 2026).

## Dashboard tasks
- [ ] D1 Research tab: show prospective-session evidence (aggregates only) once data exists.
- [ ] D2 Keep public version V0.1 until C decides on a release.

# Backlog & next trips

## Next trips (generated with `python src/trip_plan.py --outlook 18` on 2026-12-16)
Source: MSS published tides (reference location unconfirmed). Predictions end 30 Dec 2026.
- **Spring test candidates (St John's, protocol `field_notes/protocols/st-johns-spring-ebb.md`)**:
  24–27 Dec 2026, range 3.1–3.2 m, HW 10:24 / 11:13 / 12:01 / 12:52 → cover HW+1 to HW+4
  (e.g. 25 Dec: 12:13–15:13). Check ferry return times before choosing.
- **Neap comparison candidates**: 19 Dec (range 1.4 m, HW 06:24, window 07:00–09:50) and
  20 Dec (1.7 m, HW 07:15, window 07:50–10:45). Early ferry needed for St John's; NSRCC
  unworkable below ~3 m so a neap NSRCC session is not informative for the timing question.

## Data tasks
- [ ] T1 Historical tide enrichment for all 36 catches (intraday height/stage), using one station
      and datum; process RSYC 2023, Raffles 2022, RSYC West Coast 2025 PDFs. Never mix stations.
- [ ] T2 Re-verify the 2021 daily ranges in `data/daily_ranges.csv` against original sources.
- [ ] T3 Re-validate C's 2025 tide estimates (previously Tanjong Changi reference).
- [x] T4 C's two blank St John's sessions logged (13 Oct 2026, 10 Dec 2026).
- [x] T4b Times for both blanks ~10:00–12:30; 13 Oct year 2026 confirmed. (Rods not recorded; assumed 1 in rod-hours.)
- [ ] T4c Obtain published tide predictions for October 2026 (only Dec 2026 is cached) so
      the 13 Oct blank gets tide context — same source/station as the forecast cache.
- [ ] T5 Confirm MSS station identity and vertical datum; check redistribution terms.
- [ ] T6 Check whether the Actions build produces harmonic extrema (pyTMD) and validation numbers.
- [ ] T7 Extend tide coverage beyond the current month (official fetch only gets the live month).
- [ ] T8 Test live photo ingestion with OPENAI_API_KEY.
- [ ] T9 Decide on privacy: public repo exposes per-catch times/locations.

## Research tasks
- [ ] R1 After ≥ 2 spring + 2 neap sessions: compare HW-relative presence/bite curves (U1).
- [ ] R2 Obtain MPA tidal-stream data for a station near St John's for U6.
- [ ] R3 Milkfish behaviour literature.
- [ ] R4 Scout new sheltered sandy pockets (Changi, Southern Islands) with the habitat checklist.

## Dashboard tasks
- [ ] D1 Research tab: show prospective-session evidence (aggregates only) once data exists.
- [ ] D2 Keep public version V0.1 until C decides on a release.

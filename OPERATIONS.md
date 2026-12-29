# Operating Mullet Tide Lab SG v0.4

## Curate catches yourself (C only)
`data/catches.csv` is the master register, curated solely by C. M contributes catch photos and confirmations; C (or Claude on C's instruction) enters them. No status/approval/exclusion column. Every row is counted in the relevant analysis. Remove unwanted rows outright; to prevent automatic re-import, also remove the corresponding photo from photos/inbox. Correct values directly in the CSV. Keep unique catch_id values and use C, M or an other-angler code (O1, O2, …; the code-to-person key is kept privately by C, never in the repo), YYYY-MM-DD HH:MM Singapore time, DSM or Milkfish, location, optional session_id, photo path and notes. Region is derived from location on build. Existing 36 records are supplied, including M021 with user-directed imputed time; C006 year/time and C005 location remain uncertain in notes. Correct them as desired.

## New photos
Commit each new catch image under `photos/inbox/C/<location>/` or `photos/inbox/M/<location>/`, for example `photos/inbox/C/Kusu South/catch.jpg`. The location subfolder determines the region. With OPENAI_API_KEY, the build extracts date/time and species and adds a row directly if both are recognized. Identical file hashes and already registered paths are skipped. Missing/uncertain timestamp or species is logged, not guessed. No key: enter the record yourself in catches.csv. Inspect the generated CSV for recognition errors; correct it directly. No need to submit the original 36 images again. If you delete a row and keep its image in the inbox, it can be imported again. Use a private repository and check permissions before publishing. Never commit API keys.

## Tides
The daily workflow attempts to fetch MSS monthly high/low predictions and preserves cached months; new years need no manual annual upload if the source remains available. The shipped December 2026 cache contains 120 extrema. If the source is unavailable, cached data remains. The harmonic engine runs only when its dependencies and pilot checks pass. Dates without complete bracketing extrema remain grey. To add supplementary Tanjong Pagar high/low predictions, edit `data/extrema.csv` with timestamp_sgt,height,type (H/L),station,source. To add known daily ranges, edit `data/daily_ranges.csv` with date,low,high. Do not mix stations or datums in these tables. Current velocities are not water-level derivatives.

## Refresh and diagnose
Commit changes to main; Actions > Rebuild Tide Lab shows build logs and deployment. Manual refresh: Run workflow. Check logs for number of records, official extrema, harmonic extrema and validation warnings. The site publishes aggregates only; older deployments may have published individual rows. No editing or upload functionality exists on the dashboard. If a source fails, do not replace missing predictions with synthetic data. Verify newly imported values against source and check the source license before distributing.

## Field sessions and trip planning
Log every session, including blanks, in `data/sessions.csv` and `data/observations.csv` (columns in `field_notes/README.md`); landed fish go in `catches.csv` with the same session_id. Run `python src/field_analysis.py` to validate and summarise. Plan with `python src/trip_plan.py --outlook 14` or `python src/trip_plan.py YYYY-MM-DD`. These files are not shown on the dashboard. Note that this repository is public.

## Window rules
Edit `data/model_rules.json` (anchors, regime thresholds, daylight planning hours) to recalibrate; the dashboard picks them up on the next build and `src/trip_plan.py` uses them immediately. Record the reasons in `knowledge/decision_log.md`. Window logic is duplicated in `src/tidelib.py` and `docs/index.html`: keep them in step.

## Field-app features
- **Offline**: `docs/sw.js` saves the page and `data.json` (about two years of tides) on the phone; with no signal the saved copy is shown with an "Offline" note. When you add or rename files the page needs, add them to `ASSETS` in `sw.js` and bump `CACHE` (e.g. `tidelab-v2`).
- **Install**: `docs/manifest.webmanifest` and the icons make it installable (iPhone: Safari → Share → Add to Home Screen).
- **Daylight**: windows are limited to Singapore sunrise–sunset for each day (`planning_hours.mode = "daylight"` in `data/model_rules.json`; set `"fixed"` to use from/to hours). The sunrise calculation is mirrored in `src/tidelib.py`.
- **Sun mode**: high-contrast toggle in the app bar, remembered on the phone.

## Tide coverage
The forecast uses the published MSS table when a day is fully covered, otherwise calculated tides (TICON-4 via pyTMD, about two years ahead; checked against published tables on every build and refused if the check fails). The engine needs no network, so `python src/build.py --offline` also produces calculated tides when pyTMD is installed. The dashboard's recommendation card names the source used for each day.

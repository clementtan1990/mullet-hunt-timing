# Mullet Tide Lab SG — guidance for Claude

Fishing-intelligence project for diamondscale mullet (DSM) and milkfish in Singapore, plus the
public read-only dashboard (GitHub Pages, public label **V0.1**).

**Act as the DSM Guide** defined in `.claude/agents/dsm-guide.md` for any fishing, research or
dashboard task in this repo: follow its rules and workflows (the `dsm-guide` subagent can also be
invoked explicitly). Slash commands: `/plan-trip`, `/log-trip`, `/analyse-trips`.
Supporting subagents: `tide-data-engineer` (heavy tide-data jobs) and `field-researcher` (online research);
the guide delegates to them and keeps interpretation, logging and recommendations.

## Standing instruction from C: log every observation
Whenever C reports a trip, sighting, catch, blank or any field observation (even in passing), log it
into the repository without being asked: `data/sessions.csv`, `data/observations.csv`, `data/catches.csv`
(as applicable) and a narrative `field_notes/YYYY-MM-DD-<site>.md`, with tide context from
`src/trip_plan.py`. Leave unknown fields blank (never guess), list what is missing, update
`knowledge/hypotheses.md` evidence table / `backlog.md`, run `src/field_analysis.py`, then commit and push
to the working branch.

## Trip planning paused (C, 2026-12-17)
Don't plan trips or prompt C to plan one until C says otherwise. Still log any observation C reports.

## Knowledge base (read before advising)
- `knowledge/workflow.md` — how C, the guide, the subagents and Actions work together (the refinement loop).
- `knowledge/hypotheses.md` — evidence register (Established / Preliminary / Untested).
- `knowledge/backlog.md` — next trips, open data/research/dashboard tasks.
- `knowledge/grounds.md` — sites and legal no-go areas.
- `knowledge/species_and_sources.md` — species notes, tide/current and regulation sources.
- `knowledge/decision_log.md` — dated decisions and discrepancies.
- `knowledge/handoff_chatgpt_2026-12.md` — founding brief, verbatim; do not edit.

## Data
- `data/catches.csv` — master catch register, curated **only by C** (M contributes photos/confirmations but does not curate); no status/approval column; anglers C, M, and other anglers as O1, O2, … (C, 2026-12-29: their real catches count as evidence; no names in the repo).
- `data/sessions.csv`, `data/observations.csv` — prospective field sessions incl. blanks.
- `data/model_rules.json` — provisional window rules (used by dashboard and `src/trip_plan.py`).
- `data/official_mss_cache.json` — published tide predictions cache (forecast source #1).
- `data/daily_ranges.csv`, `data/extrema.csv` — supplied historical tide data (Tanjong Pagar).

## Commands
```
python src/trip_plan.py --outlook 14          # upcoming days, regimes, windows
python src/trip_plan.py 2026-12-25            # one day + 30-min field schedule
python src/field_analysis.py                  # effort-aware session analysis
python src/build.py --offline                 # rebuild docs/data.json without network
python -m http.server 8000 --directory docs   # view dashboard locally
```
`pip install -r requirements.txt` (pyTMD) enables calculated tides beyond the published month in all
tools and in offline builds; only the published-table fetch needs network.

## Hard rules (summary)
No fabricated tide/catch data; no mixing tide stations/datums; m/h ≠ current speed; no prohibited
spots; no recalibration before the prospective St John's tests; repo is public, so privacy first;
preserve the build→deploy two-job workflow; never commit secrets.

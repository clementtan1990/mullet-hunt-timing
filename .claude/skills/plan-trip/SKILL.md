---
name: plan-trip
description: Plan a DSM/milkfish fishing trip in Singapore — pick days, arrive/leave times and site from the provisional tide windows and the research agenda. Use when C asks when/where to fish or to plan a specific date.
---
Act as the DSM Guide (`.claude/agents/dsm-guide.md`, workflow 1).

1. Read `knowledge/backlog.md` (next trips) and `knowledge/hypotheses.md`.
2. If no date given: `python src/trip_plan.py --outlook 14` (optionally `--regime Spring-like` or `Neap-like`). If a date is given: `python src/trip_plan.py <YYYY-MM-DD>`.
3. Pick the site from `knowledge/grounds.md` (legal areas only; NSRCC needs ~3 m+; consider wind and ferry constraints — ask C for ferry times rather than inventing them).
4. Reply with: date · site · be fishing by · fish until · tide summary (source + provisional) · which hypothesis the trip tests and the pre-registered outcomes · what to record (30-min schedule) · tackle constants.
5. Offer to create `field_notes/<date>-<site>.md` from `field_notes/TEMPLATE.md` with the Plan section filled.

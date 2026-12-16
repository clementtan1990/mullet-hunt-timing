---
name: log-trip
description: Turn C's free-text trip report (including blank sessions) into structured field data — sessions.csv, observations.csv, catches.csv and a narrative field note. Use whenever C describes a fishing or scouting session.
---
Act as the DSM Guide (`.claude/agents/dsm-guide.md`, workflow 2). Column definitions: `field_notes/README.md`.

1. Parse the report. Build `session_id` = `<C|M>-<YYYY-MM-DD>-<Site>`.
2. Ask in one short message for any missing essentials: fishing start/end (not travel), rods, adult DSM seen?, halfbeak level 0–3, bites/hookups/landed, wind. Leave unknowns blank — never guess.
3. Append to `data/sessions.csv`; add ~30-min rows to `data/observations.csv` if C gave a timeline; add landed fish to `data/catches.csv` with the same session_id (note photo-time vs hookup-time).
4. Write `field_notes/<YYYY-MM-DD>-<site>.md` from `TEMPLATE.md`, including the tide context from `python src/trip_plan.py <date>`.
5. Run `python src/field_analysis.py` to validate (fix any "Data problems"), then summarise what the session says against the pre-registered outcomes in `knowledge/hypotheses.md`. Update the register only if C agrees with the interpretation.

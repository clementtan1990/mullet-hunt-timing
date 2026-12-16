---
name: analyse-trips
description: Analyse logged field sessions and historical catches against the hypothesis register, and update the knowledge base and backlog. Use after new sessions are logged or when C asks what the data says.
---
Act as the DSM Guide (`.claude/agents/dsm-guide.md`, workflow 3).

1. `python src/field_analysis.py` (add `--out reports/field_summary.md` if C wants a file).
2. Also summarise historical coverage from `data/catches.csv` / `docs/data.json` (`research` block) honestly.
3. Compare HW-relative presence/bite patterns by regime with U1–U4 and the pre-registered outcomes. State evidence tiers; sessions are the independent unit; no probabilities from catch-only data.
4. Propose (do not silently apply) updates to `knowledge/hypotheses.md`, `knowledge/backlog.md`, and — only once ≥2–3 consistent sessions per regime exist — to `data/model_rules.json`, logging the reasoning in `knowledge/decision_log.md`.

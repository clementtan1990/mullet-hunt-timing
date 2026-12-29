# Decision log

Dated record of modelling, data and dashboard decisions, and discrepancies found.

- **2026-12-16** — Guide agent created (`.claude/agents/dsm-guide.md`). ChatGPT handoff archived
  verbatim in `knowledge/handoff_chatgpt_2026-12.md`.
- **2026-12-16** — Window rules moved from hard-coded JS into `data/model_rules.json`; `build.py`
  publishes them as `rules` in `docs/data.json`; dashboard falls back to built-in defaults.
  Values unchanged (still provisional, unfitted). Python port in `src/tidelib.py` verified to give
  identical windows to the dashboard for 16/21/24/30 Dec 2026.
- **2026-12-16** — Prospective field logging added: `data/sessions.csv` (one row per session,
  blanks included) and `data/observations.csv` (30-min intervals). Not published on the dashboard.
- **2026-12-16** — Observed: repository is **public**, so `data/catches.csv` (precise times and
  locations for C and M) is publicly visible despite handoff §14 ("do not publish precise catch
  histories without contributor consent"). Raised with C; no data moved.
- **2026-12-16** — Observed: last committed `docs/data.json` has 0 calculated (harmonic) extrema.
  *Correction (same day):* that file was from a local offline build; the Actions build does produce
  calculated tides (see below), so the live site already covered dates after December.
- **2026-12-16** — Note: C001 (C, milkfish 14:25) and M028 (M, DSM 12:47) are both St John's on
  19 Sep 2025 — separate angler sessions on the same day.
- **2026-12-16** — C's standing instruction: log all observations C reports into the repository
  (sessions/observations/catches CSVs + field note), then commit and push. Recorded in CLAUDE.md and
  the agent definition.
- **2026-12-16** — Logged blanks C-2026-10-13-StJohns and C-2026-12-10-StJohns with blank start/end
  times (not supplied). `field_analysis.py` now accepts sessions with unknown effort: they count as
  sessions, not in rod-hour rates.
- **2026-12-16** — Dashboard redesign approved by C (incl. prev/next-day arrows and first-available-date fallback): single responsive
  page; phone layout has bottom tab bar, recommendation card first, then tide curve, calendar, 7-day
  list; desktop is two columns. Chart redrawn at true pixel width (readable text on phones), high/low
  labels and "now" marker; calendar cells show the daily range number (not colour alone); 7-day
  outlook rows are tappable; dark mode; region chips replace the Research dropdown; evidence tiers
  shown. Added previous/next-day arrows on the recommendation card (flagged for approval against the
  "avoid redundant date buttons" guideline). If today has no predictions, the first available date is
  selected. Window logic copied unchanged (verified identical windows); getDay now also returns the
  day's high/low events.
- **2026-12-16** — Tide coverage: Actions logs show the calculated-tide engine running and passing its
  pilot check (9,441 high/lows to Jan 2028; 2021 holdout avg error 4.8 min / 0.11 m). Agreement with the
  Dec 2026 published table: mean 10 min / 0.05 m (max 26 min / 0.16 m). Changes: the engine now also runs
  in `--offline` builds (it needs no network); `tidelib.load_series(dates)` covers requested historical
  dates so local tools give tide context for past sessions; trip_plan prints the accuracy check when it
  uses calculated tides; the dashboard names the tide source on the recommendation card.
- **2026-12-16** — Added subagents `tide-data-engineer` and `field-researcher`; the guide keeps logging,
  interpretation and recommendations. Tide refresh stays in the build pipeline (no agent).
- **2026-12-16** — Note: scheduled Actions runs start hours late (e.g. 12:20 UTC vs 01:15 UTC cron) —
  GitHub schedule delay, not a failure.
- **2026-12-16** — Correction from C: only C curates `data/catches.csv`; M is a contributor, not a curator. README (inherited text said "C and M curate"), OPERATIONS, CLAUDE.md and the guide agent updated.
- **2026-12-16** — iPhone home-screen app: title hidden under the status bar (C's screenshot). Added black-translucent status-bar style, extra top padding in standalone mode, dark theme-color, and landscape safe-area gutters.
- **2026-12-16** — Field-app features (C chose offline, daylight, sun mode): service worker + manifest + icons
  (network first, saved copy offline, offline banner); windows limited to computed Singapore
  sunrise–sunset instead of fixed 07:00–19:00 (planning constraint, not a fish-rule recalibration; JS and
  Python verified identical on 134 days over 13 months); night shading and sunrise/sunset on the
  recommendation card; high-contrast sun mode. "Right now" strip was prototyped and removed (not chosen).
- **2026-12-16** — Correction from C: St John's boats run roughly hourly; leaving at 12:50 on 10 Dec was
  C's choice, not a ferry constraint.
- **2026-12-16** — Header still blurred on C's iPhone (iOS blurs ~20pt below the status bar; the standalone-only padding never applied, as iOS reads home-screen settings at install). Phone header now always padded by safe-area inset + 24px; service-worker cache bumped to v2.
- **2026-12-16** — C: tooltip disabled on touch devices (hover: none); the chart is display-only on phones, while desktop hover and keyboard keep it. Note: this departs from the handoff's 'mobile touch tooltip' requirement at C's request.
- **2026-12-17** — C paused trip planning until further notice. The guide doesn't plan or propose trips; logging continues.
- **2026-12-29** — ~~Reports from other anglers logged as anecdotes only~~ (Claude's first handling; superseded the same day).
- **2026-12-29** — C: real catches reported by other anglers **count as evidence**; C won't rely on C and M data alone. This departs from the handoff's "C and M exclusively". Other anglers are coded O1, O2, … (key kept privately by C). Timed catches go in catches.csv; untimed or approximate counts go in session notes. The 23 Dec Changi report is logged as O1 (2 DSM) and O2 (about 5–6, untimed). Also: blank count fields in sessions.csv now read as unknown, not zero, and DSM per rod-hour uses only sessions with known effort.

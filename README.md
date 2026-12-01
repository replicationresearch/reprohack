# reprohack

Includes materials from the ReproHack Münster event and the R2 Special Issue on AI-led robustness checks.

**Website:** the main report ("ReproAI at the ReproHack Münster 2026") is `index.html`, served by GitHub Pages from the `main` branch: https://replicationresearch.github.io/reprohack/

- `reports/` - the ten individual reproducibility reports (Markdown), each with an independent re-verification section (2026-12-01)
- `overview_table.json` - overview of all checks (teams, targets, data, severity counts, summaries)
- `tools/` - scripts used to build the website from the reports (`build_site.py` reads the report files and `overview_table.json`)

Severity scale: P0 blocker, P1 high, P2 medium, P3 low (REPRO_STANDARDS v1).

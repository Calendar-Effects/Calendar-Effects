# 0014. Team organisations, a committed results pack, and credit for every member

- **Date:** 2026-11-25
- **Status:** Agreed 2026-11-25 (proposed by Mahad)
- **Agreed by:** Mahad (2026-11-25), for the team

## Context
The published pieces (docs site, dataset, model, Space) were under Mahad's personal accounts. Every member should be able to link them on a résumé, with credit for the others, and the work should not depend on one person's account.

The final numbers also lived only in `data/results/` (gitignored) on one laptop. Teammates writing the report, slides and video would have had to run the whole pipeline to see them.

## Decision
- **Team organisations:** `Calendar-Effects` on github.com and `calendar-effects` on Hugging Face, with all four members.
  - **GitHub:** the docs site's repository (`docs`, which Mintlify deploys) and the hosted dashboard's repository (`dashboard`, which Streamlit Community Cloud deploys).
  - **Hugging Face:** the dataset (`calendar-effects`), the model (`big-move-model`), the Space (`dashboard`) and the live feed (`live-feed`).
  - Names and links come from `common.settings` (`HF_OWNER`, `HF_REPOS`, `GITHUB_ORG`, `LINKS`). The code itself stays on github.sfu.ca.
- **The results pack, `docs/results/`, is committed:** every number the report needs, its tables and charts, and the full output of the checks. `scripts/export_results.py` writes it from a full run (and from the SFU cluster run), so the numbers come from the run and are never retyped. The docs site shows it as its Results page, and the dataset carries a copy. This is the second exception to AGENTS.md rule 4, for small final results only.
- **Credit:**
  - `CITATION.cff` lists all four members; GitHub shows it as "Cite this repository".
  - The cards, the docs site and the dashboard name the team.
- **Splits on Hugging Face:** `daily_signals` and `big_move_predictions` are published in the model's own time split, by year (train, validation, test). Tables not used for training are one `full` split.
- **AI usage logs** stay in step with the work: `tests/test_ai_usage.py` checks that every member has a log, that every handoff note has an entry in its author's log, and that every entry has its three parts.

## Alternatives considered
- **Keeping personal accounts:** one person's account would hold the team's work, and credit would be unclear.
- **Mirroring the whole code to github.com:** it would also publish `clean/` (raw prices), so only the docs and dashboard repositories leave github.sfu.ca.

## Consequences
- **Every member:** accept the organisation invitations on GitHub and Hugging Face. Link the docs site, the dashboard, the dataset and the model on your résumé. Cite the project with `CITATION.cff`.
- **After a full run:** `python3 src/hosting/snapshot.py`, then `python3 scripts/export_results.py`, then commit `hosting/snapshot/` and `docs/results/`.
- **Publishing:** `python3 src/hosting/publish_hf.py --upload` publishes to the organisation (membership with write access needed). Old personal URLs redirect.
- **No contract changes.**

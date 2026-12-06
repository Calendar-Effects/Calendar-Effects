# 0016. A public copy of the code on github.com

- **Date:** 2026-12-05
- **Status:** Agreed 2026-12-05 (asked for by Mahad)
- **Agreed by:** Mahad, for the team

## Context
The course repository on github.sfu.ca is private: only the team and the course staff can open it. The slides' last page, the README and the Hugging Face cards point readers to github.com/Calendar-Effects, but outsiders saw only the `dashboard` repository there, because `docs` and `live-stream` are private and the main code was not on github.com at all. The course encourages open-sourcing the project.

What we checked on 2026-12-05:
- **The history holds everyone's email address:** 106 commits with SFU addresses (which show computing IDs), one with a work address, two with machine names. Copying the history would publish them.
- **`clean/prices.parquet` and `clean/master.parquet` hold Yahoo's prices** (adjusted close, volume and returns for 98,046 stock-days). Decisions 0011 and 0015 keep prices off every public repository.
- **Nothing else in a copy has prices:** the other Parquet files (`clean/pageviews.parquet`, `clean/retail_sales.parquet`, `hosting/snapshot/replay_rows.parquet`) have no price columns.
- **No secrets** (tokens or keys) are committed.
- **The AI-usage logs and handoff notes** are already public on the docs site (`docs-site/log/`).

## Decision
**A public, read-only copy** of the repository lives at `github.com/Calendar-Effects/Calendar-Effects` (`common.settings.PUBLIC_REPO`). github.sfu.ca stays where we work, commit and submit.

`scripts/sync_public_repo.sh` makes the copy:
- **every committed file except the prices** (`clean/prices.parquet`, `clean/master.parquet`), plus `PUBLIC_COPY.md`, which says what the copy is and how to rebuild the prices with the ETL;
- **without the history:** each sync is one new commit, "Sync from <commit>", by a neutral author ("Calendar Effects team", an `.invalid` address), so nobody's email appears;
- **one way only:** nobody edits the public repository; the next sync would overwrite it.

The git hooks run it after each commit and each `git pull` on `main`, like the docs, dashboard and live-stream syncs (decisions 0011, 0013, 0015). `scripts/install_git_hooks.sh` sets `git config calendar-effects.publicRemote` and adds it to the hooks.

## Alternatives considered
- **A full mirror (`git push --mirror`):** the simplest to keep in sync, but it publishes every email address in the history and the price files in every past commit.
- **Rewriting the history** (for example with `git filter-repo`) to drop the emails and the prices: still public history, more to get wrong, and it would have to be redone on every sync.
- **Making the github.sfu.ca repository public:** SFU's GitHub is only reachable with an SFU login, so "public" there still excludes outsiders, and the prices would be in it.
- **Syncing both ways:** changes made on github.com could overwrite the course repository, where each member must commit their own work.
- **A scheduled job on github.com pulling from github.sfu.ca:** it would need a github.sfu.ca token, which decision 0015 chose not to depend on.

## Consequences
- **New:** `scripts/sync_public_repo.sh`; `common.settings.PUBLIC_REPO` and `LINKS["code"]`; a test that the copy has the project and no prices (`tests/test_hosting.py`).
- **Changed:** `scripts/install_git_hooks.sh` (a fourth sync and its address); `docs/running.md`, the README and tour chapter 9 mention the copy.
- **Each member:** run `scripts/install_git_hooks.sh` once more, so your commits and pulls keep the copy current. Pushing needs `gh auth login` with write access to the Calendar-Effects organisation; without it, the push fails quietly and your commit still works.
- **Links:** github.com/Calendar-Effects now shows the code, so the slides' last page and the README links are correct. Pin the repository on the organisation page so visitors see it first.
- **Licence:** the copy has none yet, which means all rights reserved. Choosing one (for example MIT for the code) is still open.
- No data contract changes.

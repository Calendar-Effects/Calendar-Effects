---
paths:
  - "config/**"
  - "src/common/**"
---

# Config and shared-code rules

`config/` and `src/common/` define the study for everyone: a change here changes every teammate's pipeline.

- **One row per item; the header is a contract.** Never rename, reorder or drop a column of a `config/` CSV; the loaders in `common.contracts` refuse a header that differs from `docs/data-contracts.md`. A new column is a contract change: edit the doc and `contracts.py` together and write a decision record.
- **Ids follow the formats the tests check:** snake_case `event_type` and `category`, Yahoo Finance tickers in capitals, two-letter `country` codes, Wikipedia titles with underscores, `in_scope` `yes` or `no`.
- **Candidates are `in_scope = no`.** Adding a candidate costs nothing. Switching one to `yes` changes the analysis: agree it with the team or in a decision record, then re-run the ETL. `pytest` says which scripts.
- **Every `listed` event date needs a source** in `config/event_dates.csv`.
- **The market index is not a retailer.** It is `common.study.MARKET_TICKER`; `price_tickers()` adds it to the downloads.
- **`common.study` values feed both the streaming job and the batch study.** Changing one (years, windows, thresholds, market index) means a decision record and re-running both, or the streaming vs batch comparison stops lining up.
- **New shared values go in one place:** research settings in `study.py`, locations and connections in `settings.py`, schemas and config loaders in `contracts.py`. A new list people will add to becomes a `config/` CSV, a contract, a loader and a test in `tests/test_config.py`. Then add it to `tests/test_no_hardcoding.py` so copies in code are caught.
- **Run `python3 -m pytest -q` after any edit here.**

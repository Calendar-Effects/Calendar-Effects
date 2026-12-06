---
paths:
  - "etl/**"
---

# ETL rules (download and clean)

- **Scope comes from `config/`, never from the script.** Download and clean exactly the in-scope rows: tickers from `common.contracts.price_tickers()`, Wikipedia titles from `load_wiki_articles(in_scope_only=True)`, retail series from `load_retail_series()`, events from `expand_events(STUDY_START_YEAR, STUDY_END_YEAR)`. Filter what you read from `raw/` by the same lists, so a leftover file of a dropped ticker is ignored.
- **Dates come from `common.study`** (`STUDY_START`, `STUDY_END`, and the `_YEAR` versions). Format them as each API needs (`.isoformat()`, `.strftime('%Y%m%d')`).
- **Paths come from `common.settings`:** `RAW_DIR / '<source>'` for downloads, `clean_path('<dataset>')` for output. Scripts must work when run from any folder.
- **Download once.** Cache raw files under `raw/` (gitignored, never edited by hand or by Claude). Downloaders are resumable and idempotent: skip files already present and say what was skipped or failed.
- **Validate before writing:** `require_contract('<dataset>', pandas_columns(df))` right before `to_parquet`. Cast to the contract's types explicitly (for example `volume` to long) instead of relying on inference.
- **Wikimedia:** send a descriptive User-Agent with a contact address, as Wikimedia's API policy requires. `etl/pageviews_download.py` uses the REST per-article daily endpoint with `user` traffic (no bots).
- **Prices:** check missing trading days, splits (a one-day move above 40% is suspicious) and duplicates; the clean scripts print these checks.
- **Keep the owner's style.** Each script belongs to one person (`docs/etl-guide.md`): flat, commented scripts that teammates who are learning can read top to bottom.
- **After changing a clean file,** run `python3 -m pytest -q`: `tests/test_clean_files.py` checks it against its contract and `config/`. Commit the script and its clean file together.

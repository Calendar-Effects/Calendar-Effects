# contract-checker memory

Recurring findings and their fixes. Keep it short and factual.

## Data as built (checked 2026-11-16)
- The four clean files (`clean/prices.parquet`, `pageviews`, `retail_sales`, `master`) match their contracts; `tests/test_clean_files.py` checks them on every test run.
  - `volume` was int32 until 2026-11-16. `etl/prices_clean.py` now casts it to long; `master` inherits it.
- `master.event_type` only labels trading days (no `us_thanksgiving`, no weekend Halloweens) and labels every day of multi-day Prime Day. Event-window code must take events from `expand_events`, never from this column.
- The `events` table is not stored: code calls `expand_events(STUDY_START_YEAR, STUDY_END_YEAR)`. `etl/build_events.py` writes a browsing copy to `data/events.parquet` that nothing reads.
- Retailer labels (`country`, `retailer_type`) are typed once in `config/retailers.csv`; since 2026-11-17 `etl/join_master.py` copies them into `master` (the market index gets `common.study.MARKET_COUNTRY`/`MARKET_RETAILER_TYPE`), and the `master` contract has both columns (decision 0005, merge with Anushiya's tickers work).

## Recurring mistakes
- **Stream outputs are folders of `batch_id=N` subfolders:** check them with `parquet_columns(folder)`, which reads the files' own schema. Reading them into pandas first adds a `batch_id` column and turns nullable int columns (`abnormal_return`, `attention_spike`) into double, so `check_columns` reports false mismatches.
- **Hard-coded values (fixed 2026-11-16, decision 0005):** ticker lists, years, `raw/`/`clean/` paths, the Kafka topic and the cluster servers were typed into the ETL and Kafka scripts. They now come from `config/` and `common/`, and `tests/test_no_hardcoding.py` fails on any new literal. Watch for copies the test can't see (computed years, split strings).
  - The scanner matches whole literals, whole words inside strings (`df.filter("ticker != 'SPY'")`, `'AMZN WMT'.split()`), f-string parts and bare data folders (`REPO_ROOT / 'clean'`). It misses event display names (`'Black Friday'`), `'data'`/`'results'`/`'signals'` as bare segments and values built at run time; check those by eye.
  - Lines ending `# not-config: <reason>` are skipped; a marker with no reason is not. Check that the reason is true (pandas' `'M'` month code, a bootstrap count), not a way around the rule.
- **Integer columns by inference:** `inferSchema` gave `volume` int32, and `pd.to_numeric(errors='coerce')` turns a column float64 as soon as one value is missing. `require_contract` then refuses the write. Cast counts explicitly (`.cast('long')`, `.astype('int64')` after `dropna`).
- **Partial commits:** the pre-commit hook tests a copy of what the commit will contain (the staged files, plus tracked changes for `git commit -a`), so a commit missing a file it needs (a staged `git mv` without its edits, an untracked `settings.py`) is blocked. Stage everything a change needs together. `tests/test_commit_hook.py` covers the hook.
  - The copy is taken before the Bash command runs, so the hook refuses `git add … && git commit …` in one call. Run them as separate calls.
  - It fires when a part of the command starts with `git commit`. Quoted text with `&& git commit` inside still trips it (Cursor runs this hook too).
- **Silent nulls from `from_json`:** in PERMISSIVE mode (Spark's default) a field of the wrong JSON type becomes null with no error, and `check_columns` on a stream built from `spark_schema` can never catch it.
  - Fixed in `src/streaming/job.py` with FAILFAST.
  - Spark prunes unused fields, so only fields the job reads are checked. A bad `ret` stops the job; a bad `volume` does not.
  - Any new consumer should use FAILFAST too.
- **Rolling vs fixed market model (fixed 2026-11-16):** summing the daily rolling ARs does not give the batch CAR. The median |ΔCAR| was 0.0026, and 7 of 590 windows flipped significance.
  - `stream_event_car` now fits one model per event on days −125 to −6, like the batch study, so its `car` should equal the batch CAR exactly.
  - Flag any code that sums `stream_signals.ar` to get a CAR.
- **Batch vs stream check without Kafka (2026-11-17):** run `streaming.signals.update(new_state(), ticker, rows, '9999-12-31', events)` per ticker on `master` (with `mkt_ret` joined, event dates as ISO strings) and outer-join to `eventstudy.car.compute_cars` on `ticker, event_type, event_date`. At first check, all 600 windows matched to 1e-14.
- **New contracts need a decision record** (AGENTS.md rule 1). Editing docs and `contracts.py` alone passes the tests, so check `docs/decisions/` by eye.
- **Result CSVs:** the event-study rule asks for the code version on every output. A `.json` next to the parquet does not cover CSVs written by a second script.
- [Comparison checks](comparison-checks.md): OK with an empty or truncated side, duplicate keys passing, twin contracts not tied by a test (task #9, 2026-11-17).

## Reference
- [Running tests](running-tests.md): global `python3` has no pytest; use `.venv/bin/python3 -m pytest -q`.

---
name: comparison-checks
description: What to probe in any stream-vs-batch (or other A-vs-B) comparison code — empty/partial inputs passing, duplicate keys, twin contracts not tied by a test
metadata:
  type: project
---

Recurring gaps found in `src/streaming/compare.py` (task #9, 2026-11-17). Check any new comparison for the same.

- **A pass reachable with no data.** Windows only in the batch whose day 0 is after the stream's last written window were called "still open", with no bound. An empty stream, or one that stopped in 2019, printed OK (0 or 240 of 600 matched). Fix: `ok` needs `n_both > 0`, and "still open" must be bounded by how far the stream got (last `date` in `stream_signals`), since the watermark only holds back the last few trading days.
- **Duplicate keys pass silently.** `merge(..., how="outer")` without `validate="one_to_one"` matches a duplicated row twice and still reports OK. The contracts say one row per key.
- **Twin contracts not tied by a test.** Decision 0006 says `batch_event_car` has exactly the `stream_event_car` columns, but no test asserted `CONTRACTS["batch_event_car"] == CONTRACTS["stream_event_car"]`, and the comparison normalised both sides with the stream's contract.
- **Validate files on disk with `parquet_columns`**, for both sides, not `pandas_columns` of the read-back frame (see the stream-folder note in MEMORY.md).

**Why:** the script's exit code is meant to gate `run_everything.sh` and the report's "600 of 600" claim; a false OK there is worse than a false failure.
**How to apply:** probe any comparison with an empty side, a truncated side and a duplicated row before calling it clean.

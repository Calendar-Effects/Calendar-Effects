"""Build the `events` table (see docs/data-contracts.md) from config/event_types.csv
and config/event_dates.csv, and write a copy to data/events.parquet for browsing.

Pipeline code does not read this file: it calls common.contracts.expand_events
directly, so it always matches config/.

Run: python3 etl/build_events.py
"""
from __future__ import annotations

import pandas as pd

from common.contracts import expand_events, pandas_columns, require_contract
from common.settings import DATA_DIR, REPO_ROOT
from common.study import STUDY_END_YEAR, STUDY_START_YEAR

OUTPUT_PATH = DATA_DIR / "events.parquet"


def main() -> None:
    rows = expand_events(STUDY_START_YEAR, STUDY_END_YEAR)
    df = pd.DataFrame(rows)
    require_contract("events", pandas_columns(df))

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(OUTPUT_PATH, index=False)

    print(f"{len(df)} event occurrences, {df['event_type'].nunique()} event types, "
          f"{STUDY_START_YEAR}-{STUDY_END_YEAR}")
    print(df.groupby("event_type").size())
    print(f"written to {OUTPUT_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()

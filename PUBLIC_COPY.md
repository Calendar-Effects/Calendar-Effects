# About this repository

This is a read-only copy of the Calendar Effects project (CMPT 732, Simon Fraser University, Fall 2026).
We develop and commit in the course's repository on github.sfu.ca; every change there is copied here
automatically (`scripts/sync_public_repo.sh`), so please don't open pull requests here.

**Prices are not included.** `clean/prices.parquet` and `clean/master.parquet` hold daily prices from
Yahoo Finance, which we don't republish. To rebuild them:

```bash
python3 etl/prices_download.py && python3 etl/prices_clean.py && python3 etl/join_master.py
```

Everything else, including the code, the configuration, the Wikipedia page views, the docs site and the
results, is here. Start with `README.md`, or the guided tour at https://calendar-effects.mintlify.app.

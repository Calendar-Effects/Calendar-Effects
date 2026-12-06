# AI usage: Sanchi

## 2026-11-15
- **Tool:** Claude (claude.ai, linked to Sanchi's computer)
- **AI did:** checked the raw Wikipedia files and found two renamed articles (Amazon.com → Amazon_(company) in Sept 2017; The_Home_Depot → Home_Depot in May 2024) that left AMZN with near-zero views in 2016–17 and HD with near-zero views from May 2024. Updated `etl/pageviews_download.py` and `lookup/wiki_to_ticker.csv` to fetch both titles, and `etl/pageviews_clean.py` to add them together per ticker and day and print yearly checks. Wrote `etl/join_master.py`, reading events from the shared calendar (`common.contracts.expand_events`).
- **I did:** (Sanchi: fill in what you reviewed, ran and checked)

## 2026-11-18
- **Tool:** Claude (claude.ai, linked to Sanchi's computer)
- **AI did:** read teammates' new commits and handoffs and explained the current state of the project; explained the late-data test and the cluster commands to run; worked out why the first copy of the output failed (nested `stream/` folder) and the restart after the VPN dropped; checked the raw Wikipedia files for HD's January 2017 spike; drafted this handoff note and my STATUS section.
- **I did:** (Sanchi: fill in what you ran and checked yourself)

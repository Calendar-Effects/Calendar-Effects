# 0009. Study 38 retailers instead of 10

- **Date:** 2026-11-24
- **Status:** Agreed 2026-11-25 (proposed by Mahad)
- **Agreed by:** Mahad (2026-11-25), for the team

## Context
With 10 retailers the clean data was about 27,000 stock-days and 600 event windows:
- the clustered tests had little power, and no event was significant;
- the course asks for a scalable implementation and suggests a good-sized data set;
- the ProjectSummary weighs "Bigness".

Decision 0005 made the retailer list data (`config/retailers.csv`), so growing it needs no code change.

## Decision
- **Add 28 US-listed retailers** that traded through all of 2016–2025 and have a Wikipedia article for the whole period:
  - 25 store retailers: LOW, TJX, ROST, DG, DLTR, KR, KSS, DKS, ULTA, TSCO, ORLY, AZO, WSM, DDS, AEO, ANF, URBN, FIVE, BURL, CVS, CASY, SIG, SBH, GCO, OLLI;
  - 3 online retailers: W, JD, and BABA (moved from candidate to in scope).
- **Three articles were renamed during the period.** Both titles are listed and their views are added together, as for Amazon and Home Depot: Williams-Sonoma, Casey's and Burlington.
- **Result:** 39 tickers, 98,046 stock-days, 2,280 event windows. Every new ticker was checked before it was added: Yahoo has all 2,514 trading days, and Wikimedia has views in every month.

## Alternatives considered
- **All S&P 500 stocks:** far bigger, but most aren't retailers, so it would change the question.
- **Tickers listed after 2016 or delisted before 2026** (Chewy, Coupang, Nordstrom, Walgreens, Foot Locker): they break the full-period rule the tests enforce.
- **Boot Barn:** it had no Wikipedia article before Sept 2021, so its attention baseline would be empty for half the period.
- **TSX retailers** (L.TO, CTC-A.TO): they need a TSX market index, which is still an open question in decision 0005.

## Consequences
- **Data:** `config/retailers.csv` and `config/wiki_articles.csv` grow, and `clean/prices.parquet`, `pageviews.parquet` and `master.parquet` are rebuilt about 3.6× larger. The local streaming run, the comparison (2,280 of 2,280 windows equal) and the tests all pass.
- **Results change:**
  - Store retailers' mean CAR over all events is +1.1%, significant under the clustered test (p = 0.033).
  - Halloween: online minus store is −4.5% (p = 0.02).
  - The report should use the new numbers.
- **Limits:**
  - Online retailers are still only 7 of 38.
  - JD and BABA are Chinese companies measured against SPY.
  - Survivorship bias grows with the list: every company was picked because it still trades in 2026.
- **Runtime:** a local replay through the streaming job takes about 3.5× longer. Kafka runs should raise `--max-per-trigger` to 10 days × 39 tickers = 390.

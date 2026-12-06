# 0012. Scope: Wikipedia is the attention measure; GDELT and retail sales are not analysed

- **Date:** 2026-11-25
- **Status:** Agreed 2026-11-25 (proposed by Mahad)
- **Agreed by:** Mahad (2026-11-25), for the team

## Context
The work plan's Phase 2 milestone asked for a decision on GDELT (news volume, a second attention measure). Separately, the ETL cleans US Census monthly retail sales (`etl/retail_clean.py`, the `retail_sales` contract), but no analysis uses them. The report should say plainly what is in scope and what is not.

## Decision
- **Attention is measured with Wikipedia pageviews only.** GDELT is left out: it would need another large download and cleaning step, its daily counts by company are noisy, and Wikipedia already lets us test the attention question. The answer was that attention spikes cluster around shopping events but add nothing to the big-move model (decision 0007).
- **Retail sales stay cleaned but unanalysed.** `clean/retail_sales.parquet` and its contract stay, so a future extension can use them (for example, do strong monthly sales reports move retailers' CARs?). The report lists this under future work.

## Alternatives considered
- **Add GDELT now:** too late in the schedule for a second attention source, with no evidence it would change the findings.
- **Delete the retail sales code:** it works and is tested, and costs nothing to keep.

## Consequences
- The report's methods section names Wikipedia pageviews as the attention measure. Its limitations section names GDELT and retail sales as future work.
- No code or contract changes.

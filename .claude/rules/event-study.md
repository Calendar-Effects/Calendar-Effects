---
paths:
  - "src/eventstudy/**"
  - "notebooks/**"
---

# Event-study rules (batch)

- **Market model.** Estimate alpha and beta by OLS over an estimation window that ends before the event window starts. Never let the two windows overlap. Window lengths, the market index and thresholds come from `src/common/study.py`, the same values the streaming job uses (decision 0004).
- **Inputs come from the shared modules:** prices from `clean_path('master')` or `clean_path('prices')`, events from `common.contracts.expand_events(STUDY_START_YEAR, STUDY_END_YEAR)` (not master's `event_type` column), retailer labels by joining `load_retailers()` on `ticker`.
- **Abnormal return** = actual return − (alpha + beta × market return). **CAR** = the sum of abnormal returns over the event window.
- **One return definition** (simple or log) for the whole project, shared with the streaming job and recorded in `docs/decisions/`. The market index is recorded there too.
- **Significance.** Use the t-test and the Wilcoxon test, plus a test robust to event-date clustering (BMP, or standard errors clustered by event date), because many stocks share the same event dates. The trend test is CAR against year or era.
- **Report effect sizes and confidence intervals,** not only p-values. State the number of events and tickers in every table and chart.
- **Reproducible.** Use deterministic ordering and fixed seeds. Write outputs under `common.settings.RESULTS_DIR` (`data/results/`, gitignored), validate them with `require_contract`, and record which code version produced them.

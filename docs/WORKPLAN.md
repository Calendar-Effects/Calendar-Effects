# Calendar Effects: Team Work Plan

Phased division of work for four members, October 26 to December 11, 2026. A, B, C and D are placeholders for the group's names.

> **Updated Nov 6:** the task split by name is in `AGENTS.md`, and the ETL phase's timeline in [`docs/etl-guide.md`](etl-guide.md). Where this plan and those disagree on who does what or when, follow them. This file stays as the original plan.

> **Updated Oct 26:** the project is renamed from "Streaming Event-Study Engine" to **Calendar Effects** (decision 0002). The event list is now an expandable calendar in `config/event_types.csv`, so events such as Halloween or Chinese New Year can be added as rows (decision 0003). Wherever the tasks below name Black Friday, Cyber Monday and Prime Day, read them as "the in-scope events in the calendar".

## Overview

The plan keeps the A to D ownership from the detailed proposal and adds two things: a shared setup phase so people can work in parallel, and a rebalanced workload.

## Phase 0: Shared setup (Oct 26-28, everyone)

The goal is for all four people to be able to work independently afterward.

- **Everyone:** submit the proposal, create the CourSys group, create the repo, and add the instructor and TAs as collaborators. Agree on a branch and commit convention (each person commits their own work, as the course requires).
- **Together, in one 30-minute meeting:** write down the data contracts, meaning the exact columns and types for each file and Kafka message. For example:
  - Prices: `ticker, timestamp_utc, open, high, low, close, volume`
  - Attention: `page, timestamp_utc, views`
  - Events: `event_type, event_date, ticker (or all)`
- **B:** read the course Kafka instructions page and confirm the topic and access setup on the cluster.

The data contracts are the most important step in the plan. If C and D know the schemas, they can build against fake data while A and B are still downloading.

**Done when:** the repo exists, the schemas are in a `docs/` file, and everyone can run `spark-submit` on the cluster.

## Phase 1: Data and infrastructure (Oct 28-Nov 3)

| Person | Tasks |
| --- | --- |
| **A** | Download each ticker's price history once and cache it. Finalize the retailer list after checking data availability (TSX tickers especially). Write the clean price Parquet, partitioned by ticker. Build the event calendar (Black Friday and Cyber Monday computed from US Thanksgiving, Prime Day dates from Wikipedia) and verify it by hand. Add data-quality checks (missing days, splits, time zones). |
| **B** | Download the Wikipedia pageview dumps (or the REST fallback) in tmux on `ts.sfucloud.ca`, cached. Spark job that filters to retailer and event pages and writes Parquet. Create the Kafka topics. |
| **C** | Build the Structured Streaming skeleton against fake data following the schemas: Kafka source, event-time windows, watermarks, a trivial rolling mean written to Parquet. Learn the watermark behavior now, since it is the hardest new concept. |
| **D** | Write the batch market-model event study against a small hand-made sample: estimation window, abnormal returns, CAR. Set up the stats and plotting scaffolding in pandas and statsmodels. |

**Done when:** one ticker and one event travel end to end (A's Parquet, replayed into Kafka, read by C's job). This is the Week 2 milestone from the proposal.

## Phase 2: Pipeline and core analysis (Nov 4-10)

| Person | Tasks |
| --- | --- |
| **A** | Write the price replay producer (reads Parquet in timestamp order, adjustable speed-up). Finish and hand over the full clean dataset. Start the online-heavy vs in-store-heavy retailer labeling, with a written justification for each label. |
| **B** | Write the attention replay producer. Compute abnormal attention (pageviews vs a pre-event baseline, no look-ahead). Decide on GDELT with the group (see the rule below). |
| **C** | Real streaming job on all tickers: rolling-baseline abnormal returns, attention spikes, join with the event calendar, output to Parquet. Check that it handles late and out-of-order data. |
| **D** | Run the batch CAR on the full data. Add the trend test (CAR vs year or era) and tests that account for stocks reacting to the same dates (BMP or clustering by event date, alongside the t-test and Wilcoxon check). First look at results. |

**GDELT decision rule:** include it only if the core pipeline works end to end by Nov 10. Otherwise cut it, no debate. Treat earnings dates the same way: they are a bonus event type, not required.

**Done when:** streaming output and batch CAR both exist for all tickers.

## Phase 3: Validation, results, and write-up (Nov 11-17)

| Person | Tasks |
| --- | --- |
| **A** | Data section of the report. Final data-quality summary. Prepare the demo's data slides. |
| **B** | Lagged-correlation and event-aligned attention analysis (does attention lead or lag?), done with D. README and infrastructure notes. |
| **C** | The streaming vs batch comparison: define the tolerance, compute agreement, and explain any differences. Methodology section of the report. |
| **D** | Final charts: average CAR by event type, by retailer type, and over time; attention-vs-return plots. Results section. Lead the demo video. |

**Everyone:** write your own part of the AI Usage Report, one or two paragraphs on tools used, contribution, and your understanding of the code.

## Phase 4: Polish and submit (Nov 18-Dec 11)

- **Nov 18-24:** cross-review. Each person reads and runs one other person's component and must be able to explain it (A with B, C with D, as the proposal promises).
- **Nov 25-Dec 1:** edit the report to five pages, with the ProjectSummary and README for markers.
- **Dec 2-6:** record the demo (5-10 minutes, large fonts, no student numbers). Run the accelerated Kafka replay on the cluster, then shut the streaming job down.
- **Dec 7-10:** final fixes, tag `final`, and submit the report and video link.
- **Dec 11:** deadline. Treat Dec 8 as the real deadline.

## Two changes to the workload

1. **B had the heaviest load** (pageview ETL, Kafka setup, and all producers), and C and D both depend on B's output. The price producer moves to A, who already owns the price data, so B only handles attention and Kafka topics.
2. **C and D start on fake and sample data in Phase 1** instead of waiting. Without this, the middle of the project stalls while the data is downloading.

## Things to agree on early

- Who owns the demo video (the plan says D leads and everyone shares).
- Weekly 20-minute check-in times, plus one rule: if a task slips more than two days, say so right away, because everyone downstream is waiting on someone upstream.
- The timeline in the detailed proposal starts Oct 20, which has already passed, so Phases 0 and 1 are compressed into this week. If that is too tight, use the buffer weeks rather than cutting the validation step.

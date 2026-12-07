# AI usage: Sanchi

## 2026-11-15
- **Tool:** Claude (claude.ai, linked to my computer)
- **AI did:** found two renamed Wikipedia articles (Amazon, Home Depot) and updated the pageviews scripts to fetch both titles; drafted `etl/join_master.py`.
- **I did:** owned the pageviews dataset and the master join for the team. Directed the work, reviewed the fix and the join against the shared event calendar, and decided to merge both article titles per ticker and day. Built the Kafka side of my part: the topic setup, the master replay producer and the peek checker. Earlier (2026-11-01) I set up the first pageviews download and clean scripts.

## 2026-11-18
- **Tool:** Claude (claude.ai, linked to my computer)
- **AI did:** explained the cluster commands, found why the first output copy failed, and drafted this handoff.
- **I did:** ran the late-data test (#7) end to end on the SFU cluster: replayed all 27,654 messages with 1.9% sent 3 trading days late, ran the streaming job on YARN, recovered from a VPN drop by clearing HDFS and re-running in `tmux`, then copied the output back and verified it (600 of 600 windows match the direct computation and Areej's answer key, and mean CARs are unchanged). Investigated HD's Chinese New Year 2017 spike and confirmed it is real reader traffic. Reviewed my files changed under decision 0005 before agreeing to it.

## 2026-12-06
- **Tool:** Claude (claude.ai, linked to my computer)
- **AI did:** laid out options for extending the project; helped with report text; compared PR #1 with my commits and summarised the team's AI-usage logs; drafted this entry and my handoff. Mahad's session rebuilt my video clip at 4K from the deck's PDF.
- **I did:**
  - Late November: proposed making the project more ambitious with a prediction model and a results dashboard, and took it to the team; it became the big-move model and the Streamlit dashboard.
  - Early December: wrote the report's first draft, then drafted the final report together with Anushiya, who made some further changes; did its final read myself.
  - Early December: prepared and recorded the opening of the demo video: introduced the team and the project, explained why a streaming event study matters, walked through the tech stack (Yahoo Finance and Wikipedia data, Spark, Parquet, Kafka, Structured Streaming, MLlib, the SFU cluster and the Streamlit dashboard), stated the two research questions and the data scale (38 retailers, 98,046 stock-days, 2,242 event windows), and explained the event-study method step by step on Walmart's Black Friday 2024 window (market model against SPY, abnormal returns, CAR of +6.2% with a z-score of 1.70, below the 1.96 cut-off).
  - Today: reviewed my AI-usage log, decided how to describe my own contribution, approved and merged PR #1, and wrote my final handoff and STATUS.

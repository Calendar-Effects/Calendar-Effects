---
paths:
  - "src/streaming/**"
  - "src/producers/**"
---

# Streaming rules (Spark Structured Streaming and Kafka)

- **Schemas come from the contracts module.** Build input schemas with `common.contracts.spark_schema("<dataset>")`; never type a schema by hand. Parse Kafka `value` as JSON with that schema.
- **Time is UTC.** Set `spark.sql.session.timeZone=UTC`. `master` messages carry a `date`; the job derives `timestamp_utc` (that date at 00:00 UTC) as its event time.
- **Use event time, not processing time.** Window on `timestamp_utc`. Set `withWatermark` before stateful aggregations and before stream–stream joins. Write the watermark delay, and why, in a comment and a decision record.
- **Handle late and out-of-order data on purpose.** Producers should be able to inject late or shuffled messages, so the job's behaviour can be tested and explained.
- **Locations and Kafka come from `common.settings` and `common.contracts`:** `KAFKA_BOOTSTRAP`, `KAFKA_TOPICS`, `clean_path`, `REPLAY_DIR`, `STREAM_DIR` and `STREAM_SUBDIRS`, `CHECKPOINT_DIR`. Tickers, the market index, events and windows come from `config/` and `common.study`; nothing is typed in (AGENTS.md rule 8).
- **One checkpoint per query.** Each query gets its own `checkpointLocation` under `checkpoints/<query-name>/` (gitignored). Never share checkpoints, or delete the checkpoint of a query you want to resume.
- **Outputs must be reproducible.** Write Parquet in append mode (or use `foreachBatch` for upserts), so replaying the same input gives the same output.
- **Producers only replay.** They read `clean/master.parquet` in date order with an adjustable speed-up, and never call live APIs.
- **No `collect()` or `toPandas()`** on streams or full datasets.
- **Stay comparable with the batch study.** Use the same return definition and baseline windows as `src/eventstudy/` (see `.claude/rules/event-study.md`), or the streaming vs batch comparison will not line up.

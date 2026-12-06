# Handoff notes

One short note per work session, written at the end of the session (`/handoff` does it for you). Notes are separate files, so two people never edit the same one, and there are no merge conflicts. The newest notes are shown to everyone's Claude at session start.

**File name:** `YYYY-MM-DD-<name>-<slug>.md`, lowercase with hyphens and no spaces, for example `2026-11-16-mahad-streaming-job.md`.

## Format

```markdown
# 2026-11-16 · Mahad · Streaming job reads master from Kafka

- **Done:** src/streaming/job.py reads the `master` topic with the contract schema; 7-day watermark; signals to Parquet.
- **Decisions:** watermark of 7 days (see decisions/0004).
- **Contracts:** no change.
- **Next:** add the attention spike rule.
- **Blocked on / needs from others:** Sanchi's Kafka topic on the cluster.
```

# AI usage logs

The course requires an AI Usage Report: each member writes one or two paragraphs on the tools they used, what they contributed, and their understanding of the code. Writing it from memory in December is hard, so each person keeps a running log here and turns it into those paragraphs at the end.

- **One file per person,** named by first name: `mahad.md`, `sanchi.md`, `anushiya.md`, `areej.md`. `/handoff` appends to yours.
- **Each entry:** date, tool, what the AI did, and what you checked, changed or decided yourself.

## Entry format

```markdown
## 2026-10-29
- **Tool:** Claude Code
- **AI did:** drafted the Kafka source and watermark code in src/streaming/job.py; explained how watermarks drop late rows.
- **I did:** chose the 10-minute delay, tested with late messages, rewrote the window logic after the first version double-counted.
```

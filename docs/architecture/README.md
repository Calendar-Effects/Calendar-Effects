# Calendar Effects, explained

A set of diagrams and plain-language guides for understanding the whole codebase: what it does, how each part works, why it was built that way, its limits, and how it could grow.

Most of this project was written with AI help. Each of us still has to explain our own part, review another person's (the cross-review), and answer questions about any of it. Start with guide 9a: it is the study plan, with likely questions and short answers.

Status as of 2026-11-26. When the code changes, update the matching diagram and guide in the same commit. Every command, in order, is in `docs/running.md`.

## The set

Each diagram has a guide with the same number. Both are Mermaid files (`.mmd`): the diagram shows how the parts connect, and the guide explains the ideas as short cards, read top to bottom.

| # | Diagram | Guide | What it covers |
|---|---|---|---|
| 1 | [01-big-picture.mmd](01-big-picture.mmd) | [01-big-picture-guide.mmd](01-big-picture-guide.mmd) | The question, the 7 stages, who owns what, first results |
| 2 | [02-config-and-shared-rules.mmd](02-config-and-shared-rules.mmd) | [02-config-and-shared-rules-guide.mmd](02-config-and-shared-rules-guide.mmd) | `config/`, `study.py`, `settings.py`, data contracts, team rules |
| 3 | [03-etl.mmd](03-etl.mmd) | [03-etl-guide.mmd](03-etl-guide.mmd) | Downloading and cleaning prices, page views, retail sales; the master join |
| 4 | [04-kafka-replay.mmd](04-kafka-replay.mmd) | [04-kafka-replay-guide.mmd](04-kafka-replay-guide.mmd) | Kafka, the producer, late data, replaying to files |
| 5 | [05-streaming-job.mmd](05-streaming-job.mmd) | [05-streaming-job-guide.mmd](05-streaming-job-guide.mmd) | Inside the Spark job: watermark, SPY join, state, alerts, event CARs |
| 6 | [06-batch-event-study.mmd](06-batch-event-study.mmd) | [06-batch-event-study-guide.mmd](06-batch-event-study-guide.mmd) | The answer key, significance tests, charts |
| 7 | [07-checks-and-guardrails.mmd](07-checks-and-guardrails.mmd) | [07-checks-and-guardrails-guide.mmd](07-checks-and-guardrails-guide.mmd) | The three-way check, the tests, the commit hook, team records |
| 8 | [08-running-it.mmd](08-running-it.mmd) | [08-running-it-guide.mmd](08-running-it-guide.mmd) | Running it on a laptop and on the SFU cluster |
| 9 | [09-code-map.mmd](09-code-map.mmd) | [09a-study-plan-and-qa-guide.mmd](09a-study-plan-and-qa-guide.mmd) | Where every idea lives in the code; the study plan and 33 questions with answers |
| 9 | | [09b-choices-limits-ideas-guide.mmd](09b-choices-limits-ideas-guide.mmd) | Design choices, limitations, ideas to improve or generalise it |
| 11 | [11-ml-and-dashboard.mmd](11-ml-and-dashboard.mmd) | [11-ml-and-dashboard-guide.mmd](11-ml-and-dashboard-guide.mmd) | The big-move model (Spark MLlib) and the live alerts dashboard (decisions 0007, 0008) |
| 12 | [12-hosting-and-live-demo.mmd](12-hosting-and-live-demo.mmd) | [12-hosting-and-live-demo-guide.mmd](12-hosting-and-live-demo-guide.mmd) | The hosted dashboard, the live feed, the cloud streamer, the github.com copies and Hugging Face (decisions 0010, 0011, 0013–0015) |
| — | | [10-glossary.mmd](10-glossary.mmd) | Every term, in plain words |

## Putting it on a Miro board

1. Open a `.mmd` file and copy all of it.
2. Paste it onto the board. Miro turns it into editable shapes. (Or: Creation bar → **Diagram → Build with code**, and paste into the code panel.)
3. Do the diagram first, then its guide beside it. Repeat for each number, left to right, and put the glossary at the end.

Miro lays the shapes out itself, so you can edit the text but not drag single boxes. If Miro rejects the colour lines (the `classDef`, `class` and `style` lines at the bottom of each file), delete them and paste again.

## Keeping it right

These files describe code, so they go out of date when the code changes. The guides name the files and functions they describe; the code map (diagram 9) is the quickest place to check what moved. To check a file still parses before pasting it, open it in [mermaid.live](https://mermaid.live).

# AI usage log · Mahad

## 2026-10-26
- **Tool:** Claude (claude.ai, linked to Mahad's computer)
- **AI did:** set up the shared repo scaffolding: AGENTS.md, CLAUDE.md, the docs/ structure, draft data contracts, the `.claude/` settings, hook, rules, skills and subagent, plus `src/common/contracts.py` and its tests. It also turned the work plan PDF into `docs/WORKPLAN.md`.
- **I did:** proposed the shared-repo setup for everyone's AI assistant (decision 0001), the project name Calendar Effects (decision 0002) and an expandable event calendar (decision 0003), and committed both to the team repo.

## 2026-11-10
- **Tool:** Claude Code
- **AI did:** set up the project `.venv` (PySpark 4.0.4 on Java 21), ran `etl/prices_download.py` (11 tickers × 2,514 trading days, 2016–2025) and `etl/prices_clean.py` to build `clean/prices.parquet` (27,654 rows), then ran the guide's checks plus extra ones: no duplicates, no >40% one-day moves, every ticker has the same trading days, and the biggest moves are real earnings days.
- **I did:** gave Claude the team's ETL guide and asked it to pull the repo and do my part (stock prices and volume), to check first whether any of it was already done, and to fix `.gitignore` so raw downloads stay out and the clean tables are shared. I fixed my access to github.sfu.ca (the SFU VPN, registering my SSH key and unlocking it) so the work could be pushed.

## 2026-11-16
- **Tool:** Cursor agent (Claude), while Claude Code was out of usage
- **AI did:**
  - Wrote the Structured Streaming job (`src/streaming/job.py`) and its per-ticker logic (`src/streaming/signals.py`): watermark, stream-stream join to SPY, `applyInPandasWithState`, a rolling market model for alerts, and a per-event market model for CAR.
  - Wrote the shared study settings (`src/common/study.py`), the new contracts and decision 0004, a file-based replay producer, a check script and 9 unit tests.
  - Debugged the local setup: pyarrow 26 breaks PySpark 4.0's stateful pandas, the TZ crash, and file-source ordering.
  - Ran the 10-year replay in order and with late data, and checked it against a direct numpy computation (exact match).
  - Ran the contract-checker, then switched the CAR to a per-event model after it showed the rolling-model CAR could not match the batch study.
- **I did:** ran this session in Cursor while my Claude Code usage was used up, and asked for the repo to be set up so I could switch between Cursor and Claude Code without losing context. Later I asked Claude Code to review this work and finish the tasks that were mine.

## 2026-11-16 (config-driven pipeline)
- **Tool:** Cursor agent (Claude)
- **AI did:**
  - Moved the ticker list, Wikipedia titles and FRED series into `config/` CSVs with contracts and loaders, and put paths and Kafka settings in `common.settings` and the study period in `common.study`.
  - Rewrote every ETL script, producer and topic script to read from those modules. It checked that the rewritten scripts reproduce the committed clean files, and that the streaming job still matches the direct computation.
  - Added tests that fail on typed-in values, invalid config and stale clean files, plus a commit hook (with its own tests) that runs them on what each commit will contain. It wrote AGENTS.md rules 8–11, CLAUDE.md, path rules and decision 0005.
  - Ran the contract-checker twice and fixed what it found.
- **I did:** I asked for the pipeline to be made generic and for CLAUDE.md to enforce it for everyone's future work. I decided that the AI should change teammates' scripts too and commit straight to `main`, with each owner reviewing their files afterwards (decision 0005) rather than before.

## 2026-11-17
- **Tool:** Claude Code
- **AI did:** installed a local Kafka 4.4 broker and replayed all of `clean/master.parquet` into it with `replay_master.py`. It ran the streaming job with `--source kafka` and checked the output with `scripts/check_streaming.py`: 600 of 600 event CARs and 25,050 daily rows match the direct computation. It found that Spark's workers need the activated `.venv` (otherwise there's no pyarrow), and wrote the handoff with a local Kafka recipe for the late-data test. It also merged Anushiya's pushed work with the unpushed config-driven pipeline: `master` keeps her `country`/`retailer_type` columns, now read from `config/retailers.csv`, and her duplicate tickers files were removed. After the merge, 84 tests pass and `run_everything.sh --skip-etl` passed.
- **I did:** asked for my remaining tasks to be done (#3 the Kafka test, #9 the stream-vs-batch comparison) after checking which were already finished, and chose how to merge with Anushiya's tickers work: labels stay in `master`, read from `config/retailers.csv`. I fixed my SSH access to github.sfu.ca (SFU VPN, registering and unlocking my key) so the work could be pushed.

## 2026-11-17 (streaming vs batch, task #9)
- **Tool:** Claude Code
- **AI did:** wrote `src/streaming/compare.py`, `scripts/compare_stream_batch.py` and 12 tests in `tests/test_compare.py`, ran Areej's `car.py` and the comparison: 600 of 600 event windows match to 1.8e-15, with the same significance call in 590 of 590. The contract-checker showed that an empty or truncated stream and repeated keys would still pass; it tightened the rules and tests, and fixed the contract text it flagged.
- **I did:** asked for task #9 as one of my tasks, and asked for a list of which of my tasks were done so I could report progress to the team.

## 2026-11-18 (cluster run, task #3)
- **Tool:** Claude Code
- **AI did:** copied the repo to the SFU cluster, replayed `master` into a separate test topic on the course Kafka, and ran the streaming job on YARN. It fixed the cluster command: the Kafka connector must go on `spark-submit --packages`. It copied the HDFS output back and checked it: 600 of 600 event CARs match both the direct computation and Areej's answer key.
- **I did:** connected to the SFU VPN for the cluster run and reconnected when it dropped, followed the run, and approved pushing the result.

## 2026-11-19 (questions, Miro guides, a new test, type fixes)
- **Tool:** Cursor agent (Claude)
- **AI did:**
  - Answered my questions about the config, each checked against the code and data:
    - why the three candidate retailers have no Wikipedia titles yet;
    - why `config/event_dates.csv` only lists Prime Day and Chinese New Year (the four kinds of date rule);
    - whether the "watch out" cards in guide 3 meant lost data. They don't: the answer key has all 600 windows, and the 100 Thanksgiving windows share Black Friday's day 0 and CAR.
  - Added a test to `tests/test_event_calendar.py`. It found that an in-scope `listed` event with no dates silently produced no events, so the test now requires exactly one date per study year.
  - Rewrote the architecture guides (`docs/architecture/*-guide.mmd`) as short Mermaid cards to paste into Miro:
    - built on a draft from another session, and rechecked the facts against the code (`retail_sales` is not used by the pipeline yet);
    - checked that all 11 render with mermaid-cli;
    - removed the `.txt` guides and updated the folder's README.
    - On 2026-11-16 it also drew a one-page Mermaid flowchart of the whole project for Miro.
  - Fixed the 14 Pyright type errors in `src/common/contracts.py` by giving each kind of date rule its own small type. It checked that `expand_events` gives identical output before and after, then committed and pushed.
  - Started a step-by-step walkthrough of the code (stop 1: `config/`, `study.py`, `settings.py`).
- **I did:**
  - Asked why `retailers.csv` and `wiki_articles.csv` differ and why only two events have listed dates, and asked for the test that closes the gap it found.
  - Asked for the wordy `.txt` guides to become concise, well-formatted Mermaid files for Miro, and chose to build on the other session's draft rather than start over. Earlier (2026-11-16) I asked for the one-page project flowchart.
  - Asked for a step-by-step walkthrough of all the code, to understand it.
  - Asked to fix the errors my editor showed in `contracts.py`, test, commit and push, and approved the push to `main`.
  - Questioned whether the guide's "watch out" cards meant our results were wrong.

## 2026-11-24 (38 retailers, big-move model, live dashboard)
- **Tool:** Claude Code
- **AI did:** checked 29 candidate retailers against Yahoo and Wikimedia, added 28 to `config/` and re-ran the ETL (98,046 rows). It wrote `src/ml/features.py` and `src/ml/train.py` (Spark MLlib with a purged time split, class weights, an attention ablation and a baseline), added live scoring to `src/streaming/job.py`, and built `src/dashboard/app.py` (Streamlit). It added four contracts, decisions 0007–0009, 9 tests, steps 7–9 of `run_everything.sh`, and updated the README and architecture docs. It verified the scaled stream (2,280 of 2,280 windows equal the answer key) and the model's test scores.
- **I did:** asked for the ML extension, more data and a live dashboard on a new branch, then asked for the branch to be merged into `main`.

## 2026-11-24 (merge, public page, Hugging Face)
- **Tool:** Claude Code
- **AI did:** merged the ML branch into `main` and pushed. It checked Hugging Face's current hosting rules (Streamlit is no longer built in; only static Spaces are free) and built a static public page (`hosting/space/`) that replays the stream's 2024–2025 output and shows each event's history with a 2026 trend forecast. It wrote `src/hosting/snapshot.py` (the page's data, checked against `stats.py`), `src/hosting/publish_hf.py` (stages the dataset, model and Space with cards; uploads only with `--upload`), decision 0010 and 10 tests. It checked the page in a browser: both themes, phone width, hover readouts and table views.
- **I did:** asked for free hosting, the dataset and model on Hugging Face, and an event view with old data and a forecast in one chart.

## 2026-11-24 (docs site that stays in step with the code)
- **Tool:** Claude Code
- **AI did:** reviewed my untracked annotated reading order (written at commit 515b5b9, missing the model, dashboards and publishing, with notes tied to line numbers). It checked Mintlify's current plans: the free plan has hosting, search, a private site and an MCP server; Autopilot is paid; github.sfu.ca needs the Enterprise plan. It built `docs-site/`: a ten-chapter tour written in plain words with questions and answers, and a generated page for every file. It wrote `scripts/build_docs.py`, a test that fails when the docs are stale or a file has no chapter, AGENTS.md rule 12, a sync script for a github.com docs repository, an optional git-hook installer, and decision 0011. It checked the site with `mint validate`, `mint broken-links` and `mint dev`.
- **I did:** asked for the reading order to stay in step with the code, for a better way to read the whole codebase, and for it on Mintlify, synced on each commit.

## 2026-11-25 (docs site live, git hooks, Hugging Face published)
- **Tool:** Claude Code
- **AI did:**
  - created the private github.com docs repository and pushed the site, so Mintlify could deploy it at calendar-effects.mintlify.app, and checked its pages, `llms.txt` and MCP server;
  - added the MCP server to Claude Code for this repository;
  - fixed and installed the docs git hooks, and tested them on a real commit;
  - moved my old annotated files out of the repository;
  - checked the staged Hugging Face folders for prices and personal details, uploaded the dataset, the model and the page, and checked each live;
  - explained why the project computes CARs both by streaming and in batch.
- **I did:**
  - chose to publish the docs site first;
  - connected Mintlify to the repository and signed in to Hugging Face myself;
  - approved the hooks and asked to move the old files out;
  - asked to publish to Hugging Face.

## 2026-11-25 (final pass: decisions, clean run, hosted dashboard, organisations, results)
- **Tool:** Claude Code
- **AI did:**
  - Recorded my decisions on 0001–0011, wrote 0012–0014, set the contracts to AGREED, and rewrote AGENTS rule 6 and the CLAUDE.md rollback rule as I asked.
  - Ran the whole pipeline from a clean commit with late data (all checks pass), and re-ran the SFU cluster test at 38 retailers.
  - Rebuilt the dashboard as one Streamlit app for laptops and hosting, with a live feed the job publishes (`--publish-live`). It checked every view headless and in a browser.
  - Moved the docs repo, the dataset, the model and the Space into the team's GitHub and Hugging Face organisations, and created the dashboard repo there.
  - Switched the licence to CC BY-NC 4.0, split the published tables by year like the model, and wrote the results pack, CITATION.cff, Anushiya's log template and the AI-usage sync test.
- **I did:**
  - Made the decisions: agreed 0001–0011, chose public visibility and CC BY-NC 4.0, the free hosted Streamlit dashboard with both live and replay modes, and the push-to-main and rollback rules.
  - Created the `Calendar-Effects` (GitHub) and `calendar-effects` (Hugging Face) organisations and renamed the Hugging Face one, signed in to Hugging Face, and connected Mintlify.
  - Asked for the batch study and every leftover task to be finished, and noticed the misleading "train" split on Hugging Face.

## 2026-11-25 (live demo: cloud streamer, replay years, clearer labels)
- **Tool:** Claude Code
- **AI did:**
  - Made `--publish-live` opt-in again, and wrote `scripts/demo_live.sh`: the live demo in one command, with Java 21 set, `--resume` and a speed option.
  - Built the cloud streamer (decision 0015): a *Live stream* GitHub Actions workflow that starts, stops, resumes and restarts the demo on GitHub's servers, always publishing. On 2026-11-26 it switched the streamer to a project copy the commit hook pushes, so no github.sfu.ca token is needed, and removed the scheduled syncs.
  - Taught the job to stop when the replay runs out and to carry on a stopped run, with tests, and checked a stop-and-resume run end to end.
  - Added a year picker to the Replay view, with a warning for the model's training years.
  - Rewrote the model chart's labels and the "no scores yet" message, and rebuilt the full stream and the recording (results unchanged).
- **I did:**
  - Asked for opt-in publishing, a pinned demo command, a stream on its own server that we can pause and restart, and a replay year picker; chose the copy route over a github.sfu.ca token.
  - Spotted the confusing "big move" chart labels and the "no model scores" message.

## 2026-12-05 (video, dashboard filter, public copy)
- **Tool:** Claude Code
- **AI did:**
  - Reviewed the project against the course's project pages, wrote my voiceover script and recording notes, and built a phone teleprompter page with a timer and cue cards.
  - Reviewed all five video parts (length, loudness, local transcripts) and rebuilt Sanchi's 720p clip from the deck's PDF at 4K.
  - Edited and rendered the final video with ffmpeg: crops, pause trims, even loudness, dissolves, a speed-up to exactly 9:59, and burned-in captions it proofread. It found and fixed an audio drift at the joins.
  - Changed the dashboard so "Retailer to follow" filters the whole page, with tests, and checked it on the hosted app.
  - Set up the public github.com copy of the code without prices or history (decision 0016), and fixed the docs site after Areej's web edit.
- **I did:**
  - Recorded my two clips and exported the deck as a PDF.
  - Spotted that Walmart was missing from the event table and that important demo content had been cut, and had it restored.
  - Decided:
    - the whole-page retailer filter;
    - that nothing important is cut, with an exact speed for 9:59;
    - 4K, uploaded to Google Drive;
    - rebuilding Sanchi's clip;
    - the public copy.
  - Watched the final video, tried the dashboard filter on the hosted app, and looked at the public repository.

## 2026-12-06 (report fixes, video link)
- **Tool:** Claude Code
- **AI did:**
  - Pulled the team's handoffs, checked the report's AI usage section against everyone's logs, and drafted the handoff instructions I sent the team.
  - Rewrote three AI cards on page 5 and the provenance line on page 1 by editing the PDF directly; checked that pages 2–4 are pixel-identical, that page 1's links still work, and that the new text copies cleanly.
  - Traced every number in the report to its source.
  - Checked that the OneDrive link opens without signing in, added it to the README, and wrote this handoff.
- **I did:**
  - Collected the team's handoffs, and chose to fix the report myself instead of waiting for Anushiya.
  - Questioned whether the "Every number is from docs/results/README.md" line was true, and approved the new wording.
  - Uploaded the final video to OneDrive and shared the link.

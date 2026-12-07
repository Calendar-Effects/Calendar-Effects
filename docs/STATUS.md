# Team status

Each person edits **only their own section**, which keeps merge conflicts away. `/handoff` updates it for you. Every Claude Code session shows this file at startup.

**Current phase:** report and video (Nov 23 to the Dec 8 target; deadline Dec 11). The code is complete; every command is in `docs/running.md`. Sections follow the name-based split in `AGENTS.md`; old role letters in brackets.

## Anushiya (was A)
- **Now:** Final report done: 5 pages, every required section, restyled like the deck with six charts, numbers from `docs/results/README.md`, and an AI Usage Report with one card per member from `docs/ai-usage/` (`docs/handoffs/2026-12-06-anushiya-final-report.md`). Earlier: the event-calendar expander (`common.contracts.expand_events`), the ticker list, the spike-rule check and `run_everything.sh`.
- **Next:** nothing left on my side; waiting for the `final` tag and submission.
- **Blocked on:** nothing. Team: a last read of the report PDF; Sanchi, check your AI-usage card.
- **Updated:** 2026-12-06

## Sanchi (was B)
- **Now:** All my tasks done. Pageviews ETL, `clean/master.parquet`, Kafka topic script and `replay_master.py`; late-data test (#7) passed on the cluster (600 of 600 windows match). Proposed the prediction-model and dashboard extension, wrote the report's first draft, drafted the final report with Anushiya and did its final read, and recorded the video's opening (introduction, research questions, event-study method). AI-usage log complete (`docs/handoffs/2026-12-06-sanchi-final-handoff.md`).
- **Next:** nothing; ready for submission.
- **Blocked on:** nothing.
- **Updated:** 2026-12-06

## Mahad (was C)
- **Now:** All done. The final video (9:58.9, 4K, captions burned in) is on OneDrive, linked under "For markers" in the README and openable without signing in. The report in `Final submission/` has the updated AI cards and a corrected provenance line (`docs/handoffs/2026-12-06-mahad-video-link-and-report-fixes.md`). Code complete; decisions 0001–0016 agreed; public copy at https://github.com/Calendar-Effects/Calendar-Effects (decision 0016).
- **Next:** tag `final` on this commit and submit the report and the video link on CourSys.
- **Blocked on:** nothing. A licence for the public copy is still open (optional).
- **Updated:** 2026-12-06

## Areej (was D)
- **Now:** Batch event study (#2), answer key (#8) and charts (#10) done, results reviewed after the study grew to 38 retailers (2,280 of 2,280 events match the stream). Prepared the planning document (for the report and presentation) and explained slides 11 to 15 of the video presentation (`docs/handoffs/2026-12-06-areej-planning-and-presentation.md`).
- **Next:** Nothing left on my side; waiting for the `final` tag and submission.
- **Blocked on:** nothing.
- **Updated:** 2026-12-06

## Phase 0 checklist
- [x] Proposal submitted
- [x] CourSys group created
- [x] Repo created; instructor and TAs added as collaborators
- [x] Branch and commit convention agreed (AGENTS.md rule 6, 2026-11-25)
- [x] `docs/data-contracts.md` set to AGREED (2026-11-25)
- [x] Course Kafka topic and access confirmed (`calendar-effects-master`, used by #3 and #7)
- [x] Everyone can run `spark-submit` on the cluster
- [x] Team roster filled in AGENTS.md
- [x] Repo renamed to `Calendar-Effects` on github.sfu.ca (decision 0002)
- [x] In-scope events agreed in `config/event_types.csv` (decision 0003)

## Phase milestones
- [x] Phase 1 (Nov 3): one ticker and one event end to end
- [x] Phase 2 (Nov 10): streaming output and batch CAR for all tickers; GDELT left out (decision 0012)
- [x] Phase 3 (Nov 17): streaming vs batch comparison (report sections: see Final)
- [ ] Final: tag `final`, report and video submitted (target Dec 8, deadline Dec 11)

# Team status

Each person edits **only their own section**, which keeps merge conflicts away. `/handoff` updates it for you. Every Claude Code session shows this file at startup.

**Current phase:** report and video (Nov 23 to the Dec 8 target; deadline Dec 11). The code is complete; every command is in `docs/running.md`. Sections follow the name-based split in `AGENTS.md`; old role letters in brackets.

## Anushiya (was A)
- **Now:**
- **Next:** Phase 1 price download and event calendar
- **Blocked on:**
- **Updated:**

## Sanchi (was B)
- **Now:** Late-data test (#7) done on the cluster: 527 of 27,654 messages (1.9%) sent 3 trading days late, and the stream still matches the direct computation and Areej's answer key in 600 of 600 windows (`docs/handoffs/2026-11-18-sanchi-late-data-test.md`). Pageviews ETL, `clean/master.parquet`, Kafka topic script and `replay_master.py` done earlier.
- **Next:** review my files under decision 0005; report results section (Nov 23 onward); video walkthrough for Mahad by Nov 28.
- **Blocked on:** nothing.
- **Updated:** 2026-11-18

## Mahad (was C)
- **Now:** Code complete and published. 38 retailers (98,046 stock-days); the stream matches the direct computation and the batch answer key on all 2,280 windows, locally and on the SFU cluster; the Spark MLlib big-move model scores live (ROC-AUC 0.69 on 2024–2025). One Streamlit dashboard, on a laptop and hosted at https://calendar-effects.streamlit.app, with Replay (any years), Event history & forecast and a live feed; live runs from a laptop (`scripts/demo_live.sh`) or from GitHub's servers (the cloud streamer, decision 0015). Docs site https://calendar-effects.mintlify.app with a *Run it* page (`docs/running.md`); dataset, model and Space in the `calendar-effects` Hugging Face organisation; results pack in `docs/results/`. Decisions 0001–0015 agreed.
- **Next:** the demo video with the hosted dashboard and the cloud streamer; tag `final` when the report and video are submitted.
- **Blocked on:** nothing. Teammates: run `scripts/install_git_hooks.sh` once and `gh auth login`; Sanchi and Areej, accept the GitHub organisation invitations; everyone, join the Hugging Face organisation.
- **Updated:** 2026-11-26

## Areej (was D)
- **Now:** Batch event study (#2) and answer key (#8) done: `python3 src/eventstudy/car.py` writes `data/results/batch_event_car.parquet` (contract `batch_event_car`, same columns as `stream_event_car`); its 600 CARs match the streaming logic to ~1e-15. `python3 src/eventstudy/stats.py` writes the significance and trend tables.
- **Charts (#10) done:** `python3 src/eventstudy/charts.py` writes five PNGs to `data/results/charts/` (CAR path, CAR by event, online vs store, over the years, attention vs returns).
- **Next:** confirm decision 0004's study settings; report intro and editing.
- **Blocked on:**
- **Updated:** 2026-11-17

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

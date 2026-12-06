# 2026-12-05 · Mahad · Final video, whole-page retailer filter, public copy of the code (`main`)

- **Done:**
  - **The final video** (not in the repo): `project/video/Calendar Effects - final.mp4`, 9:58.9, 4K at 30 fps, captions burned in, for Google Drive. The captions are also in `Calendar Effects - final.srt` next to it.
    - Edited with ffmpeg instead of Shotcut:
      - each clip cropped to the slide;
      - long pauses trimmed to 0.3 s, using each speaker's own silence level so quiet voices aren't cut;
      - everyone at the same loudness (−18 LUFS);
      - 0.5 s dissolves between speakers, and a plain cut between my two clips;
      - sped up 1.18242× (pitch kept) to land at 9:59.
    - Sound matches the picture within 5–10 ms for every speaker, after fixing a drift at the joins caused by millisecond timestamps.
    - **Sanchi's clip rebuilt at 4K** from the deck's PDF, with her bubble and audio taken from her 720p recording. The slides are now sharp.
    - **Captions** transcribed on my Mac with Shotcut's speech model, about 20 errors fixed by hand (for example "Hugging Face", "Mintlify", "Areej's batch study").
    - **Nothing important cut:** my demo keeps Event history, About, the Hugging Face pages, the docs site and the hand-over to Areej. Only my final "Thank you" is out.
  - **Dashboard:** "Retailer to follow" now narrows the whole stream view to that retailer (`657d031`, `06f1c3f`; `src/dashboard/app.py`, `tests/test_dashboard.py`):
    - today's alerts show its alert, or why it had none;
    - the watchlist shows its rank among all retailers;
    - the counts, event windows and alerts chart count only it.

    The run's progress counters stay whole-run. The hosted app is updated.
  - **Public copy of the code:** https://github.com/Calendar-Effects/Calendar-Effects (decision 0016, `1078635`).
    - `scripts/sync_public_repo.sh` copies every committed file except `clean/prices.parquet` and `clean/master.parquet` (Yahoo's prices).
    - Each sync is one commit by a neutral team name, so no email address from our history appears there.
    - The git hooks run it after each commit and pull on `main`.
    - A test in `tests/test_hosting.py` checks the copy has no price columns.
    - New setting: `common.settings.PUBLIC_REPO`.
  - **Fix:** Areej's Nov 28 AI-log entry was added on the GitHub website, so the docs site was out of date and `main` failed a test. Rebuilt in `05e6443`.
- **Decisions:** 0016, a public read-only copy of the code on github.com, without prices or history.
- **Contracts:** no change.
- **Next:** upload the video to Google Drive and submit the link with the report; add the video link to the README; tag `final` when the report and video are submitted.
- **Blocked on / needs from others:**
  - **Everyone:** watch your own part of the final video and check your captions.
  - **Everyone:** after `/sync`, run `scripts/install_git_hooks.sh` once, so your commits keep the public copy current.
  - **Team:** choose a licence for the public copy (none yet, which means all rights reserved). With the public copy, the "Code" link on the last slide is now correct.
  - **Sanchi:** review and merge, or delete, the branch `sanchi/ai-usage-i-did`.
  - **If you used other AI tools** (ChatGPT, Copilot, Gemini…), name them in your `docs/ai-usage/` log.
  - **AI logs:** edit them locally and run `python3 scripts/build_docs.py` before committing, not on the website.

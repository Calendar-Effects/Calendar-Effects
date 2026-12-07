# 2026-12-06 · Mahad · Video link in the README, last report fixes (`main`)

- **Done:**
  - **The video is on OneDrive** (SFU), not Google Drive as planned. The link opens without signing in, and is now the first item under "For markers" in `README.md`.
  - **Report** (not in the repo): `project/Final submission/Calendar Effects Final Report (CMPT 732).pdf`, still 5 pages.
    - **Page 5, AI usage:** the cards of Sanchi, Anushiya and Areej now match today's entries in `docs/ai-usage/`. Sanchi's adds:
      - proposing the big-move model and dashboard;
      - the report's first draft and the final one with Anushiya;
      - the video's opening.

      Anushiya's adds the report revision, and Areej's the planning document and slides 11–15. The cards below are 22.5 pt taller, so the rest of the page moved down; it still ends inside the margin.
    - **Page 1:** "Every number is from `docs/results/README.md`, full run at commit d690489" is now "Results are from the full run at commit d690489 (`docs/results/`)". Some numbers in the report come from elsewhere, all checked:
      - Walmart's +6.2% and z = 1.70: the batch study's output;
      - 60 occurrences: the batch study's output;
      - the cluster run's 251 micro-batches: my Nov 25 handoff;
      - settings such as the 28-day baseline: `common.study`.
    - Pages 2–4 are unchanged, pixel for pixel, and the links on page 1 still work.
    - I edited the PDF directly, because Anushiya's build script is not on my machine. The previous version is kept in `project/unused/`.
  - Pulled everyone's 2026-12-06 handoffs. Sanchi merged PR #1, so her AI log is complete, and all branches are merged.
- **Decisions:** none.
- **Contracts:** no change.
- **Next:** tag `final` on this commit and push the tag; submit the report PDF and the video link on CourSys; check that the instructor and TAs are still collaborators on github.sfu.ca and that the CourSys group has all four of us.
- **Blocked on / needs from others:**
  - **Anushiya:** if you rebuild the report from your source, carry over the new page-5 card text and the page-1 line (both are in the PDF in `Final submission/`).
  - **Everyone:** a last look at the report PDF before we submit.
  - **Team (optional):** a licence for the public copy is still open.

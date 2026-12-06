---
name: sync
description: Pull teammates' latest work and brief me on what changed. Use at the start of a work session, or when I say "sync", "catch me up" or "what did the team do".
---

Bring my checkout up to date and tell me what matters for my role.

1. Run `git status --short`. If I have uncommitted changes, tell me and ask whether to commit them, stash them, or skip the pull.
2. Run `git pull --rebase`. If it conflicts, stop. Show the conflicting files, explain the conflict in plain words, and don't resolve it without asking me.
3. List what arrived: `git log --oneline ORIG_HEAD..HEAD` (if the pull brought commits) and the files those commits touched.
4. Read `docs/STATUS.md`, the newest notes in `docs/handoffs/`, and any decision record or `docs/data-contracts.md` change that arrived.
5. Brief me in 5–8 short lines:
   - what teammates finished
   - **any change to data contracts or decisions (flag these first)**
   - anything someone is blocked on that involves my role
   - my next task, according to `docs/WORKPLAN.md` and my section of `docs/STATUS.md`

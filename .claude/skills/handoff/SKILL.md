---
name: handoff
description: End-of-session handoff. Writes a handoff note, updates my section of docs/STATUS.md, logs AI usage, then commits those docs and asks before pushing. Use when I say "handoff", "wrap up" or "I'm done for today".
argument-hint: "[one-line summary]"
disable-model-invocation: true
---

Wrap up this work session so the team (and their AI assistants) can pick up where I left off. Keep everything short, because teammates skim.

1. **Name.** Work out who I am by matching `git config user.name` against the roster in `AGENTS.md`, and use my first name in lowercase (`mahad`, `sanchi`, `anushiya`, `areej`) wherever `<name>` appears below. If that doesn't settle it, ask me once.
2. **Handoff note.** Write `docs/handoffs/<YYYY-MM-DD>-<name>-<slug>.md` (lowercase, hyphens, no spaces) in the format shown in `docs/handoffs/README.md`. It has five fields: Done (with file paths), Decisions, Contracts ("no change" or exactly what changed), Next, and Blocked on / needs from others. If I passed a summary, use it as the title: $ARGUMENTS
3. **Status.** Update **only my own section** of `docs/STATUS.md`: Now, Next, Blocked on, and Updated (today's date). Never edit other people's sections. Tick a checklist item only if it is truly done.
4. **Decisions.** If something was decided that affects others, create a decision record the same way the `/decision` skill does.
5. **AI usage.** Append an entry to `docs/ai-usage/<name>.md` (create it if missing), in the format in `docs/ai-usage/README.md`. Ask me what I checked or changed myself. Don't guess that part.
6. **Tests.** If any code or contract changed, run `python3 -m pytest -q` and report the result. If tests fail, say so in the handoff note.
7. **Commit.** Stage only the new handoff note, `docs/STATUS.md`, my AI-usage file, any new decision record, and other files I explicitly confirm. Commit with the message `docs(<name>): handoff <YYYY-MM-DD> - <summary>`.
8. **Share.** Ask me before running `git pull --rebase` and then `git push`. If the pull conflicts on `docs/STATUS.md`, keep every person's own section from both sides and show me the result before continuing.

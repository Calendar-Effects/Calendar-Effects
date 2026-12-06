# 0002. Project name: Calendar Effects

- **Date:** 2026-10-26
- **Status:** Agreed 2026-11-25 (proposed by Mahad)
- **Agreed by:** Mahad (2026-11-25), for the team

## Context
The working title "Streaming Event-Study Engine" describes the machinery rather than the question. It also clashed with a plan to cover more than shopping days (decision 0003).

## Decision
- **Project name:** **Calendar Effects**, with the subtitle **"How holidays and shopping events move retail stocks, in real time."** "Calendar effects" is the finance term for price patterns tied to dates on the calendar, which is exactly what we measure.
- **Repo:** rename `BD-Project` to `calendar-effects` on github.sfu.ca.

## Alternatives considered
Hype or Price?, Clicks & Ticks, Calendar Alpha, Red Letter Days, Peak Season, Holiday Pulse.

## Consequences
1. **The repo owner (aba395)** renames the repository on github.sfu.ca (repository Settings → Repository name → `calendar-effects`). GitHub redirects the old address, but everyone should update their remote anyway.
2. **Everyone** runs, inside their clone:
   ```bash
   git remote set-url origin git@github.sfu.ca:aba395/calendar-effects.git
   git remote -v   # check
   ```
   Renaming your local folder is optional (close editors and Claude Code first): `mv BD-Project calendar-effects`.
3. **CourSys:** if the group's CourSys entry stores the repo URL, update it.
4. The README, AGENTS.md and work plan already use the new name.

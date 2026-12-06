# 0001. The repo is the shared memory for everyone's AI assistant

- **Date:** 2026-10-26
- **Status:** Agreed 2026-11-25 (proposed by Mahad)
- **Agreed by:** Mahad (2026-11-25), for the team

## Context
All four of us use AI assistants (Claude, and possibly others), and each one starts every session knowing nothing about the project. A Claude-hosted copy of the work plan was tried, but teammates outside the owner's Claude organization can't use Claude inside it. We need one place every assistant can read, and that place has to stay current without much effort.

## Decision
The git repo is the single source of truth:

- `AGENTS.md` is the project brief for any AI tool, and `CLAUDE.md` adds Claude-Code-specific notes.
- `docs/` holds the work plan, data contracts, status, handoff notes, decisions and AI-usage logs.
- `.claude/` holds shared Claude Code settings: a session-start briefing hook, path-scoped rules, the `/sync`, `/handoff` and `/decision` skills, and a `contract-checker` subagent with committed memory.
- `tests/test_contracts.py` keeps the written contracts and the code schemas identical.

Live status is edited by each person in their own section of `docs/STATUS.md` and synced with `/handoff` and `/sync`. Either command commits, pulls and pushes in one step.

## Alternatives considered
- **A Claude-hosted document:** teammates outside the owner's organization can't ask Claude in it.
- **Google Docs or Notion:** it would need everyone's assistant connected to it, and it drifts from the code.
- **GitHub Issues on github.sfu.ca for live tasks:** this needs no commits and is a good optional addition (with `gh auth login --hostname github.sfu.ca`), but the plan and contracts stay in the repo.

## Consequences
- Run `/sync` when you start and `/handoff` when you stop.
- Schema changes need both files edited, plus a decision record.
- Personal AI preferences go in `CLAUDE.local.md` (gitignored), never in shared files.

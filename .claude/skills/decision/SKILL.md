---
name: decision
description: Record a settled team decision as a numbered file in docs/decisions/. Use when we settle a design question such as a schema, window length, return definition, tool choice or scope cut.
argument-hint: "[short title]"
---

Record this decision: $ARGUMENTS

1. Find the next number: the highest `NNNN` in `docs/decisions/`, plus one.
2. Create `docs/decisions/NNNN-<slug>.md` using the template in `docs/decisions/README.md`.
3. Fill in Context, Decision, Alternatives considered and Consequences from our conversation. Ask me for anything missing, especially who agreed and whether the status is Proposed or Agreed.
4. If the decision changes a data contract, update `docs/data-contracts.md` and `src/common/contracts.py` together, then run `python3 -m pytest -q tests/test_contracts.py`.
5. Show me the file. Don't commit unless I ask; `/handoff` will pick it up.

---
name: running-tests
description: Which Python runs the tests on Mahad's laptop — the global python3 has no pytest; the repo's .venv does
metadata:
  type: reference
---

On Mahad's laptop, `python3` resolves to `~/.venvs/global/bin/python3`, which has no pytest. Run `.venv/bin/python3 -m pytest -q` from the repo root (the repo's `.venv` has pytest, pyarrow and the editable `src/` install). Scripts also run from any folder with that interpreter.

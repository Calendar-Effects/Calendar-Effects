"""The documentation site (docs-site/, decision 0011) must cover every file and be up to date.

If a test here fails: for a new file, add it to a chapter in docs-site/reading_order.json;
then run python3 scripts/build_docs.py and stage docs-site/ with your change.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("build_docs", ROOT / "scripts" / "build_docs.py")
build_docs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_docs)


def test_every_file_has_a_place_in_the_tour():
    problems = build_docs.coverage_problems(build_docs.load_order(), build_docs.tracked_files())
    assert not problems, "\n".join(problems)


def test_the_site_is_up_to_date():
    behind = build_docs.stale(build_docs.build())
    assert not behind, "Run python3 scripts/build_docs.py and stage docs-site/. Out of date:\n" + "\n".join(behind)


def test_text_is_escaped_for_mdx_but_code_is_left_alone():
    assert build_docs.mdx("a {b} <c> `{d} <e>`") == "a \\{b\\} &lt;c> `{d} <e>`"
    fenced = "```python\nx = {1: '<a>'}\n```"
    assert build_docs.mdx(fenced) == fenced


def test_commands_indented_in_a_docstring_become_a_code_block():
    out = build_docs.docstring_markdown("Run it:\n    python3 x.py --once\nThen look.")
    assert "```bash\npython3 x.py --once\n```" in out


def test_every_file_gets_a_stable_page_name():
    assert build_docs.page_of("src/common/study.py") == "reference/src/common/study"
    assert build_docs.page_of("src/common/__init__.py") == "reference/src/common/init"
    assert build_docs.page_of(".claude/hooks/session-brief.sh") == "reference/claude/hooks/session-brief-sh"
    assert build_docs.page_of("config/retailers.csv") == "reference/config/retailers-csv"

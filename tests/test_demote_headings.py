"""Tests for demoting body headings below the page title."""

from bs4 import BeautifulSoup

from foliate.markdown_utils import render_markdown, render_markdown_with_toc


def _levels(source: str) -> list[str]:
    soup = BeautifulSoup(render_markdown(source), "html.parser")
    return [h.name for h in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])]


def test_h2_start_is_unchanged():
    assert _levels("## A\n\n### B\n\n## C") == ["h2", "h3", "h2"]


def test_h1_start_shifts_every_heading():
    assert _levels("# A\n\n## B\n\n### C\n\n# D") == ["h2", "h3", "h4", "h2"]


def test_late_h1_shifts_earlier_headings_too():
    assert _levels("## A\n\n# B") == ["h3", "h2"]


def test_setext_h1_is_demoted():
    assert _levels("Title\n=====\n\nSub\n---") == ["h2", "h3"]


def test_h6_stays_h6():
    assert _levels("# A\n\n###### F") == ["h2", "h6"]


def test_hash_in_code_block_is_not_a_heading():
    assert _levels("```\n# not a heading\n```\n\n## Real") == ["h2"]


def test_toc_uses_demoted_levels():
    html, toc = render_markdown_with_toc("# A\n\n## B")
    soup = BeautifulSoup(html, "html.parser")
    assert soup.find("h2", id="a") is not None
    assert soup.find("h3", id="b") is not None
    assert "A" in toc and "B" in toc

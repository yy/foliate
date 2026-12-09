"""Markdown extension that keeps body headings below the page title.

The page template renders the title as the page's only ``<h1>``, so body
headings should start at ``##``. When a page body uses ``#`` (or a setext
``===`` heading) anyway, every heading on that page moves down one level,
keeping the page's outline intact. ``h6`` stays ``h6``. Pages that already
start at ``##`` are unchanged.
"""

from markdown import Extension
from markdown.treeprocessors import Treeprocessor

_DEMOTED = {f"h{level}": f"h{min(level + 1, 6)}" for level in range(1, 7)}


class DemoteHeadingsTreeprocessor(Treeprocessor):
    """Shift all headings down one level when the body contains an ``h1``."""

    def run(self, root) -> None:
        if root.find(".//h1") is None:
            return
        for element in root.iter():
            new_tag = _DEMOTED.get(element.tag)
            if new_tag:
                element.tag = new_tag


class DemoteHeadingsExtension(Extension):
    """Register the heading demotion tree processor."""

    def extendMarkdown(self, md) -> None:
        # After attr_list (8), before toc (5), so heading ids and the table
        # of contents use the demoted levels.
        md.treeprocessors.register(
            DemoteHeadingsTreeprocessor(md), "foliate_demote_headings", 6
        )


def makeExtension(**kwargs) -> DemoteHeadingsExtension:  # noqa: N802
    """Entry point for python-markdown extension loading."""
    return DemoteHeadingsExtension(**kwargs)

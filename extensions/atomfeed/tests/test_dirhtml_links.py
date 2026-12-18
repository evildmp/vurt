"""Test that atom.xml links match the active HTML builder (e.g. dirhtml vs html)."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

from sphinx.application import Sphinx

ATOM_NS = "http://www.w3.org/2005/Atom"


def test_dirhtml_feed_links_have_no_html_suffix(tmp_path: Path):
    srcdir = tmp_path / "src"
    outdir = tmp_path / "out"
    doctreedir = tmp_path / "doctrees"
    (srcdir / "articles").mkdir(parents=True)

    (srcdir / "conf.py").write_text(
        'project = "Test"\n'
        'author = "Test Author"\n'
        'extensions = ["extensions.atomfeed"]\n'
        'atom_feed_base_url = "https://vurt.org"\n'
        'atom_feed_source = "articles/index"\n'
        'atom_feed_author = author\n',
        encoding="utf-8",
    )
    (srcdir / "index.rst").write_text(
        "Home\n====\n\n.. toctree::\n\n   articles/index\n",
        encoding="utf-8",
    )
    (srcdir / "articles" / "index.rst").write_text(
        "Articles\n========\n\n.. toctree::\n\n   post\n",
        encoding="utf-8",
    )
    (srcdir / "articles" / "post.rst").write_text(
        "Post\n====\n\n"
        ".. news-item:: Post\n"
        "   :date: 2026-12-18\n\n"
        "   Summary.\n",
        encoding="utf-8",
    )

    app = Sphinx(
        srcdir=str(srcdir),
        confdir=str(srcdir),
        outdir=str(outdir),
        doctreedir=str(doctreedir),
        buildername="dirhtml",
        warningiserror=False,
    )
    app.build()

    tree = ET.parse(outdir / "atom.xml")
    root = tree.getroot()

    alt_link = root.find(f"{{{ATOM_NS}}}link[@rel='alternate']").get("href")
    assert alt_link == "https://vurt.org/articles/"

    entry_link = root.find(f"{{{ATOM_NS}}}entry/{{{ATOM_NS}}}link").get("href")
    assert entry_link == "https://vurt.org/articles/post/"

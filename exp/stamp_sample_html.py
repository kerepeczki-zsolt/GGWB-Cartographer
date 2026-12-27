#!/usr/bin/env python3
"""Insert a version stamp into eye-check sample-pack HTML.

Usage:
    python3 exp/stamp_sample_html.py <file.html> <release> <commit> <model>

Idempotent: an existing stamp block is replaced, never duplicated.
Unstamped sample cards are not citable (audit 2026-12-27).
"""
import datetime
import re
import sys

BEGIN = "<!-- ggwb-version-stamp -->"
END = "<!-- /ggwb-version-stamp -->"


def stamp(html, release, commit, model, date=None):
    date = date or datetime.date.today().isoformat()
    block = (
        f"{BEGIN}\n"
        f'<p class="version-stamp">Release: {release} | '
        f"Source commit: {commit} | Model: {model} | "
        f"Stamped: {date}</p>\n"
        f"{END}"
    )
    pattern = re.compile(re.escape(BEGIN) + ".*?" + re.escape(END), re.S)
    if pattern.search(html):
        return pattern.sub(block, html, count=1)
    if "<body>" in html:
        return html.replace("<body>", "<body>\n" + block, 1)
    return block + "\n" + html


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        raise SystemExit(2)
    path, release, commit, model = sys.argv[1:5]
    with open(path, encoding="utf-8") as fh:
        html = fh.read()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(stamp(html, release, commit, model))
    print("stamped", path)

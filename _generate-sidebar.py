#!/usr/bin/env python3
"""Regenerate _Sidebar.md so it mirrors the wiki repo's directory layout.

Run from anywhere:  python3 _generate-sidebar.py

Only markdown pages are listed. PDFs, SVGs, images and .txt live in the repo
but are not wiki pages -- the wiki UI cannot render them, so they are left out
and folders holding nothing else drop out of the tree with them.

The nesting here is presentational. GitHub flattens wiki pages: one stored at
"Instruments/Upgrade Plan/README.md" is served at /wiki/README, with no
directory in the URL, so links use the basename alone.
"""

import subprocess
import urllib.parse
from pathlib import Path, PurePosixPath

OWNER = "hishma"
REPO = "svpacificloon"

WIKI = f"https://github.com/{OWNER}/{REPO}/wiki"

ROOT = Path(__file__).resolve().parent
SIDEBAR = ROOT / "_Sidebar.md"

# Files that are plumbing, not content.
SKIP = {"_Sidebar.md", "_Footer.md", "_Header.md", "Home.md", ".gitignore",
        "_generate-sidebar.py"}

PAGE_SUFFIXES = {".md", ".markdown", ".rdoc", ".asciidoc", ".textile"}


def tracked_pages():
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"],
                         capture_output=True, text=True, check=True).stdout
    for name in out.split("\0"):
        path = PurePosixPath(name)
        if not name or name in SKIP:
            continue
        if any(part.startswith(".") for part in path.parts):
            continue
        if path.suffix.lower() not in PAGE_SUFFIXES:
            continue
        yield path


def link(path: PurePosixPath) -> str:
    """A markdown link to the flattened wiki page for this file."""
    slug = urllib.parse.quote(path.stem.replace(" ", "-"))
    return f"[{path.stem}]({WIKI}/{slug})"


def render(node, depth=0, lines=None):
    """Walk the nested dict, directories first, into an indented list."""
    lines = [] if lines is None else lines
    pad = "  " * depth
    dirs = {k: v for k, v in node.items() if isinstance(v, dict)}
    files = {k: v for k, v in node.items() if not isinstance(v, dict)}
    for name in sorted(dirs, key=str.lower):
        lines.append(f"{pad}- **{name}**")
        render(dirs[name], depth + 1, lines)
    for name in sorted(files, key=str.lower):
        lines.append(f"{pad}- {link(files[name])}")
    return lines


def main():
    root: dict = {}
    for path in tracked_pages():
        node = root
        for part in path.parts[:-1]:
            node = node.setdefault(part, {})
        node[path.name] = path

    body = "\n".join([
        f"### [Home]({WIKI}/Home)",
        "",
        *render(root),
        "",
    ])
    SIDEBAR.write_text(body)
    print(f"wrote {SIDEBAR.relative_to(ROOT)} ({len(body.splitlines())} lines)")


if __name__ == "__main__":
    main()

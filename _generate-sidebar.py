#!/usr/bin/env python3
"""Regenerate _Sidebar.md so it mirrors the wiki repo's directory layout.

Run from anywhere:  python3 _generate-sidebar.py

Two kinds of links come out of this, because GitHub treats the two kinds of
files in a wiki repo very differently:

  *.md   These are wiki *pages*. GitHub flattens them -- a page stored at
         "Instruments/Upgrade Plan/README.md" is served at /wiki/README,
         with no directory in the URL. So page links use the basename only.

  other  PDFs, SVGs, images, .txt, .docx are not pages; the wiki UI will not
         render them. They are reachable only as raw blobs, and those URLs
         *do* keep the full directory path.
"""

import subprocess
import urllib.parse
from pathlib import Path, PurePosixPath

OWNER = "hishma"
REPO = "svpacificloon"

WIKI = f"https://github.com/{OWNER}/{REPO}/wiki"
RAW = f"https://raw.githubusercontent.com/wiki/{OWNER}/{REPO}"

ROOT = Path(__file__).resolve().parent
SIDEBAR = ROOT / "_Sidebar.md"

# Files that are plumbing, not content.
SKIP = {"_Sidebar.md", "_Footer.md", "_Header.md", "Home.md", ".gitignore",
        "_generate-sidebar.py"}

PAGE_SUFFIXES = {".md", ".markdown", ".rdoc", ".asciidoc", ".textile"}


def tracked_files():
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"],
                         capture_output=True, text=True, check=True).stdout
    for name in out.split("\0"):
        path = PurePosixPath(name)
        if not name or name in SKIP:
            continue
        if any(part.startswith(".") for part in path.parts):
            continue
        yield path


def link(path: PurePosixPath) -> str:
    """A markdown link for one file, keyed off whether it is a wiki page."""
    label = path.stem
    if path.suffix.lower() in PAGE_SUFFIXES:
        slug = urllib.parse.quote(path.stem.replace(" ", "-"))
        return f"[{label}]({WIKI}/{slug})"
    href = "/".join(urllib.parse.quote(part) for part in path.parts)
    return f"[{label}]({RAW}/{href}) `{path.suffix.lstrip('.')}`"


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
    for path in tracked_files():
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

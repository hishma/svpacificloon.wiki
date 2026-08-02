#!/usr/bin/env python3
"""Check every cross-reference between the pages of a GitHub wiki repo.

    python3 check_links.py [--repo PATH]

Reports, for each page: links to pages or raw assets that do not exist, links
to a heading anchor the target page does not have, relative links (which break,
because GitHub serves pages from a flat URL regardless of folder), and pages
named in prose as `Some Page.md` but never actually linked.

That last one is the common rot: a rename rewrites URLs but leaves inline-code
mentions pointing at a filename that no longer exists, and a reader cannot
click them either way.

Plumbing files are skipped -- CLAUDE.md deliberately names files as code.
Exit status is 1 when anything is found.
"""

import argparse
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

PAGE_SUFFIXES = {".md", ".markdown"}
SKIP = {"CLAUDE.md", "_Sidebar.md", "_Footer.md", "_Header.md"}

LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
CODE_MD = re.compile(r"`([^`]+\.md)`")
HEADING = re.compile(r"^#+\s+(.*)$", re.M)


def anchor(text):
    """Approximate GitHub's heading -> anchor slug."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links keep their text
    text = re.sub(r"[^\w\s-]", "", text.strip().lower())
    # GitHub converts each space individually, so a spaced em dash leaves "--".
    return re.sub(r"\s", "-", text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".", help="path inside the wiki repo")
    args = ap.parse_args()

    found = subprocess.run(["git", "-C", args.repo, "rev-parse",
                            "--show-toplevel"], capture_output=True, text=True)
    if found.returncode:
        sys.exit(f"not a git repository: {args.repo} (pass --repo <wiki repo>)")
    ROOT = Path(found.stdout.strip())

    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"],
                         capture_output=True, text=True, check=True).stdout
    files = [f for f in out.split("\0") if f]
    assets = set(files)
    pages = [f for f in files
             if Path(f).suffix.lower() in PAGE_SUFFIXES and f not in SKIP]

    slugs = {Path(p).stem.replace(" ", "-").lower() for p in pages}
    stems = {Path(p).stem.lower() for p in pages}
    anchors = {Path(p).stem.replace(" ", "-").lower():
               {anchor(h) for h in HEADING.findall((ROOT / p).read_text())}
               for p in pages}

    problems = []
    for page in pages:
        body = (ROOT / page).read_text()
        links = LINK.findall(body)

        for _, href in links:
            if href.startswith("#"):
                continue
            if "raw.githubusercontent.com/wiki/" in href:
                tail = href.split("raw.githubusercontent.com/wiki/", 1)[1]
                target = urllib.parse.unquote("/".join(tail.split("/")[2:]))
                if target not in assets:
                    problems.append((page, "dead asset link", href))
            elif "/wiki/" in href:
                slug, _, frag = urllib.parse.unquote(
                    href.rsplit("/wiki/", 1)[1]).partition("#")
                if slug.lower() not in slugs and slug != "Home":
                    problems.append((page, "dead page link", href))
                elif frag and frag.lower() not in anchors.get(slug.lower(), set()):
                    problems.append((page, "anchor not found", href))
            elif not href.startswith(("http://", "https://", "mailto:")):
                problems.append((page, "relative link (breaks in wiki)", href))

        linked = {urllib.parse.unquote(h.rsplit("/wiki/", 1)[1]).split("#")[0].lower()
                  for _, h in links
                  if "/wiki/" in h and "raw.githubusercontent" not in h}
        for mention in CODE_MD.findall(body):
            stem = Path(mention).stem
            if stem.lower() not in stems:
                problems.append((page, "names a file that does not exist", mention))
            elif stem.replace(" ", "-").lower() not in linked:
                problems.append((page, "named in prose, never linked", mention))

    for page, kind, detail in sorted(problems):
        print(f"{page}\n    {kind}: {detail}")
    if problems:
        print(f"\n{len(problems)} issue(s) across {len(pages)} pages")
        return 1
    print(f"all cross-references valid across {len(pages)} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())

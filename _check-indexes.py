#!/usr/bin/env python3
"""Audit or scaffold the per-folder index pages of a GitHub wiki repo.

    python3 folder_index.py                    # audit every folder
    python3 folder_index.py --scaffold "Notes" # print a starter index page
    python3 folder_index.py --repo PATH

Convention: each folder holds an index page named after the folder --
"Notes/Notes.md" indexes "Notes/". The sidebar generator turns that into the
folder's heading link, so a folder without one gets an unclickable heading.

This deliberately does NOT rewrite existing index pages. Their value is the
one-line description next to each entry, which no script can write. The audit
says what drifted; edit the prose by hand.

Exit status is 1 when any problem is found, so it can gate a commit.
"""

import argparse
import re
import subprocess
import sys
import urllib.parse
from pathlib import PurePosixPath

PAGE_SUFFIXES = {".md", ".markdown", ".rdoc", ".asciidoc", ".textile"}
SKIP = {"_Sidebar.md", "_Footer.md", "_Header.md", "Home.md", "CLAUDE.md",
        "README.md", ".gitignore", ".gitattributes"}

LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def git(*args, repo="."):
    return subprocess.run(["git", "-C", repo, *args],
                          capture_output=True, text=True, check=True).stdout


def slug(stem):
    return stem.replace(" ", "-").lower()


def tracked(root):
    for name in git("ls-files", "-z", repo=root).split("\0"):
        if not name or name in SKIP:
            continue
        path = PurePosixPath(name)
        if any(part.startswith(".") for part in path.parts):
            continue
        yield path


def index_for(folder, pages):
    """The page named after its folder, if present."""
    want = slug(PurePosixPath(folder).name)
    for path in pages:
        if str(path.parent) == folder and slug(path.stem) == want:
            return path
    return None


def audit(root):
    paths = list(tracked(root))
    pages = [p for p in paths if p.suffix.lower() in PAGE_SUFFIXES]
    known_slugs = {slug(p.stem) for p in pages}
    known_assets = {str(p) for p in paths}

    folders = sorted({str(p.parent) for p in paths if str(p.parent) != "."})
    problems = 0

    for folder in folders:
        index = index_for(folder, pages)
        name = PurePosixPath(folder).name
        if index is None:
            print(f"MISSING INDEX  {folder}/")
            print(f"    expected {folder}/{name}.md  "
                  f"(scaffold: --scaffold {name!r})\n")
            problems += 1
            continue

        text = (PurePosixPath(root) / index).__fspath__()
        with open(text) as fh:
            body = fh.read()

        linked, raw_linked = set(), set()
        for href in LINK.findall(body):
            # Raw blob URLs contain "/wiki/" too, so test them first.
            if "raw.githubusercontent.com/wiki/" in href:
                tail = href.split("raw.githubusercontent.com/wiki/", 1)[1]
                raw_linked.add("/".join(tail.split("/")[2:]))
            elif "/wiki/" in href:
                linked.add(href.rsplit("/wiki/", 1)[1].split("#")[0].lower())

        # Pages sitting directly in this folder, plus each subfolder's index.
        expected = {slug(p.stem): p for p in pages
                    if str(p.parent) == folder and p != index}
        for sub in folders:
            if str(PurePosixPath(sub).parent) == folder:
                sub_index = index_for(sub, pages)
                if sub_index is not None:
                    expected[slug(sub_index.stem)] = sub_index

        missing = {s: p for s, p in expected.items() if s not in linked}
        dead = {s for s in linked if s not in known_slugs}
        dead_raw = {r for r in raw_linked
                    if urllib.parse.unquote(r) not in known_assets}

        if missing or dead or dead_raw:
            print(f"{folder}/  ->  {index}")
            for s, p in sorted(missing.items()):
                print(f"    unlisted page   {p}")
            for s in sorted(dead):
                print(f"    dead page link  /wiki/{s}")
            for r in sorted(dead_raw):
                print(f"    dead asset link {r}")
            print()
            problems += 1

    if problems:
        print(f"{problems} folder(s) need attention")
    else:
        print(f"all {len(folders)} folder indexes are in sync")
    return problems


def wiki_base(root):
    url = git("remote", "get-url", "origin", repo=root).strip()
    m = re.search(r"[:/]([^/:]+)/([^/]+?)(?:\.wiki)?(?:\.git)?/?$", url)
    if not m:
        sys.exit(f"could not parse owner/repo from origin: {url}")
    return f"https://github.com/{m.group(1)}/{m.group(2)}/wiki"


def title_of(root, path):
    with open((PurePosixPath(root) / path).__fspath__()) as fh:
        for line in fh:
            if line.startswith("# "):
                return line[2:].strip()
    return path.stem


def scaffold(root, folder_name):
    """Print a starter index -- structure only; the prose is yours to write."""
    paths = list(tracked(root))
    pages = [p for p in paths if p.suffix.lower() in PAGE_SUFFIXES]
    folders = {str(p.parent) for p in paths}
    matches = [f for f in folders
               if PurePosixPath(f).name.lower() == folder_name.lower()]
    if not matches:
        sys.exit(f"no folder named {folder_name!r} in the repo")
    folder = matches[0]
    wiki = wiki_base(root)
    index = index_for(folder, pages)

    def entry(path):
        slug_ = path.stem.replace(" ", "-")
        return (f"- [**{title_of(root, path)}**]({wiki}/{slug_}) — "
                "<!-- what it covers -->")

    print(f"# {PurePosixPath(folder).name} — index\n")
    print("<!-- One sentence on what this folder is for. Say which page is "
          "authoritative, if any. -->\n")

    own = [p for p in pages if str(p.parent) == folder and p != index]
    for path in sorted(own, key=lambda p: p.stem.lower()):
        print(entry(path))

    subs = sorted(f for f in folders
                  if str(PurePosixPath(f).parent) == folder)
    if subs:
        print("\n## Subfolders\n")
        for sub in subs:
            sub_index = index_for(sub, pages)
            if sub_index is None:
                print(f"<!-- {sub}/ has no index page yet: "
                      f"--scaffold {PurePosixPath(sub).name!r} -->")
            else:
                print(entry(sub_index))

    assets = [p for p in paths
              if str(p.parent) == folder and p.suffix.lower() not in PAGE_SUFFIXES]
    if assets:
        print("\n<!-- Non-page files in this folder, if worth linking as raw "
              "blobs: " + ", ".join(sorted(p.name for p in assets)) + " -->")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scaffold", metavar="FOLDER",
                    help="print a starter index page for FOLDER")
    ap.add_argument("--repo", default=".", help="path inside the wiki repo")
    args = ap.parse_args()

    root = git("rev-parse", "--show-toplevel", repo=args.repo).strip()
    if args.scaffold:
        scaffold(root, args.scaffold)
        return
    sys.exit(1 if audit(root) else 0)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate a _Sidebar.md that mirrors a GitHub wiki repo's folder layout.

    python3 generate_sidebar.py [--assets] [--stdout] [--repo PATH]

GitHub flattens wiki pages: one stored at "Notes/Deep/Setup.md" is served at
/wiki/Setup, with no directory in the URL. So the nesting printed here is
presentational -- every page link uses the bare basename. That also means page
basenames must be unique repo-wide, and this script fails loudly if they are
not, because a collision silently makes two pages share one URL.

Non-markdown files (PDFs, images, SVGs, .txt) are not pages at all; the wiki
cannot render them. They are omitted unless --assets is passed, which links
them as raw blobs -- those URLs do keep the full directory path.
"""

import argparse
import re
import subprocess
import sys
import urllib.parse
from pathlib import PurePosixPath

PAGE_SUFFIXES = {".md", ".markdown", ".rdoc", ".asciidoc", ".textile", ".org",
                 ".creole", ".rest", ".pod"}

# Wiki plumbing and repo furniture -- present in the repo, not boat/page content.
SKIP = {"_Sidebar.md", "_Footer.md", "_Header.md", "Home.md",
        ".gitignore", ".gitattributes", "CLAUDE.md", "README.md",
        "_generate-sidebar.py", "generate_sidebar.py"}


def git(*args, repo="."):
    return subprocess.run(["git", "-C", repo, *args],
                          capture_output=True, text=True, check=True).stdout


def wiki_urls(repo):
    """Derive the wiki and raw base URLs from the origin remote."""
    url = git("remote", "get-url", "origin", repo=repo).strip()
    m = re.search(r"[:/]([^/:]+)/([^/]+?)(?:\.wiki)?(?:\.git)?/?$", url)
    if not m:
        sys.exit(f"could not parse owner/repo from origin: {url}")
    owner, name = m.group(1), m.group(2)
    return (f"https://github.com/{owner}/{name}/wiki",
            f"https://raw.githubusercontent.com/wiki/{owner}/{name}")


def tracked(repo, include_assets):
    for name in git("ls-files", "-z", repo=repo).split("\0"):
        if not name or name in SKIP:
            continue
        path = PurePosixPath(name)
        if any(part.startswith(".") for part in path.parts):
            continue
        if not include_assets and path.suffix.lower() not in PAGE_SUFFIXES:
            continue
        yield path


def check_collisions(paths):
    """Two pages with the same basename would flatten onto one wiki URL."""
    seen: dict[str, PurePosixPath] = {}
    clashes = []
    for path in paths:
        if path.suffix.lower() not in PAGE_SUFFIXES:
            continue
        key = path.stem.replace(" ", "-").lower()
        if key in seen:
            clashes.append((seen[key], path))
        seen[key] = path
    if clashes:
        print("error: page basenames collide -- GitHub flattens these onto the "
              "same wiki URL:", file=sys.stderr)
        for a, b in clashes:
            print(f"  {a}\n  {b}\n", file=sys.stderr)
        sys.exit(1)


def link(path, wiki, raw):
    if path.suffix.lower() in PAGE_SUFFIXES:
        slug = urllib.parse.quote(path.stem.replace(" ", "-"))
        return f"[{path.stem}]({wiki}/{slug})"
    href = "/".join(urllib.parse.quote(part) for part in path.parts)
    return f"[{path.stem}]({raw}/{href}) `{path.suffix.lstrip('.')}`"


def pop_index(node, folder):
    """A page named after its folder is that folder's index page.

    It becomes the heading link rather than a child entry, so the heading is
    navigable instead of being inert bold text.
    """
    for name, value in list(node.items()):
        if isinstance(value, dict):
            continue
        if (value.suffix.lower() in PAGE_SUFFIXES
                and value.stem.lower() == folder.lower()):
            return node.pop(name)
    return None


def render(node, wiki, raw, depth=0, lines=None):
    """Walk the nested dict, directories before files, into an indented list."""
    lines = [] if lines is None else lines
    pad = "  " * depth
    dirs = {k: v for k, v in node.items() if isinstance(v, dict)}
    files = {k: v for k, v in node.items() if not isinstance(v, dict)}
    for name in sorted(dirs, key=str.lower):
        index = pop_index(dirs[name], name)
        if index is not None:
            slug = urllib.parse.quote(index.stem.replace(" ", "-"))
            lines.append(f"{pad}- **[{name}]({wiki}/{slug})**")
        else:
            lines.append(f"{pad}- **{name}**")
        render(dirs[name], wiki, raw, depth + 1, lines)
    for name in sorted(files, key=str.lower):
        lines.append(f"{pad}- {link(files[name], wiki, raw)}")
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", action="store_true",
                    help="also list non-page files, linked as raw blobs")
    ap.add_argument("--stdout", action="store_true",
                    help="print instead of writing _Sidebar.md")
    ap.add_argument("--repo", default=".", help="path inside the wiki repo")
    args = ap.parse_args()

    root_dir = git("rev-parse", "--show-toplevel", repo=args.repo).strip()
    wiki, raw = wiki_urls(root_dir)

    paths = list(tracked(root_dir, args.assets))
    check_collisions(paths)

    tree: dict = {}
    for path in paths:
        node = tree
        for part in path.parts[:-1]:
            node = node.setdefault(part, {})
        node[path.name] = path

    body = "\n".join([f"### [Home]({wiki}/Home)", "",
                      *render(tree, wiki, raw), ""])

    if args.stdout:
        print(body, end="")
        return
    target = PurePosixPath(root_dir) / "_Sidebar.md"
    with open(target, "w") as fh:
        fh.write(body)
    print(f"wrote {target} ({len(body.splitlines())} lines, {len(paths)} entries)")


if __name__ == "__main__":
    main()

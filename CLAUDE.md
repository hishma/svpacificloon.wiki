This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

The GitHub wiki for **s/v Pacific Loon**, a 34′ sailboat — `github.com/hishma/svpacificloon`, cloned from `svpacificloon.wiki.git`. It is documentation, not software: markdown pages describing the boat's NMEA 2000 network, instruments, autopilot, and a phased electronics upgrade plan. There is no build, no test suite, no dependencies.

Because it is a wiki repo, `master` is the publishing branch. A push goes straight to the live wiki — there is no PR flow, and no other branch does anything. Verify a change is what you meant *before* pushing.

## Publishing model — the part that surprises people

**GitHub flattens wiki pages.** A page stored at `Instruments/Upgrade Plan/Upgrade Strategy.md` is served at `/wiki/Upgrade-Strategy`. The directory is *not* in the URL, and the nested URL 404s. Consequences:

- Page links must use the bare basename: `https://github.com/hishma/svpacificloon/wiki/Autopilot`.
- **Page basenames must be globally unique** across the whole repo, whatever folder they sit in. Two files named `README.md` in different folders would collide into one URL.
- Folders are organizational only. Moving a page between folders does not change its URL.

**Non-markdown files are not pages.** PDFs, SVGs, images and `.txt` cannot be rendered by the wiki UI. They are reachable only as raw blobs, and those URLs *do* keep the full directory path:

```
https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-network-topology.svg
```

SVGs are served as `image/svg+xml`, so `![alt](<raw url>)` embeds them inline in a page. That is how the four network diagrams are displayed. Raw URLs are also CDN-cached — a deleted file may keep returning 200 for a while; check `git ls-tree -r origin/master` for the truth.

## Page naming — the filename *is* the title

**GitHub renders a page title above the body, derived from the filename.** It replaces hyphens with spaces and preserves case. So `Network Overview.md` renders "Network Overview"; `pacific-loon-network-overview.md` would render "pacific loon network overview".

Two rules follow, and every page here already obeys them:

1. **Name the file the way the title should read** — Title Case, real spaces, no extension-style slug. `Cable Labels.md`, `NMEA 2000 PGNs.md`, `IS15 Revival.md`.
2. **Do not put an `# H1` in the body.** GitHub already rendered the title; an H1 renders it a second time. Pages open on their lead paragraph and use `##` for their first section.

Details worth knowing before naming a new page:

- **Hyphens always become spaces**, so a hyphenated word cannot survive in a title — "Bring-Up" had to become `IS15 Bringup Checklist.md`. Pick a phrasing that doesn't need one.
- **The URL is the basename with spaces turned into hyphens**: `PGN Source Map.md` → `/wiki/PGN-Source-Map`. Link with that full URL; see the flattening rules above.
- **No "Pacific Loon" prefix.** The whole wiki is about the boat, so it reads as noise in the sidebar and the title. Titles are the short subject: `Autopilot`, not `Pacific Loon — Autopilot System`.
- **Basenames are globally unique** (flattening, above), which the sidebar generator enforces.
- If a title would have carried status the filename can't hold — "DONE", "superseded" — put it in the opening lines instead. `IS15 Revival.md` leads with `**Status: DONE.**` for exactly this reason.

Renaming a page changes its URL. Old URLs do *not* 404 — GitHub silently redirects unknown wiki paths to Home — so nothing visibly breaks and stale links go unnoticed. After any rename, rewrite the internal links, regenerate the sidebar, and run `_check-indexes.py`.

## Sidebar

`_Sidebar.md` is **generated — never hand-edit it.** After adding, renaming, or removing a page:

```
python3 _generate-sidebar.py            # pages only (default)
python3 _generate-sidebar.py --stdout   # preview without writing
python3 _generate-sidebar.py --assets   # also link SVGs/txt as raw blobs
```

It reads `git ls-files` — so **`git add` a new page before regenerating**, or it won't appear — and derives the owner/repo from the `origin` remote. It refuses to write and exits non-zero if two page basenames would collide. The displayed nesting mirrors the folder layout even though the links it emits are flat, per above. Commit the regenerated file with the page change.

The same script is available repo-independently as the `wiki-sidebar` skill; this copy is vendored so the repo stands alone.

## Folder index pages

Every folder has an index page **named after the folder**, sitting inside it: `Instruments/Instruments.md`, `Instruments/Upgrade Plan/Upgrade Plan.md`, `.../Archive/Archive.md`. The generator recognizes that convention and makes the folder heading itself a link to that page, rather than inert bold text.

Keep it up when adding a folder — a folder with no index renders as an unclickable heading. The name must be the folder's, because that is what the generator matches on. **Name folders in Title Case too**: the folder name is the sidebar heading, and it dictates the index page's filename and therefore its rendered title. (A case-only folder rename needs two `git mv`s through a temp name — the macOS filesystem is case-insensitive and rejects it in one step.) (This is also why the old `Upgrade Plan/README.md` was renamed: three folders cannot all have a `README.md` index without colliding on `/wiki/README`.)

```
python3 _check-indexes.py                       # audit; exits 1 on drift
python3 _check-indexes.py --scaffold "Folder"   # starter page for a new folder
```

The audit reports missing indexes, folder pages an index never links, and links to pages or assets that no longer exist. A page mentioned in prose as `` `some-page.md` `` but not linked counts as unlisted — usually a real gap.

**Edit index pages by hand; never regenerate them.** Their value is the one-line description beside each entry — which page is authoritative, what supersedes what — and a generator would flatten that. Use the audit to find drift, then fix that line. Available repo-independently as the `wiki-folder-index` skill; this copy is vendored.

## Document hierarchy — which doc wins

This matters more than the file layout, and is easy to get backwards:

- **`Network Overview.md` is authoritative** for the current state of the boat: device inventory, LEN/power budget, DC circuits, what's bridged to what.
- **`Upgrade Plan.md` is the index** and a status summary; `Upgrade Strategy.md` is the forward-looking plan (Milestones 1–3, budgets).
- Topic docs — `Autopilot.md`, `IS15 Revival.md`, `PGN Source Map.md`, `Cable Labels.md` — own their subject in detail.
- The stated convention: **update the relevant topic doc first, then reflect status in the Upgrade Plan index.** Don't let the summaries drift ahead of the detail.

**The four SVG diagrams are known-stale** and deliberately not maintained (costly to redraw). They predate the boat tracing, and `pacific-loon-legacy-branch.svg` shows a wiring picture that was superseded by the AT15 path. Text beats diagrams everywhere. Every embed carries a ⚠️ saying so — keep that warning attached if you move or re-embed them, and never "correct" prose to match a diagram.

## Content conventions

- ***TBC*** marks a claim not yet confirmed at the boat. Don't quietly promote a TBC to fact; that requires a physical check.
- The docs record their own corrections rather than erasing them — e.g. a converter was once wrongly identified as an AT10 (it is an AT15), and an interim iKonvert was later removed. Preserve those history notes; they stop the same wrong turn being taken twice.
- `Autopilot.md` §5 holds **do-no-harm rules** — guardrails any electronics change is meant to be checked against (never disturb Robnet2; the AT15 and the SimNet↔N2K bridge are load-bearing; sea-trial after bus changes). Treat them as constraints on advice, not as background reading.

## Assets

Vendor manuals were deliberately removed — they are all available elsewhere and could not render in the wiki. The kept non-markdown files are the four original network SVGs, the two `.txt` files that pages cite by filename (`is15-menu-cheat-sheet.txt`, `Upgrade Plan/Archive/autopilot-data-field-check.txt`), and `.pandoc-reference.docx`, a pandoc style template for exporting markdown to Word. Don't reintroduce vendor PDFs. Note that `git rm` does not shrink the repo — the blobs remain in history.

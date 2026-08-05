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

GitHub renders a page title above the body, derived from the filename. So:

1. **Name the file the way the title should read** — Title Case, real spaces: `Cable Labels.md`, `NMEA 2000 PGNs.md`, `IS15 Revival.md`.
2. **No `# H1` in the body** — it would render the title twice. Pages open on their lead paragraph and start sections at `##`.

Boat-specific: **no "Pacific Loon" prefix.** The whole wiki is about the boat, so it is noise in every title and sidebar row — `Autopilot`, not `Pacific Loon — Autopilot System`. Where a title would have carried status the filename can't hold, it moves into the opening lines; `IS15 Revival.md` leads with `**Status: DONE.**` for that reason.

The general rules — how hyphens and case are transformed, what breaks on a rename, converting an existing wiki — live in the `wiki-sidebar` skill, which also enforces the unique-basename requirement. Load it before renaming anything.

After any rename: rewrite the internal links, regenerate the sidebar, and run both checkers.

## Cross-references between pages

Pages link each other with **full `https://github.com/hishma/svpacificloon/wiki/<Basename>` URLs**. Relative links break — the wiki serves every page from a flat URL regardless of its folder, so `../Autopilot.md` resolves nowhere.

```
python3 _check-links.py    # dead links, bad anchors, unlinked mentions
```

It flags a page **named in prose as `` `Some Page.md` `` but never linked** — the common rot, since a rename rewrites URLs but leaves inline-code mentions naming a file that no longer exists, and a reader can't click them regardless. Referring to another page means linking it.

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

Keep it up when adding a folder — a folder with no index renders as an unclickable heading. The name must be the folder's, because that is what the generator matches on, and folders are named in Title Case for the same reason pages are. (This is also why the old `Upgrade Plan/README.md` was renamed: three folders cannot all have a `README.md` index without colliding on `/wiki/README`.)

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

- **Battery capacity is compared as *usable* amp-hours, never nominal** — 220 for the AGM bank, 320 for the planned lithium one, a 45% increase. Nominal points the other way (440 vs 400) because depth-of-discharge limits differ by chemistry, so a bare "more capacity" claim is ambiguous and "double" is wrong on both readings. Nominal figures are for specifications and engineering calculations only.
- ***TBC*** marks a claim not yet confirmed at the boat. Don't quietly promote a TBC to fact; that requires a physical check.
- **Pages state what is true now. They do not narrate their own corrections.** No "corrected on <date>", no "an earlier revision said X, that was wrong", no revision notes in the body. Git holds that history and is the right place for it — put the reasoning in the commit message instead.
  - **This is not the same as deleting facts about the boat.** Hardware history stays wherever it explains something a reader would otherwise trip over: the removed iKonvert earns a line in the `NMEA 0183 Sentences` table because it explains why `MDA` is listed but unavailable, and the AT15/AT10 confusion is worth naming once because the model numbers invite it. The test is whether the note is about the *boat* or about the *document*.
  - Superseded decision documents belong in `Upgrade Plan/Archive/`, which exists for exactly that. Inline correction notes in live pages do not.
- `Autopilot.md` §5 holds **do-no-harm rules** — guardrails any electronics change is meant to be checked against (never disturb Robnet2; the AT15 and the SimNet↔N2K bridge are load-bearing; sea-trial after bus changes). Treat them as constraints on advice, not as background reading.

## Assets

Vendor manuals were deliberately removed — they are all available elsewhere and could not render in the wiki. The kept non-markdown files are the four original network SVGs, the two `.txt` files that pages cite by filename (`is15-menu-cheat-sheet.txt`, `Upgrade Plan/Archive/autopilot-data-field-check.txt`), and `.pandoc-reference.docx`, a pandoc style template for exporting markdown to Word. Don't reintroduce vendor PDFs. Note that `git rm` does not shrink the repo — the blobs remain in history.

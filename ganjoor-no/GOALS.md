# Goals — Ganjoor No

> **APPROVED by Maryam on 2026-12-04.** Roadmap: [ROADMAP.md](ROADMAP.md).

## Goal

Make Ganjoor No a small, coherent Persian poetry reader in one version (one branch, one `app.js`): fewer pages, each with the same structure and a fixed way back, where every visualization first shows the whole picture on one screen and then lets the reader pan and zoom — right-to-left, with Persian numerals, and with a source for every number.

## Target user

A Persian reader who loves poetry but is not a specialist — on a phone as often as on a laptop — who wants to read a poem, hear it, and then see where it sits: which poets lived at the same time, who borrowed from whom, which metre and devices it uses.

## What "done" means

- The pruning list is closed: every page left either answers its own question or has been merged or removed, and Maryam has signed off the list.
- Every page uses the shared layout with the fixed back link.
- Every visualization follows [docs/viz-rules.fa.md](docs/viz-rules.fa.md): whole picture first, then pan/zoom; RTL; Persian numerals; sourced.
- There is one version: the useful newer parts of `import/ganjoor-no-anonymous` are merged into `main` through a PR that lists every deletion, redundant files are removed, and the import branch is deleted after the merge. *(Merged 2026-12-08, PR 13. The import branch still exists.)*
- Timeline and map stay one tool with two views (`#/tree` and `#/map`, switched by the view links).
- The `data.json` teaching layer (verse meanings, lexicon, forms) is reused as tools that follow the viz rules; nothing in it stays unused.
- The external tests pass on phone and desktop widths. *(The original wording asked for light and dark themes; the site has only a light theme.)*

## Success criteria

| Metric | Target | How measured | Baseline (2026-12-04) | Now (2026-12-24) |
|---|---|---|---|---|
| Versions of the site (branches with their own `app.js`) | 1 (`main` only) | `git branch -a`; the import branch is gone after the consolidation PR merges | 2 (`main`, `import/ganjoor-no-anonymous`) | 1 in use; the old import branch is still on GitHub |
| `data.json` teaching-layer sections used by a tool | 3 of 3 (verse meanings, lexicon, forms) | Each section is read by a page reachable from `#/discover` | 0 of 3 | 0 of 3 |
| Number of top-level pages/tools | Fewer than today, and every remaining one on a list Maryam approved | Count routes in `render()` that render a page (not redirects) | 18 distinct pages (`#/about` and `#/data` count as one), plus 3 redirects (`faal`, `words`, `layers`) | Unchanged |
| Visualizations that open showing the whole picture without scrolling or zooming | 100% | Manual check of each viz at 1300 px and 390 px | Not measured yet | Not measured yet |
| Numbers and charts with a visible source | 100% | Manual check per viz page, against `DATA.md` | Not measured yet | Home previews checked against the Ganjoor export; other pages not measured |
| Overflow or page errors at 1300 px and 390 px | 0 | External tests in `maryamjaberi.github.io/tests/` plus manual check | Last run 2026-11-18: overflow fixed on poem page; one open item (message when Ganjoor is down) | 0 with the network blocked; pages with real Ganjoor data were not re-run |
| Tool pages with the fixed back link | 100% | Check each route in `TOOL_ROUTES` renders `<p class="crumb">` | All routes in `TOOL_ROUTES` get it from `paint()`; non-tool pages not audited | Unchanged |

## Decisions (2026-12-04)

1. **One version only** (done 2026-12-08 except deleting the branch; `landing.html` was dropped at Maryam's request). The useful newer parts of `import/ganjoor-no-anonymous` (`app.js`, `landing.html`, etc.) are merged into `main` through one PR that lists every file it deletes. Redundant and extra files are removed. After that PR is merged, the import branch is deleted.
2. **Timeline + map stay as they are:** one tool with two views (two addresses, linked by the view switch).
3. **The `data.json` teaching layer is reused**, not removed: verse meanings, lexicon and forms become tools, following [docs/viz-rules.fa.md](docs/viz-rules.fa.md).

## Based on

- [docs/project-brief.fa.md](docs/project-brief.fa.md) — goal and final decisions (prune and merge; shared page structure with a fixed back link)
- [docs/viz-rules.fa.md](docs/viz-rules.fa.md) — whole picture first, then pan/zoom; RTL; Persian numerals; sourced
- [STATUS.md](STATUS.md) — what is in the code now
- [DATA.md](DATA.md) and `README.md` (test notes)

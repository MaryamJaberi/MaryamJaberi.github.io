# Roadmap — Ganjoor No

> Approved goals: [GOALS.md](GOALS.md). Generated from the command-room plan. Progress figures are a snapshot from when this file was generated; the linked issues and milestones are always the live state.

> Effort is estimated in **work hours** (S = 1–4 h, M = 5–12 h, L = 13–30 h). There are **no calendar dates or deadlines**. Gantt axes show cumulative effort hours, i.e. sequence and relative size. % = closed issues ÷ all issues in the milestone. Red bars = tasks owned by Maryam (decisions, reviews, accounts).

## Ganjoor No

**Priority:** 4 · **Mode:** maintenance · **Progress:** ██████░░░░ 62% (8/13 issues closed) · **Total effort:** 56 h

**Direction.** A small, coherent Persian poetry reader in one version: fewer pages with a shared layout and fixed back link, timeline + map as one tool with two views, and the data.json teaching layer reused as tools that follow the viz rules.

### Milestones

| Milestone | Effort | Done | Progress |
|---|---:|---:|---|
| M0 — Page decisions already done | 14 h | 14 h | ██████████ 100% (4/4) |
| M1 — One version | 18 h | 17 h | ████████░░ 80% (4/5) |
| M2 — Teaching-layer tools from data.json | 24 h | 0 h | ░░░░░░░░░░ 0% (0/4) |

```mermaid
gantt
    title Ganjoor No (axis = effort hours, not dates)
    dateFormat X
    axisFormat %s h
    todayMarker off
    section M0 Page decisions already done
    Remove the Fal-e Hafez page (2h) :done, ganjoorM01, 0, 2
    Remove the two-layer reading page (2h) :done, ganjoorM02, 2, 4
    Merge poet timeline and contemporaries map into… (6h) :done, ganjoorM03, 4, 10
    Fold the word counter into search (4h) :done, ganjoorM04, 10, 14
    section M1 One version
    Merge useful parts of import/ganjoor-no-anonymo… (10h) :done, ganjoorM11, 14, 24
    Review & merge consolidation PR (2h) :done, ganjoorM12, 24, 26
    Delete import/ganjoor-no-anonymous branch after… (1h) :ganjoorM13, 26, 27
    Fix the poet count (242 in DATA.md vs the live … (2h) :done, ganjoorM14, 27, 29
    Re-test the page shown when the Ganjoor server … (3h) :done, ganjoorM15, 29, 32
    section M2 Teaching-layer tools from data.json
    Show verse meanings from data.json on the poem … (8h) :ganjoorM21, 32, 40
    Build a lexicon tool from data.json (8h) :ganjoorM22, 40, 48
    Build a poetic forms tool from data.json (6h) :ganjoorM23, 48, 54
    Review the teaching-layer tools (2h) :crit, ganjoorM24, 54, 56
```

### Done so far

- Fal-e Hafez page removed (#/faal redirects home in app.js render())
- Two-layer reading page removed (#/layers redirects to #/discover)
- Poet timeline and contemporaries map merged into one tool with two views (#/tree and #/map, linked by the view switch)
- Word counter folded into search (#/words redirects to #/search)
- GOALS.md approved; decisions recorded in GOALS.md and docs/project-brief.fa.md
- One version: the new home page from import/ganjoor-no-anonymous merged into main, landing.html and archive/ removed (PR 13)
- Error page tested with Ganjoor blocked: clear message and working retry
- Home previews checked against Ganjoor's own text and poet ids

### Next (unblocked)

- `M1.3` [Delete import/ganjoor-no-anonymous branch after merge](https://github.com/MaryamJaberi/ganjoor-no-new/issues/20) — 1 h, claude
- `M2.1` [Show verse meanings from data.json on the poem page](https://github.com/MaryamJaberi/ganjoor-no-new/issues/23) — 8 h, claude
- `M2.2` [Build a lexicon tool from data.json](https://github.com/MaryamJaberi/ganjoor-no-new/issues/24) — 8 h, claude

### Blockers / waiting on Maryam

- Deleting the old import branch waits for the owner's yes
- `M2.4` [Review the teaching-layer tools](https://github.com/MaryamJaberi/ganjoor-no-new/issues/26)

### M0 — Page decisions already done

_The four page decisions in the project brief (two removals, two merges) are in the code; old addresses redirect._ · effort 14 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M0.1` [Remove the Fal-e Hafez page](https://github.com/MaryamJaberi/ganjoor-no-new/issues/14) | 2 h | S | claude | — | ✅ |
| `M0.2` [Remove the two-layer reading page](https://github.com/MaryamJaberi/ganjoor-no-new/issues/15) | 2 h | S | claude | — | ✅ |
| `M0.3` [Merge poet timeline and contemporaries map into one tool with two views](https://github.com/MaryamJaberi/ganjoor-no-new/issues/16) | 6 h | M | claude | — | ✅ |
| `M0.4` [Fold the word counter into search](https://github.com/MaryamJaberi/ganjoor-no-new/issues/17) | 4 h | S | claude | — | ✅ |

### M1 — One version

_Only `main` carries the site: the useful newer parts of the import branch are merged with every deletion listed, redundant files are gone, the import branch is deleted, and the known stale number and untested error page are settled._ · effort 18 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M1.1` [Merge useful parts of import/ganjoor-no-anonymous into main](https://github.com/MaryamJaberi/ganjoor-no-new/issues/18) | 10 h | M | claude | — | ✅ |
| `M1.2` [Review & merge consolidation PR](https://github.com/MaryamJaberi/ganjoor-no-new/issues/19) | 2 h | S | maryam | [ganjoor-no-new#18](https://github.com/MaryamJaberi/ganjoor-no-new/issues/18) | ✅ |
| `M1.3` [Delete import/ganjoor-no-anonymous branch after merge](https://github.com/MaryamJaberi/ganjoor-no-new/issues/20) | 1 h | S | claude | [ganjoor-no-new#19](https://github.com/MaryamJaberi/ganjoor-no-new/issues/19) | ⬜ |
| `M1.4` [Fix the poet count (242 in DATA.md vs the live count)](https://github.com/MaryamJaberi/ganjoor-no-new/issues/21) | 2 h | S | claude | [ganjoor-no-new#19](https://github.com/MaryamJaberi/ganjoor-no-new/issues/19) | ✅ |
| `M1.5` [Re-test the page shown when the Ganjoor server errors](https://github.com/MaryamJaberi/ganjoor-no-new/issues/22) | 3 h | S | claude | [ganjoor-no-new#19](https://github.com/MaryamJaberi/ganjoor-no-new/issues/19) | ✅ |

### M2 — Teaching-layer tools from data.json

_All three unused teaching-layer sections of `data.json` (verse meanings, lexicon, forms) are read by tools reachable from `#/discover`, each following docs/viz-rules.fa.md._ · effort 24 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M2.1` [Show verse meanings from data.json on the poem page](https://github.com/MaryamJaberi/ganjoor-no-new/issues/23) | 8 h | M | claude | [ganjoor-no-new#19](https://github.com/MaryamJaberi/ganjoor-no-new/issues/19) | ⬜ |
| `M2.2` [Build a lexicon tool from data.json](https://github.com/MaryamJaberi/ganjoor-no-new/issues/24) | 8 h | M | claude | [ganjoor-no-new#19](https://github.com/MaryamJaberi/ganjoor-no-new/issues/19) | ⬜ |
| `M2.3` [Build a poetic forms tool from data.json](https://github.com/MaryamJaberi/ganjoor-no-new/issues/25) | 6 h | M | claude | [ganjoor-no-new#19](https://github.com/MaryamJaberi/ganjoor-no-new/issues/19) | ⬜ |
| `M2.4` [Review the teaching-layer tools](https://github.com/MaryamJaberi/ganjoor-no-new/issues/26) | 2 h | S | maryam | [ganjoor-no-new#23](https://github.com/MaryamJaberi/ganjoor-no-new/issues/23), [ganjoor-no-new#24](https://github.com/MaryamJaberi/ganjoor-no-new/issues/24), [ganjoor-no-new#25](https://github.com/MaryamJaberi/ganjoor-no-new/issues/25) | ⬜ |


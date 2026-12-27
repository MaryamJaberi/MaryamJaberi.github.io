# Roadmap — Earth Through Time + Tabar, Myth Atlas

> Approved goals: [GOALS.md](GOALS.md). Generated from the command-room plan. Progress figures are a snapshot from when this file was generated; the linked issues and milestones are always the live state.

> Effort is estimated in **work hours** (S = 1–4 h, M = 5–12 h, L = 13–30 h). There are **no calendar dates or deadlines**. Gantt axes show cumulative effort hours, i.e. sequence and relative size. % = closed issues ÷ all issues in the milestone. Red bars = tasks owned by Maryam (decisions, reviews, accounts).

## Earth Through Time + Tabar

**Priority:** 4 · **Mode:** maintenance · **Progress:** ░░░░░░░░░░ 0% (0/16 issues closed) · **Total effort:** 127 h

**Direction.** The atlas is in maintenance mode: US English by default, every timeline stop dated against a named reference and sourced, usable at 390 px. Tabar is not in maintenance — it keeps growing as the one Persian human-origins wiki, first by absorbing the Daneshsara Tabar's unique entries (which then only link here), then by filling stubs and closing gaps.

### Milestones

| Milestone | Effort | Done | Progress |
|---|---:|---:|---|
| M1 — One Tabar | 62 h | 0 h | ░░░░░░░░░░ 0% (0/6) |
| M2 — Language split | 8 h | 0 h | ░░░░░░░░░░ 0% (0/2) |
| M3 — Atlas quality | 26 h | 0 h | ░░░░░░░░░░ 0% (0/4) |
| M4 — Tabar growth | 31 h | 0 h | ░░░░░░░░░░ 0% (0/4) |

```mermaid
gantt
    title Earth Through Time + Tabar (axis = effort hours, not dates)
    dateFormat X
    axisFormat %s h
    todayMarker off
    section M1 One Tabar
    Inventory both Tabars  map every Daneshsara Tab… (6h) :earthM11, 0, 6
    Approve the Tabar merge inventory and merge rul… (2h) :crit, earthM12, 6, 8
    Merge unique Daneshsara entries  batch 1  genet… (16h) :earthM13, 8, 24
    Merge unique Daneshsara entries  batch 2  Darwi… (20h) :earthM14, 24, 44
    Fold Daneshsara sources and points into the ove… (10h) :earthM15, 44, 54
    Turn daneshsara/tabar/ into links/redirects to … (8h) :earthM16, 54, 62
    section M2 Language split
    Default the atlas to US English  keep Tabar Per… (4h) :earthM21, 62, 66
    Audit atlas English text for US English and com… (4h) :earthM22, 66, 70
    section M3 Atlas quality
    Make era buttons reachable at 390 px (6h) :earthM31, 70, 76
    Check all 32 stop dates against the Internation… (10h) :earthM32, 76, 86
    Make every stop's sources specific and linkable (6h) :earthM33, 86, 92
    Decide and act on the staged prototype data in … (4h) :earthM34, 92, 96
    section M4 Tabar growth
    Fill the 9 short Tabar stubs and count source c… (10h) :earthM41, 96, 106
    Answer Tabar 0.6 open questions and send missin… (2h) :crit, earthM42, 106, 108
    Close gaps  articles for the 7 Iranian Paleolit… (16h) :earthM43, 108, 124
    Release Tabar version 0.7 for review (3h) :earthM44, 124, 127
```

### Done so far

- Live atlas with 32 timeline stops (25 in data.js + 7 in human.js), each with a sources and an uncertainty field; 20 map types; plate-model coastlines from Merdith et al. 2021 (paleo.js)
- Tabar wiki in tabar/: 124 articles in 6 domains, 47 people, 56 library entries, 64 transcribed videos, D3 tools (graph, migration, radiocarbon, ancient-DNA, Paleolithic sites, gaps page)
- Tabar released in reviewed versions 0.1–0.6 (tabar/data/wiki7.js)
- No dangling internal Tabar links (checked when STATUS.md was written)
- Docs restructured, GOALS.md approved, and all documents re-checked against the code on 2026-12-27; 15 of 32 stop dates checked against a named reference (table in STATUS.md)

### Next (unblocked)

- `M1.1` [Inventory both Tabars: map every Daneshsara Tabar entry to a tabar/ article](https://github.com/MaryamJaberi/earth-through-time-new/issues/12) — 6 h, claude
- `M2.1` [Default the atlas to US English; keep Tabar Persian](https://github.com/MaryamJaberi/earth-through-time-new/issues/17) — 4 h, claude
- `M3.1` [Make era buttons reachable at 390 px](https://github.com/MaryamJaberi/earth-through-time-new/issues/19) — 6 h, claude

### Blockers / waiting on Maryam

- Owner approval of the Tabar merge inventory (which Daneshsara entries come in, and how) before any merge batch starts
- Merges of site-side PRs in MaryamJaberi.github.io (daneshsara/tabar/ links/redirects) are done by the owner
- Library sources not in hand (39 of 56) and the two open questions in Tabar version 0.6 need the owner's answers
- AI Studio bridge is off: the variable is set, but every run failed on the token and the workflow is disabled by hand (not needed for this plan)
- `M1.2` [Approve the Tabar merge inventory and merge rules](https://github.com/MaryamJaberi/earth-through-time-new/issues/13)
- `M4.2` [Answer Tabar 0.6 open questions and send missing sources](https://github.com/MaryamJaberi/earth-through-time-new/issues/24)

### M1 — One Tabar

_There is one Tabar, in this repo's tabar/. Every Daneshsara Tabar entry is either merged here or mapped to an existing article, and the site's daneshsara/tabar/ pages only link or redirect here (GOALS success criterion 6)._ · effort 62 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M1.1` [Inventory both Tabars: map every Daneshsara Tabar entry to a tabar/ article](https://github.com/MaryamJaberi/earth-through-time-new/issues/12) | 6 h | M | claude | — | ⬜ |
| `M1.2` [Approve the Tabar merge inventory and merge rules](https://github.com/MaryamJaberi/earth-through-time-new/issues/13) | 2 h | S | maryam | [earth-through-time-new#12](https://github.com/MaryamJaberi/earth-through-time-new/issues/12) | ⬜ |
| `M1.3` [Merge unique Daneshsara entries, batch 1: genetics and society](https://github.com/MaryamJaberi/earth-through-time-new/issues/14) | 16 h | L | claude | [earth-through-time-new#13](https://github.com/MaryamJaberi/earth-through-time-new/issues/13) | ⬜ |
| `M1.4` [Merge unique Daneshsara entries, batch 2: Darwin, population history and culture](https://github.com/MaryamJaberi/earth-through-time-new/issues/15) | 20 h | L | claude | [earth-through-time-new#14](https://github.com/MaryamJaberi/earth-through-time-new/issues/14) | ⬜ |
| `M1.5` [Fold Daneshsara sources and points into the overlapping Tabar articles](https://github.com/MaryamJaberi/earth-through-time-new/issues/16) | 10 h | M | claude | [earth-through-time-new#13](https://github.com/MaryamJaberi/earth-through-time-new/issues/13) | ⬜ |
| `M1.6` [Turn daneshsara/tabar/ into links/redirects to this Tabar (site side)](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/45) | 8 h | M | claude | [earth-through-time-new#14](https://github.com/MaryamJaberi/earth-through-time-new/issues/14), [earth-through-time-new#15](https://github.com/MaryamJaberi/earth-through-time-new/issues/15), [earth-through-time-new#16](https://github.com/MaryamJaberi/earth-through-time-new/issues/16) | ⬜ |

### M2 — Language split

_The atlas opens in US English on a first visit, with Persian as a second language; Tabar opens in Persian (GOALS success criterion 7)._ · effort 8 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M2.1` [Default the atlas to US English; keep Tabar Persian](https://github.com/MaryamJaberi/earth-through-time-new/issues/17) | 4 h | S | claude | — | ⬜ |
| `M2.2` [Audit atlas English text for US English and completeness](https://github.com/MaryamJaberi/earth-through-time-new/issues/18) | 4 h | S | claude | [earth-through-time-new#17](https://github.com/MaryamJaberi/earth-through-time-new/issues/17) | ⬜ |

### M3 — Atlas quality

_Every timeline stop's date is checked against a named reference, its sources are specific, the staged prototype data is decided, and the atlas has no blocking issue at 390 px (GOALS success criteria 1, 4 and 5)._ · effort 26 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M3.1` [Make era buttons reachable at 390 px](https://github.com/MaryamJaberi/earth-through-time-new/issues/19) | 6 h | M | claude | — | ⬜ |
| `M3.2` [Check all 32 stop dates against the International Chronostratigraphic Chart](https://github.com/MaryamJaberi/earth-through-time-new/issues/20) | 10 h | M | claude | — | ⬜ |
| `M3.3` [Make every stop's sources specific and linkable](https://github.com/MaryamJaberi/earth-through-time-new/issues/21) | 6 h | M | claude | [earth-through-time-new#20](https://github.com/MaryamJaberi/earth-through-time-new/issues/20) | ⬜ |
| `M3.4` [Decide and act on the staged prototype data in data/atlas/](https://github.com/MaryamJaberi/earth-through-time-new/issues/22) | 4 h | S | both | — | ⬜ |

### M4 — Tabar growth

_Tabar's short stubs are filled, source coverage is counted, and open gaps fall measurably from the baseline of 72 article gaps + 9 site-wide gaps, in reviewed releases (GOALS success criteria 2 and 3)._ · effort 31 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M4.1` [Fill the 9 short Tabar stubs and count source coverage](https://github.com/MaryamJaberi/earth-through-time-new/issues/23) | 10 h | M | claude | — | ⬜ |
| `M4.2` [Answer Tabar 0.6 open questions and send missing sources](https://github.com/MaryamJaberi/earth-through-time-new/issues/24) | 2 h | S | maryam | — | ⬜ |
| `M4.3` [Close gaps: articles for the 7 Iranian Paleolithic sites still missing](https://github.com/MaryamJaberi/earth-through-time-new/issues/25) | 16 h | L | claude | [earth-through-time-new#24](https://github.com/MaryamJaberi/earth-through-time-new/issues/24) | ⬜ |
| `M4.4` [Release Tabar version 0.7 for review](https://github.com/MaryamJaberi/earth-through-time-new/issues/26) | 3 h | S | both | [earth-through-time-new#15](https://github.com/MaryamJaberi/earth-through-time-new/issues/15), [earth-through-time-new#16](https://github.com/MaryamJaberi/earth-through-time-new/issues/16), [earth-through-time-new#23](https://github.com/MaryamJaberi/earth-through-time-new/issues/23), [earth-through-time-new#25](https://github.com/MaryamJaberi/earth-through-time-new/issues/25) | ⬜ |

## Myth Atlas

**Priority:** 4 · **Mode:** active · **Progress:** ░░░░░░░░░░ 0% (0/16 issues closed) · **Total effort:** 101 h

**Direction.** One Myth Atlas built from the three imported myth projects (merge option B): the Global Myth Atlas schema is the core, the Global Narrative Atlas is mined for stories and sources as data, and the Iran-centred view is the first lens. It is published as a reproducible static export (JSON + HTML) on GitHub Pages, synced by the portfolio site like the other projects, and links to Earth Through Time for deep-time maps instead of copying it.

### Milestones

| Milestone | Effort | Done | Progress |
|---|---:|---:|---|
| M1 — Project set-up | 9 h | 0 h | ░░░░░░░░░░ 0% (0/3) |
| M2 — One data core | 42 h | 0 h | ░░░░░░░░░░ 0% (0/5) |
| M3 — Static export and Iran lens | 33 h | 0 h | ░░░░░░░░░░ 0% (0/4) |
| M4 — Publish and sync | 17 h | 0 h | ░░░░░░░░░░ 0% (0/4) |

```mermaid
gantt
    title Myth Atlas (axis = effort hours, not dates)
    dateFormat X
    axisFormat %s h
    todayMarker off
    section M1 Project set-up
    Create the private repo myth-atlas-new  move th… (1h) :crit, mythatlasM11, 0, 1
    Scaffold myth-atlas-new  AGENTS.md  README  STA… (4h) :mythatlasM12, 1, 5
    Draft Myth Atlas GOALS.md and get it approved (4h) :mythatlasM13, 5, 9
    section M2 One data core
    Inventory the three import branches file by file (6h) :mythatlasM21, 9, 15
    Bring in the Global Myth Atlas core schema and … (8h) :mythatlasM22, 15, 23
    Import Global Narrative Atlas stories and sourc… (14h) :mythatlasM24, 23, 37
    Deduplicate stories  motifs and sources across … (8h) :mythatlasM25, 37, 45
    section M3 Static export and Iran lens
    Write the static export  database to JSON + HTML (10h) :mythatlasM31, 45, 55
    Port the Iran-centred view as the first lens (14h) :mythatlasM32, 55, 69
    Retire server-only features from the static site (4h) :mythatlasM33, 69, 73
    Add CI  rebuild on every push and check reprodu… (5h) :mythatlasM34, 73, 78
    section M4 Publish and sync
    Add myth-atlas-new to the site's tools/sync.sh (6h) :mythatlasM41, 78, 84
    Replace the hand-published /iran-myth-atlas/ wi… (5h) :mythatlasM42, 84, 89
    Cross-link the Myth Atlas and Earth Through Tim… (4h) :mythatlasM43, 89, 93
    Review the live Myth Atlas and decide on the im… (2h) :crit, mythatlasM44, 93, 95
```

### Done so far

- Merge option B approved in GOALS.md of earth-through-time-new (Decisions section): myths become one separate Myth Atlas project
- The three source projects are preserved on branches import/global-myth-atlas, import/global-narrative-atlas and import/iran-earth-myth-atlas of earth-through-time-new
- Global Myth Atlas prototype exists: 14-table SQLite schema (db/sqlite_schema.sql), seed script with 54 story versions from 23 cultures and 20 motifs, Persian RTL UI
- Global Narrative Atlas has a public open-data export (09_ATLAS_OUTPUTS/open_data_v1.0: 76 variants, 61 sources, JSON/CSV/JSON-LD)
- An Iran-centred atlas is live at /iran-myth-atlas/ on the portfolio site and has grown there to 130 stories in 305 versions, 173 connections and 103 sources (no source links yet); all 33 verses checked against Ganjoor on 2026-12-27

### Next (unblocked)

- `M1.1` [Create the private repo myth-atlas-new; move these issues there](https://github.com/MaryamJaberi/earth-through-time-new/issues/27) — 1 h, maryam

### Blockers / waiting on Maryam

- Maryam creates the empty private repo myth-atlas-new (no AI Studio bridge for now); then the issues move there
- Publishing a private repo through the site's sync needs a read-only token secret (Maryam)
- The Myth Atlas goals need the owner's approval before build work starts
- Site-side PRs (sync.sh, replacing the hand-published copy) are merged by the owner
- The import/* branches stay as they are until the owner decides otherwise
- `M1.1` [Create the private repo myth-atlas-new; move these issues there](https://github.com/MaryamJaberi/earth-through-time-new/issues/27)
- `M4.4` [Review the live Myth Atlas and decide on the import/* branches](https://github.com/MaryamJaberi/earth-through-time-new/issues/38)

### M1 — Project set-up

_The Myth Atlas has its own repository with rules, status and approved goals, so later issues can move there._ · effort 9 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M1.1` [Create the private repo myth-atlas-new; move these issues there](https://github.com/MaryamJaberi/earth-through-time-new/issues/27) | 1 h | S | maryam | — | ⬜ |
| `M1.2` [Scaffold myth-atlas-new: AGENTS.md, README, STATUS, layout](https://github.com/MaryamJaberi/earth-through-time-new/issues/28) | 4 h | S | claude | [earth-through-time-new#27](https://github.com/MaryamJaberi/earth-through-time-new/issues/27) | ⬜ |
| `M1.3` [Draft Myth Atlas GOALS.md and get it approved](https://github.com/MaryamJaberi/earth-through-time-new/issues/29) | 4 h | S | both | [earth-through-time-new#28](https://github.com/MaryamJaberi/earth-through-time-new/issues/28), [earth-through-time-new#30](https://github.com/MaryamJaberi/earth-through-time-new/issues/30) | ⬜ |

### M2 — One data core

_A single database built from scripts on the Global Myth Atlas schema holds the stories, motifs and sources of all three projects, deduplicated, with nothing hand-edited._ · effort 42 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M2.1` [Inventory the three import branches file by file](https://github.com/MaryamJaberi/earth-through-time-new/issues/30) | 6 h | M | claude | [earth-through-time-new#27](https://github.com/MaryamJaberi/earth-through-time-new/issues/27) | ⬜ |
| `M2.2` [Bring in the Global Myth Atlas core schema and seed scripts](https://github.com/MaryamJaberi/earth-through-time-new/issues/31) | 8 h | M | claude | [earth-through-time-new#28](https://github.com/MaryamJaberi/earth-through-time-new/issues/28), [earth-through-time-new#30](https://github.com/MaryamJaberi/earth-through-time-new/issues/30) | ⬜ |
| `M2.4` [Import Global Narrative Atlas stories and sources as data](https://github.com/MaryamJaberi/earth-through-time-new/issues/32) | 14 h | L | claude | [earth-through-time-new#31](https://github.com/MaryamJaberi/earth-through-time-new/issues/31) | ⬜ |
| `M2.5` [Deduplicate stories, motifs and sources across the three sources](https://github.com/MaryamJaberi/earth-through-time-new/issues/33) | 8 h | M | claude | [earth-through-time-new#32](https://github.com/MaryamJaberi/earth-through-time-new/issues/32), _a private task_ | ⬜ |
| _1 more task(s) tracked privately_ | | | | | |

### M3 — Static export and Iran lens

_A build script produces a static JSON + HTML site with no server, whose first view is the Iran-centred lens, linking to Earth Through Time for deep-time maps._ · effort 33 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M3.1` [Write the static export: database to JSON + HTML](https://github.com/MaryamJaberi/earth-through-time-new/issues/34) | 10 h | M | claude | [earth-through-time-new#33](https://github.com/MaryamJaberi/earth-through-time-new/issues/33) | ⬜ |
| `M3.2` [Port the Iran-centred view as the first lens](https://github.com/MaryamJaberi/earth-through-time-new/issues/35) | 14 h | L | claude | [earth-through-time-new#34](https://github.com/MaryamJaberi/earth-through-time-new/issues/34) | ⬜ |
| `M3.3` [Retire server-only features from the static site](https://github.com/MaryamJaberi/earth-through-time-new/issues/36) | 4 h | S | claude | [earth-through-time-new#35](https://github.com/MaryamJaberi/earth-through-time-new/issues/35) | ⬜ |
| `M3.4` [Add CI: rebuild on every push and check reproducibility](https://github.com/MaryamJaberi/earth-through-time-new/issues/37) | 5 h | M | claude | [earth-through-time-new#34](https://github.com/MaryamJaberi/earth-through-time-new/issues/34) | ⬜ |

### M4 — Publish and sync

_/iran-myth-atlas/ on the portfolio site is produced by the sync from myth-atlas-new instead of by hand, and the Myth Atlas and Earth Through Time link to each other._ · effort 17 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M4.1` [Add myth-atlas-new to the site's tools/sync.sh](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/46) | 6 h | M | claude | [earth-through-time-new#37](https://github.com/MaryamJaberi/earth-through-time-new/issues/37) | ⬜ |
| `M4.2` [Replace the hand-published /iran-myth-atlas/ with the synced build](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/47) | 5 h | M | claude | [MaryamJaberi.github.io#46](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/46) | ⬜ |
| `M4.3` [Cross-link the Myth Atlas and Earth Through Time; fix portfolio text](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/48) | 4 h | S | claude | [MaryamJaberi.github.io#47](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/47) | ⬜ |
| `M4.4` [Review the live Myth Atlas and decide on the import/* branches](https://github.com/MaryamJaberi/earth-through-time-new/issues/38) | 2 h | S | maryam | [MaryamJaberi.github.io#47](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/47) | ⬜ |


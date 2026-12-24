# Roadmap — Daneshsara (دانش‌سرا), Portfolio

> Approved goals: [GOALS.md](GOALS.md). Generated from the command-room plan. Progress figures are a snapshot from when this file was generated; the linked issues and milestones are always the live state.

> Effort is estimated in **work hours** (S = 1–4 h, M = 5–12 h, L = 13–30 h). There are **no calendar dates or deadlines**. Gantt axes show cumulative effort hours, i.e. sequence and relative size. % = closed issues ÷ all issues in the milestone. Red bars = tasks owned by Maryam (decisions, reviews, accounts).

## Daneshsara (دانش‌سرا)

**Priority:** 1 · **Mode:** active · **Progress:** █░░░░░░░░░ 10% (3/30 issues closed) · **Total effort:** 226 h

**Direction.** Prove the six-ring model with one field: mental health goes from sourced science (ring 1) to «which task should I pick up» (ring 6), then sociology repeats it from the same template. The public science section deepens existing wikis and field journals; no new subjects yet.

### Milestones

| Milestone | Effort | Done | Progress |
|---|---:|---:|---|
| M1 — Field tagging and measurement | 26 h | 10 h | ████░░░░░░ 40% (2/5) |
| M2 — Cookieless readership analytics | 5 h | 0 h | ░░░░░░░░░░ 0% (0/2) |
| M3 — Mental health ring 1: science deepening and field journal | 70 h | 20 h | █░░░░░░░░░ 14% (1/7) |
| M4 — Mental health ring 2: science + Iran | 28 h | 0 h | ░░░░░░░░░░ 0% (0/5) |
| M5 — Mental health rings 3–4: current state and actions | 31 h | 0 h | ░░░░░░░░░░ 0% (0/4) |
| M7 — Sociology ring 1 from the template | 39 h | 0 h | ░░░░░░░░░░ 0% (0/3) |

```mermaid
gantt
    title Daneshsara (دانش‌سرا) (axis = effort hours, not dates)
    dateFormat X
    axisFormat %s h
    todayMarker off
    section M1 Field tagging and measurement
    Keep schema/reference validation running on eve… (4h) :done, daneshsaraM10, 0, 4
    Add a per-field sourcing report and list mental… (10h) :daneshsaraM13, 4, 14
    section M2 Cookieless readership analytics
    Create a GoatCounter site for the public scienc… (1h) :crit, daneshsaraM21, 14, 15
    Add the GoatCounter script to all daneshsara pa… (4h) :daneshsaraM22, 15, 19
    section M3 Mental health ring 1  science deepen…
    Publish the violence dossier («پروندهٔ خشونت») … (20h) :done, daneshsaraM30, 19, 39
    Source every unsourced claim in the psychiatry … (8h) :daneshsaraM31, 39, 47
    Deepen the draft core entries  mood disorders  … (14h) :daneshsaraM32, 47, 61
    Add a mental-health path to the psychology wiki… (5h) :daneshsaraM33, 61, 66
    Build the field journal «دفتر میدانی شواهد در ر… (16h) :daneshsaraM34, 66, 82
    Finish the open items of the memory field journ… (4h) :daneshsaraM35, 82, 86
    Review  mental-health ring 1 pages and the evid… (3h) :crit, daneshsaraM36, 86, 89
    section M4 Mental health ring 2  science + Iran
    Deepen the five Iran mental-health notes (12h) :daneshsaraM41, 89, 101
    Provide sources for Iran violence statistics (3h) :crit, daneshsaraM42, 101, 104
    Add the Iran violence figures once the sources … (5h) :daneshsaraM43, 104, 109
    Link mental-health entries and Iran notes in bo… (6h) :daneshsaraM44, 109, 115
    Review  mental-health ring 2 notes and links (2h) :crit, daneshsaraM45, 115, 117
    section M5 Mental health rings 3–4  current sta…
    Check mental-health social-media claims in «دید… (8h) :daneshsaraM51, 117, 125
    section M7 Sociology ring 1 from the template
    Pick the sociology core entries and source ever… (20h) :daneshsaraM72, 125, 145
    Build the field journal «دفتر میدانی شبکه‌ها و … (16h) :daneshsaraM73, 145, 161
    Review  sociology ring 1 core entries and journ… (3h) :crit, daneshsaraM74, 161, 164
```

### Done so far

- validate.py runs via daneshsara.yml on every push that changes daneshsara/; 0 errors on 2026-12-24 (1,838 concepts, 41 Iran notes)
- Six-ring map arch/rings.json places 86 pages (private repo)
- «پروندهٔ خشونت» published with nine interactive tools; «پروندهٔ خودشیفتگی» published as the quality model
- Field journals published: evolution (tabar), memory (psy), water (atlas)
- Psychiatry subtree: 33 of 40 entries already marked reviewed

### Next (unblocked)

- `M1.3` [Add a per-field sourcing report and list mental-health gaps on the gaps page](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/18) — 10 h, claude
- `M2.1` [Create a GoatCounter site for the public science section](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/19) — 1 h, maryam

### Blockers / waiting on Maryam

- Iran violence statistics with year and method, and books for the gaps in Drive (Maryam)
- GoatCounter account (Maryam)
- Ring 5 depends on Simorgh roles existing in the capacity graph (Simorgh M3.1)
- Parked: English version and chatbot come after all fields; no work planned
- `M2.1` [Create a GoatCounter site for the public science section](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/19)
- `M3.6` [Review: mental-health ring 1 pages and the evidence journal](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/27)
- `M4.2` [Provide sources for Iran violence statistics](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/29)
- `M4.5` [Review: mental-health ring 2 notes and links](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/32)
- `M7.4` [Review: sociology ring 1 core entries and journal](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/36)

_Some milestones of this project are tracked only in a private repo and are not listed here._

### M1 — Field tagging and measurement

_Every page in the six-ring map carries a field tag, and there is a repeatable count of mental-health pages per ring and of unsourced claims per field. This sets the baseline for success criteria 1–3 in GOALS.md section 1._ · effort 26 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M1.0` [Keep schema/reference validation running on every push to daneshsara/](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/17) | 4 h | S | claude | — | ✅ |
| `M1.3` [Add a per-field sourcing report and list mental-health gaps on the gaps page](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/18) | 10 h | M | claude | [MaryamJaberi.github.io#17](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/17) | ⬜ |
| _3 more task(s) tracked privately_ | | | | | |

### M2 — Cookieless readership analytics

_The public Daneshsara pages count visits with a cookieless, no-personal-data tool, so it is possible to see which pages are read, without tracking anyone._ · effort 5 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M2.1` [Create a GoatCounter site for the public science section](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/19) | 1 h | S | maryam | — | ⬜ |
| `M2.2` [Add the GoatCounter script to all daneshsara pages through the shared nav](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/20) | 4 h | S | claude | [MaryamJaberi.github.io#19](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/19) | ⬜ |

### M3 — Mental health ring 1: science deepening and field journal

_The mental-health science pages in the psychology wiki have every claim sourced, the thin draft entries are deepened, and one interactive field journal for mental health is published. Ring 1 of criterion 1 is reviewed._ · effort 70 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M3.0` [Publish the violence dossier («پروندهٔ خشونت») with its tools](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/21) | 20 h | L | claude | — | ✅ |
| `M3.1` [Source every unsourced claim in the psychiatry subtree](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/22) | 8 h | M | claude | [MaryamJaberi.github.io#18](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/18) | ⬜ |
| `M3.2` [Deepen the draft core entries: mood disorders, anxiety disorders, diagnosis, psychopharmacology, personality disorders](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/23) | 14 h | L | claude | [MaryamJaberi.github.io#22](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/22) | ⬜ |
| `M3.3` [Add a mental-health path to the psychology wiki home](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/24) | 5 h | M | claude | [MaryamJaberi.github.io#23](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/23) | ⬜ |
| `M3.4` [Build the field journal «دفتر میدانی شواهد در روان‌شناسی» around how we know a treatment works](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/25) | 16 h | L | claude | [MaryamJaberi.github.io#23](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/23) | ⬜ |
| `M3.5` [Finish the open items of the memory field journal](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/26) | 4 h | S | claude | — | ⬜ |
| `M3.6` [Review: mental-health ring 1 pages and the evidence journal](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/27) | 3 h | S | maryam | [MaryamJaberi.github.io#24](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/24), [MaryamJaberi.github.io#25](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/25) | ⬜ |

### M4 — Mental health ring 2: science + Iran

_The Iran notes on mental health carry every figure with year and method, contested figures side by side, and are linked both ways with the psychology entries. Ring 2 is reviewed._ · effort 28 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M4.1` [Deepen the five Iran mental-health notes](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/28) | 12 h | M | claude | [MaryamJaberi.github.io#27](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/27) | ⬜ |
| `M4.2` [Provide sources for Iran violence statistics](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/29) | 3 h | S | maryam | — | ⬜ |
| `M4.3` [Add the Iran violence figures once the sources arrive](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/30) | 5 h | M | claude | [MaryamJaberi.github.io#29](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/29), [MaryamJaberi.github.io#28](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/28) | ⬜ |
| `M4.4` [Link mental-health entries and Iran notes in both directions](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/31) | 6 h | M | claude | [MaryamJaberi.github.io#28](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/28) | ⬜ |
| `M4.5` [Review: mental-health ring 2 notes and links](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/32) | 2 h | S | maryam | [MaryamJaberi.github.io#30](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/30), [MaryamJaberi.github.io#31](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/31) | ⬜ |

### M5 — Mental health rings 3–4: current state and actions

_Mental health has a sourced current-state page (what exactly the problem is and where, social-media claims checked against science) and an actions page tied to existing ideas. Rings 3 and 4 are reviewed._ · effort 31 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M5.1` [Check mental-health social-media claims in «دیده‌ها»](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/33) | 8 h | M | claude | [MaryamJaberi.github.io#32](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/32) | ⬜ |
| _3 more task(s) tracked privately_ | | | | | |

### M7 — Sociology ring 1 from the template

_Sociology starts from the unchanged template: its core entries are sourced and reviewed and one sociology field journal is published._ · effort 39 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M7.2` [Pick the sociology core entries and source every unsourced claim in them](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/34) | 20 h | L | claude | _a private task_ | ⬜ |
| `M7.3` [Build the field journal «دفتر میدانی شبکه‌ها و همکاری»](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/35) | 16 h | L | claude | [MaryamJaberi.github.io#34](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/34) | ⬜ |
| `M7.4` [Review: sociology ring 1 core entries and journal](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/36) | 3 h | S | maryam | [MaryamJaberi.github.io#34](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/34), [MaryamJaberi.github.io#35](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/35) | ⬜ |

## Portfolio

**Priority:** 4 · **Mode:** maintenance · **Progress:** ░░░░░░░░░░ 0% (0/14 issues closed) · **Total effort:** 66 h

**Direction.** Make the portfolio the single link that gets Maryam shortlisted for Senior Product Designer roles in the Netherlands: lead with "Senior Product Designer", show six years of PO/PM as the strength, full EN/FA pages plus a Dutch summary and CV, and no link that breaks when private repos go private.

### Milestones

| Milestone | Effort | Done | Progress |
|---|---:|---:|---|
| M2 — Case studies for hamrah and ParkShare | 25 h | 0 h | ░░░░░░░░░░ 0% (0/5) |
| M1 — Senior Product Designer positioning | 12 h | 0 h | ░░░░░░░░░░ 0% (0/3) |
| M3 — Dutch summary and Dutch CV | 17 h | 0 h | ░░░░░░░░░░ 0% (0/3) |
| M4 — Quality: links and Lighthouse | 12 h | 0 h | ░░░░░░░░░░ 0% (0/3) |

```mermaid
gantt
    title Portfolio (axis = effort hours, not dates)
    dateFormat X
    axisFormat %s h
    todayMarker off
    section M2 Case studies for hamrah and ParkShare
    Decide what is public about hamrah and ParkShare (2h) :crit, portfolioM21, 0, 2
    Add hamrah and ParkShare case studies to build.… (10h) :portfolioM22, 2, 12
    Relink hamrah and ParkShare "Code" links to the… (5h) :portfolioM23, 12, 17
    Review case pages  then make the two repos priv… (2h) :crit, portfolioM25, 17, 19
    Align existing case studies to the five-part st… (6h) :portfolioM24, 19, 25
    section M1 Senior Product Designer positioning
    Rewrite headline and positioning copy in build.… (7h) :portfolioM11, 25, 32
    Update CV headline and regenerate cv.pdf (3h) :portfolioM12, 32, 35
    Review the new positioning copy (EN  FA  CV) (2h) :crit, portfolioM13, 35, 37
    section M3 Dutch summary and Dutch CV
    Generate a Dutch summary page from build.py (10h) :portfolioM31, 37, 47
    Create the Dutch CV (cv-nl.html + PDF) (5h) :portfolioM32, 47, 52
    Review the Dutch summary and Dutch CV (2h) :crit, portfolioM33, 52, 54
    section M4 Quality  links and Lighthouse
    Measure Lighthouse baseline for the home pages (2h) :portfolioM41, 54, 56
    Fix performance and accessibility issues to rea… (8h) :portfolioM42, 56, 64
    Get the link check green with the new pages (2h) :portfolioM43, 64, 66
```

### Done so far

- EN and FA home pages, case pages and 404 redirects generated from tools/build.py
- Three case studies live: case/wellbeing-check.html, case/dour.html, case/chrono-atlas.html (EN + FA)
- Machine-readable assets/projects.json generated alongside the pages
- Weekly link check (.github/workflows/links.yml + tools/check_links.py)
- Goals approved (GOALS.md, decisions of 2026-12-04)

### Next (unblocked)

- `M2.1` [Decide what is public about hamrah and ParkShare](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/52) — 2 h, maryam
- `M2.4` [Align existing case studies to the five-part structure](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/55) — 6 h, claude
- `M1.1` [Rewrite headline and positioning copy in build.py (EN + FA)](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/49) — 7 h, claude

### Blockers / waiting on Maryam

- Maryam: decide what may be shown publicly about hamrah and ParkShare before their case pages are written
- Maryam: review Dutch summary and Dutch CV text
- hamrah and ParkShare repos must only go private after their case pages are live (otherwise the Code links 404)
- `M2.1` [Decide what is public about hamrah and ParkShare](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/52)
- `M2.5` [Review case pages, then make the two repos private](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/56)
- `M1.3` [Review the new positioning copy (EN, FA, CV)](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/51)
- `M3.3` [Review the Dutch summary and Dutch CV](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/59)

### M2 — Case studies for hamrah and ParkShare

_hamrah and ParkShare link to their own case-study pages instead of GitHub repos, and every page in case/ follows problem -> role -> process -> decision -> outcome, with no private business information. Done first (Maryam, 2026-12-05), so the two repos can go private early._ · effort 25 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M2.1` [Decide what is public about hamrah and ParkShare](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/52) | 2 h | S | maryam | — | ⬜ |
| `M2.2` [Add hamrah and ParkShare case studies to build.py (EN + FA)](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/53) | 10 h | M | claude | [MaryamJaberi.github.io#52](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/52) | ⬜ |
| `M2.3` [Relink hamrah and ParkShare "Code" links to their case pages](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/54) | 5 h | M | claude | [MaryamJaberi.github.io#53](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/53) | ⬜ |
| `M2.5` [Review case pages, then make the two repos private](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/56) | 2 h | S | maryam | [MaryamJaberi.github.io#54](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/54) | ⬜ |
| `M2.4` [Align existing case studies to the five-part structure](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/55) | 6 h | M | claude | — | ⬜ |

### M1 — Senior Product Designer positioning

_Home pages (EN/FA), page titles, structured data and the CV lead with "Senior Product Designer", with six years of PO/PM as the stated strength._ · effort 12 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M1.1` [Rewrite headline and positioning copy in build.py (EN + FA)](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/49) | 7 h | M | claude | — | ⬜ |
| `M1.2` [Update CV headline and regenerate cv.pdf](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/50) | 3 h | S | claude | [MaryamJaberi.github.io#49](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/49) | ⬜ |
| `M1.3` [Review the new positioning copy (EN, FA, CV)](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/51) | 2 h | S | maryam | [MaryamJaberi.github.io#49](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/49), [MaryamJaberi.github.io#50](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/50) | ⬜ |

### M3 — Dutch summary and Dutch CV

_A Dutch summary page and a Dutch CV exist and are reachable from the language switch; EN and FA remain the full versions._ · effort 17 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M3.1` [Generate a Dutch summary page from build.py](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/57) | 10 h | M | claude | [MaryamJaberi.github.io#49](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/49) | ⬜ |
| `M3.2` [Create the Dutch CV (cv-nl.html + PDF)](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/58) | 5 h | M | claude | [MaryamJaberi.github.io#50](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/50) | ⬜ |
| `M3.3` [Review the Dutch summary and Dutch CV](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/59) | 2 h | S | maryam | [MaryamJaberi.github.io#57](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/57), [MaryamJaberi.github.io#58](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/58) | ⬜ |

### M4 — Quality: links and Lighthouse

_The link check is green including the new pages, and the home pages score at least 90 for Lighthouse Performance and Accessibility on mobile._ · effort 12 h

| Task | Effort | Size | Owner | Depends on | State |
|---|---:|:-:|:-:|---|:-:|
| `M4.1` [Measure Lighthouse baseline for the home pages](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/60) | 2 h | S | claude | [MaryamJaberi.github.io#49](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/49) | ⬜ |
| `M4.2` [Fix performance and accessibility issues to reach 90+](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/61) | 8 h | M | claude | [MaryamJaberi.github.io#60](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/60) | ⬜ |
| `M4.3` [Get the link check green with the new pages](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/62) | 2 h | S | claude | [MaryamJaberi.github.io#54](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/54), [MaryamJaberi.github.io#56](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/56), [MaryamJaberi.github.io#57](https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues/57) | ⬜ |


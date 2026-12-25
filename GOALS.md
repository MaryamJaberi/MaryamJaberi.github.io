# Goals — MaryamJaberi.github.io

> **APPROVED by Maryam on 2026-12-04.** Roadmap: [ROADMAP.md](ROADMAP.md).

Two goal blocks: the portfolio (primary) and the public Daneshsara science section (secondary). Baselines marked "not measured" have no data in this repo yet; the site has no analytics script today.

## 1. Portfolio (primary)

**Goal:** Make the portfolio the single link that gets Maryam shortlisted for Senior Product Designer roles in the Netherlands. It leads with "Senior Product Designer" and uses six years of Product Owner / Product Manager work as the main strength, shown as design-led product outcomes. Full pages in English and Persian; a Dutch summary and a Dutch CV.

**Target user:** Recruiters and hiring managers (product design and product leadership) at Dutch companies, who skim a portfolio for a few minutes on desktop or phone before deciding on an interview.

**What "done" means:** The home page, meta tags and CV headline say "Senior Product Designer", with six years of PO/PM experience as the supporting strength; every case study states problem, role, process, decision and outcome in a consistent structure; the CV and pages agree (6 years' experience); hamrah and ParkShare link to their own case-study pages instead of code repos (no private business information on those pages); every public link works for a visitor; the pages load fast and pass accessibility checks; a Dutch summary page and a Dutch CV exist.

**Success criteria:**

| Metric | Target | How measured | Baseline |
|---|---|---|---|
| Headline on home page (EN/FA), page title and CV | "Senior Product Designer", with 6 years of PO/PM as the stated strength | Generated output of `tools/build.py`; `cv.html` | "Product Manager & Product Designer" |
| Broken links on portfolio pages | 0 open link-check issues | `links.yml` weekly run / `tools/check_links.py` | Not recorded; hamrah and ParkShare "Code" links will break when those repos go private |
| hamrah and ParkShare "Code" links | Replaced by links to their case-study pages in `case/` | `tools/build.py` (`CODE`) and `assets/projects.json` | Both link to GitHub repos |
| Lighthouse Performance and Accessibility (home page, mobile) | ≥ 90 each | Lighthouse run on `index.html` and `fa/index.html` | Not measured |
| Case studies following the same structure (problem → role → process → decision → outcome) | 100% of pages in `case/` | Manual checklist per page | Not measured |
| Languages | EN and FA full pages; NL summary page + NL CV | Pages present in the build output | EN and FA full; no NL |
| Interview invitations where the portfolio was the application link | Maryam sets the target | Maryam's own application log | Not measured |

### Decisions (2026-12-04)

1. **Headline:** lead with "Senior Product Designer" (target role). Six years as Product Owner / Product Manager is presented as the strength behind it.
2. **Dutch:** a Dutch summary and a Dutch CV only, not a full Dutch version of every page.
3. **hamrah and ParkShare:** those repos are going private, so their "Code" links are replaced by links to case-study pages on this site.

## 2. Daneshsara — public science section (secondary)

**Goal:** Make Daneshsara's public wikis a trustworthy Persian reference for the general public by deepening the existing wikis and building field journals (interactive lessons), where every claim is sourced and graded and every page passes validation. No new subjects for now.

**Target user:** Persian-speaking general readers (students, curious adults) who want reliable science explained in plain Persian.

**Order of work:** science pages first, then the Iran pages, then the links between them.

**What "done" means for a page:** every claim is sourced, `daneshsara/build/validate.py` passes, and Maryam has reviewed it. For the section: the existing wikis have their core entries deepened, field journals exist, pages read well on a phone, and readers can find an entry within a few clicks.

**Success criteria:**

| Metric | Target | How measured | Baseline |
|---|---|---|---|
| Validation errors on `main` | 0 on every push | `daneshsara.yml` workflow / `python3 daneshsara/build/validate.py` | 0 errors (2026-12-24) |
| Claims without a linked source | 0 | Validator or audit script over entries | 639 of 9,539 points; 46 of 1,838 entries have no source at all (2026-12-24) |
| Sources with a credibility grade | 100% | `daneshsara/core/sources.html` | 100%: all 2,879 sources carry a grade (2026-12-24) |
| Pages reviewed by Maryam (of pages worked on) | 100% | Review mark per page | Not measured |
| Field journals (interactive lessons) published | Maryam sets the number | Pages present in `daneshsara/` | 3: evolution, memory, water (2026-12-24) |
| Pages without horizontal overflow at 390px width | 100% | `tests/crawl.mjs` | See latest run in `tests/README.md` |
| Broken internal links | 0 | `tests/crawl.mjs` | See latest run in `tests/README.md` |
| Readership | Measured with cookieless analytics, no personal tracking | Privacy-friendly counter (e.g. GoatCounter) | Not measured (no analytics today) |

### Decisions (2026-12-04)

1. **Priority:** deepen the existing wikis and build field journals (interactive lessons). No new subjects yet.
2. **Order:** science pages → Iran pages → links between them.
3. **Analytics:** yes, but cookieless and with no personal tracking (e.g. GoatCounter).
4. **Language:** Persian only; English is the last priority.
5. **Definition of done for a page:** every claim sourced + passes `validate.py` + Maryam's review.

## Teamweather

Teamweather (wellbeing-check/) goals are tracked privately.

## Based on

- [STATUS.md](STATUS.md)
- [README.md](README.md)
- [docs/project-brief.fa.md](docs/project-brief.fa.md)
- [tools/build.py](tools/build.py) (portfolio copy)
- [daneshsara/README.md](daneshsara/README.md)
- [tests/README.md](tests/README.md)
- [AGENTS.md](AGENTS.md)

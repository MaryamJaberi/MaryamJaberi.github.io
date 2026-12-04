# Goals — MaryamJaberi.github.io

> **DRAFT — proposed by Claude on 2026-12-04. Not approved by Maryam. Nothing here is a commitment until she approves it.**

Two goal blocks: the portfolio (primary) and the public Daneshsara science section (secondary). Baselines marked "not measured" have no data in this repo yet; the site has no analytics script today.

## 1. Portfolio (primary)

**Proposed goal:** Make the portfolio the single link that gets Maryam shortlisted for Senior Product Designer roles in the Netherlands, by showing six years of Product Owner / Product Manager work as design-led product outcomes, readable in English, Persian and Dutch.

**Target user:** Recruiters and hiring managers (product design and product leadership) at Dutch companies, who skim a portfolio for a few minutes on desktop or phone before deciding on an interview.

**What "done" means:** Every case study states problem, role, process, decision and outcome in a consistent structure; the CV and pages agree (6 years' experience, trilingual EN/FA/NL); every public link works for a visitor; the pages load fast and pass accessibility checks; a Dutch-language entry point exists.

**Success criteria:**

| Metric | Target | How measured | Baseline |
|---|---|---|---|
| Broken links on portfolio pages | 0 open link-check issues for 4 weeks in a row | `links.yml` weekly run / `tools/check_links.py` | Not recorded; 2 links (hamrah, ParkShare code) expected to break when those repos go private |
| Lighthouse Performance and Accessibility (home page, mobile) | ≥ 90 each | Lighthouse run on `index.html` and `fa/index.html` | Not measured |
| Case studies following the same structure (problem → role → process → decision → outcome) | 100% of pages in `case/` | Manual checklist per page | Not measured |
| Languages with a full home page | 3 (EN, FA, NL) | Pages present in the build output | 2 (EN, FA) |
| Interview invitations where the portfolio was the application link | Maryam sets the target | Maryam's own application log | Not measured |

**Questions for Maryam:**
1. Should the portfolio lead with "Product Owner / Product Manager" (current role) or with "Senior Product Designer" (target role)?
2. Do you want a full Dutch version of the pages, or only a Dutch summary and CV?
3. For hamrah and ParkShare, once the repos are private: link to a case study page, a public read-only copy, or remove the "Code" link?

## 2. Daneshsara — public science section (secondary)

**Proposed goal:** Make Daneshsara's public wikis a trustworthy Persian reference for the general public, where every claim is sourced and graded and every page passes validation.

**Target user:** Persian-speaking general readers (students, curious adults) who want reliable science explained in plain Persian.

**What "done" means:** Each public wiki has its core entries written, every claim links to a graded source, `daneshsara/build/validate.py` passes on every push, pages read well on a phone, and readers can find an entry within a few clicks.

**Success criteria:**

| Metric | Target | How measured | Baseline |
|---|---|---|---|
| Validation errors on `main` | 0 on every push | `daneshsara.yml` workflow / `python3 daneshsara/build/validate.py` | Not recorded here |
| Claims without a linked source | 0 | Validator or audit script over entries | Not measured |
| Sources with a credibility grade | 100% | `daneshsara/core/sources.html` | 669 sources listed (per `daneshsara/README.md`); graded share not measured |
| Pages without horizontal overflow at 390px width | 100% | `tests/crawl.mjs` | See latest run in `tests/README.md` |
| Broken internal links | 0 | `tests/crawl.mjs` | See latest run in `tests/README.md` |

**Questions for Maryam:**
1. Which wikis are the priority for the next round: deepening existing ones, or starting new subjects?
2. Do you want to measure readership (a privacy-friendly analytics tool), or keep the site free of any tracking?
3. Is an English version of any wiki wanted, or does "Persian first" mean Persian only for now?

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

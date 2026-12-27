# Goals — Earth Through Time / Chrono Atlas + Tabar wiki

> **APPROVED by Maryam on 2026-12-04.** Roadmap: [ROADMAP.md](ROADMAP.md).

## Goal

Make Earth Through Time a trustworthy, sourced teaching atlas in US English: every one of its timeline stops shows what Earth, life and people looked like at that moment, says where each claim comes from and how certain it is, and labels every future view as a projection. The atlas itself is in maintenance mode (quality, sources, mobile), while Tabar keeps growing alongside it, in small reviewed versions, as the **one** Persian, «فرگشت»-based wiki of human origins that tells the story of peoples, not races. Its single home is this repository (`tabar/`); the Daneshsara Tabar on the portfolio site is merged into it and then only links here.

## Target user

A curious learner — a student, teacher or podcast listener (for example, of «خداحافظ آفریقا») — who wants to see deep time on one map (in English, with Persian available as a second language) and follow a human-origins question to its sources in Tabar (in Persian), on a phone as easily as on a laptop.

## What "done" means

For this goal (not for the project forever), "done" would mean:
- Every timeline stop has a named source and an uncertainty note, and its date has been checked against a stated reference (the ICS chart for geologic time).
- Future stops (+10, +100, +1,000 years) are labelled as projections/assumptions everywhere they appear, in both languages.
- The staged prototype data in `data/atlas/` is either wired into the live site with its sources shown, or explicitly set aside.
- Tabar's open gaps are tracked on its gaps page, and each released version was reviewed by Maryam before the next.
- There is one Tabar: every Daneshsara Tabar entry with no counterpart here has been merged into `tabar/`, and the portfolio site's `daneshsara/tabar/` only links or redirects to it.
- The atlas opens in US English by default; Tabar opens in Persian.
- The atlas and Tabar both work at 390 px phone width.

## Success criteria

| # | Metric | Target | How measured | Baseline (at approval) |
|---|---|---|---|---|
| 1 | Timeline stops whose date is checked against the International Chronostratigraphic Chart (or another named reference for human/historical stops) | 32 / 32 | A checklist per stop recorded in `STATUS.md`, with the reference cited | 0 / 32 checked (STATUS.md, Known Bugs); 32 / 32 already carry a `sources` and an `uncertainty` field |
| 2 | Tabar articles with a full body (not a short stub) and at least one cited source | ≥ 95% of articles | Load `tabar/data/wiki*.js` and count articles with body ≥ 300 characters and a source link | 115 / 124 have a full body (9 short); source coverage not yet counted |
| 3 | Open Tabar gaps | Down from today's level, with each closed gap linked to the article or file that closed it | Count `gaps` items on articles plus `WIKI.extraGaps` | 72 article gaps + 9 site-wide gaps |
| 4 | Mobile usability | Zero blocking issues at 390 px on `index.html` and `tabar/index.html` | The external user-path tests in the portfolio repo (`tests/`) plus a manual check | 1 known issue: era buttons hard to reach at 390 px (last external test run) |
| 5 | Staged prototype data decided | 2 / 2 files in `data/atlas/` either shown on the live site with sources, or marked "not used" | Inspect which pages load the files | 0 / 2 (both staged, unused) |
| 6 | One Tabar | 100% of Daneshsara Tabar entries either merged into `tabar/` or mapped to an existing article; `daneshsara/tabar/` pages are links/redirects only | An inventory table (entry → article id) in this repo, plus a check of the portfolio site | 98 Daneshsara entries; roughly 40 overlap an article here by topic, roughly 55 have no counterpart; 0 merged |
| 7 | Language defaults | Atlas `index.html` opens in US English (`lang="en"`, LTR) on a first visit; Tabar opens in Persian (RTL) | Load both pages with empty `localStorage` | Atlas defaults to Persian (`lang.js`, `patch.js`, `index.html`); Tabar is Persian |

## Decisions (2026-12-04)

1. **One Tabar, inside this repository.** Tabar stays part of this project, at `tabar/`; it does not get its own repository. The second Tabar on the portfolio site (`daneshsara/tabar/`, built from Daneshsara's concept data) is merged into it: its unique content is brought into `tabar/` first, then `daneshsara/tabar/` becomes links/redirects to this Tabar. This is planned step by step in [ROADMAP.md](ROADMAP.md); nothing on the site is deleted except through a listed pull request.
2. **Language split.** Atlas content is in US English and the atlas defaults to English, with Persian kept as a second language; Tabar is in Persian. Today `lang.js`/`patch.js` default the atlas to Persian — fixing that is a planned issue. Full Persian–English parity is not a success criterion.
3. **Myths are not part of this goal.** Option B of the merge proposal is approved: the three myth atlases (branches `import/global-myth-atlas`, `import/global-narrative-atlas`, `import/iran-earth-myth-atlas`) become one separate project, the Myth Atlas, with its own goals and repository. Its work is tracked separately (state on 2026-12-27: no repository yet; an Iran-centred version is live in the portfolio repo under `iran-myth-atlas/`); the `import/*` branches stay untouched here until Maryam says otherwise.

## Based on

- [docs/project-brief.fa.md](docs/project-brief.fa.md) — goal, firm decisions («فرگشت», "peoples, not races", persistent IDs, "absence of data ≠ absence of people", every piece of content published with its source), next step.
- [AGENTS.md](AGENTS.md) — no React conversion, no build step, future always labelled as projection/assumption.
- [STATUS.md](STATUS.md) — all baselines above (counts taken at approval).
- [README.md](README.md) — "Honest limits" and the latest external test notes.
- [prototype/README.md](prototype/README.md) — what the staged data is, and the unsupported "28 periods / 98 events" claim.

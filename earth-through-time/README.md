# Earth Through Time

Interactive teaching site: a world map and timeline from the origin of the universe to speculative futures (+10, +100, +1,000 years).

## Live site

- **GitHub Pages:** https://maryamjaberi.github.io/earth-through-time/
- **Repository:** https://github.com/MaryamJaberi/earth-through-time-new

If Pages is still building, open `index.html` on the `main` branch.

## What you can do

- Drag the timeline or use Previous / Next / Play
- Four layers per era: Earth and map, Life, Humans, Science of the age
- Future eras are labeled as projections, not forecasts

## Human-origins wiki (Persian) — `tabar/`

**ویکی تبار** is a Persian wiki of human origins built from podcast transcripts (Khodahafez Africa with Dr. Hamed Vahdati Nasab, Rokh podcast, asiatv) and Persian books and papers.

- Live: https://maryamjaberi.github.io/earth-through-time/tabar/
- Articles in six domains, people, a library, transcribed videos (`tabar/archive.html`), interactive maps and tools, and a gaps page listing what is still missing — current counts in [STATUS.md](STATUS.md)
- The atlas timeline has human-story stops that link into the wiki, and supports deep links such as `index.html#era-neanderthal-world`

Data: p3k14c (Bird et al. 2022), AADR v66.p1 (Mallick et al. 2024, via the Poseidon archive), ROAD (ROCEEH, via roadDB), Natural Earth. Cite the original datasets when reusing them.

## Merged from two repositories (Nov 2026)

This repository is the single home of a project that used to live in two places:

- **`earth-through-time`** — the working, published site. It is what you see at the root of this repo.
- **`chrono-atlas`** — a React + Vite prototype of the same idea that was never built or published. Its source is kept under `prototype/` as a design reference, and its datasets were converted to JSON under `data/atlas/`.

Nothing from the live site was replaced. See [prototype/README.md](prototype/README.md) for what the prototype contributed and two caveats about it. What is in `data/atlas/` (staged, not yet wired into the live site): [STATUS.md → Where Data / Images Live](STATUS.md#where-data--images-live).

## Honest limits

This is not an archive of every national history or science book. It is a classified synthesis in American English (with Persian text for every stop) from widely used reconstructions (ICS geologic time scale, paleogeography in the spirit of Scotese / Torsvik and Cocks, paleobiology, history of biology). Maps are schematic teaching drawings.

## Tests

No automated tests live in this repo; it is tested from outside (crawler and user-path scripts in the portfolio repo, `tests/`). Last scripted run there: 18 Nov 2026. A separate browser check on 27 Dec 2026 (desktop and 390 px) found no JavaScript errors and no sideways scroll. Open issues are tracked in [STATUS.md → Known Bugs](STATUS.md#known-bugs--security-notes).

## Project docs

| Doc | What it is |
|---|---|
| [STATUS.md](STATUS.md) | What works, what is half-done, known bugs, data locations, counts (last verified 2026-12-27) |
| [GOALS.md](GOALS.md) | Goals (approved 2026-12-04) |
| [ROADMAP.md](ROADMAP.md) | Milestones and issues with effort estimates |
| [docs/project-brief.fa.md](docs/project-brief.fa.md) | Maryam's brief (Persian): goal, firm decisions, sources, next step |
| [docs/claude-code-prompt.md](docs/claude-code-prompt.md) | Copy-paste starting prompt for Claude Code sessions (Persian) |
| [prototype/README.md](prototype/README.md) | The React prototype: what it contributed, two caveats (Persian) |
| [PARTNERS.md](PARTNERS.md) | Partner-role card (Persian): no partner needed now |
| [AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [GEMINI.md](GEMINI.md) | Rules for every AI tool working on this repo |
| [SECURITY.md](SECURITY.md) | Security and privacy rules |

---

## دربارهٔ این پروژه (فارسی)

<div dir="rtl" align="right">

اطلس زمان — نقشهٔ جهان با نوار زمان از مهبانگ تا هزار سال بعد، و «ویکی تبار» داخل آن.

هدف، وضعیت امروز، تصمیم‌های قطعی، قدم بعدی و کارهای منتظر: [`docs/project-brief.fa.md`](docs/project-brief.fa.md)

</div>

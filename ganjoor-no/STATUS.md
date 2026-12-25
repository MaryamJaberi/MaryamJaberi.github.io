# Project Status — Ganjoor No (`ganjoor-no-new`)

Last verified: 2026-12-24. The code was read and the site was run locally in Chromium at 1300 px and 390 px with the network blocked, plus a small set of mocked Ganjoor answers. The live site and the live Ganjoor API were not reachable from the test environment. Verses and counts were checked against the `ganjoor-data` export of 2026-12-13.

## What It Is

Ganjoor No (گنجور نو) is a Persian poetry reading site built on the public Ganjoor API, with data-visualization tools for looking at the whole corpus. It is a static single-page app (RTL, Persian UI) designed and built by Maryam Jaberi. In her portfolio it is called **Slow Verse** (شعرِ آهسته); the live name is گنجور نو. It is not the official Ganjoor site. Its goal and final decisions are in [docs/project-brief.fa.md](docs/project-brief.fa.md).

## What Works Now

Pages and tools wired in the router (`render()` in `app.js`):

- **Reading**
  - Home `#/`: search, a hand-written preview of each tool, a hall of 16 famous poets with a filter. There is no random poem any more
  - Poets `#/poets`, poet page `#/poet/{id}`, works index `#/cat/{id}`
  - Poem `#/poem/{id}`: text, recitation player with verse-synced highlighting, tabs for music, reader comments, quotations (tazmin) and same-metre poems; "quiet room" reading mode
  - Search `#/search`, with the word counter built in (which poet used a word most)
  - My library `#/library` (bookmarks, notes, read poems; stored in `localStorage` on the device only; the last 24 read poems are kept)
  - About / data `#/about` and `#/data` (both render the same data page)
- **Tools** (`#/discover` lists them in four groups)
  - Contemporaries: one tool with two views, timeline `#/tree` and birthplace map `#/map`, linked by a view switch
  - Places in poetry `#/places` (Naser Khosrow's journey, cities named in poems)
  - Tazmin bridges `#/bridges/{id}`
  - People of poetry `#/people`, person page `#/person/{id}` (family trees, relations, verses that name them)
  - Metres `#/vazn`
  - Literary devices `#/devices`, device page `#/device/{id}`
- Every tool page gets a fixed back link to `#/discover` (`paint()` adds a `crumb` when the route is in `TOOL_ROUTES`); reading pages have their own breadcrumbs.
- A shared pan/zoom stage `atlasStage()` is used by the zoomable maps and networks.
- When Ganjoor does not answer, every page that needs it shows a clear message with a working "retry" (`failed()` in `app.js`; tested 2026-12-24 at 1300 px and 390 px). The home page still opens and says that the poet list did not arrive.
- Light theme only. There is no dark theme.

The four page changes decided in the brief:

| Decision | Status in code |
|---|---|
| Remove "Fal-e Hafez" page | **Done** — `#/faal` redirects to home; no page left |
| Remove "two-layer reading" page | **Done** — `#/layers` redirects to `#/discover`; `data.json` reading layer is now unused (see `DATA.md`) |
| Merge poets timeline + contemporaries map | **Done** — listed as one tool "هم‌عصران" with two views (`#/tree`, `#/map`); still two routes and two page functions |
| Word counter inside search | **Done** — `#/words` redirects to `#/search`; word counts run inside `searchPage()` |

## What Is Half-Done

- **`data.json` teaching layer.** Verse meanings (14 poems), `lexicon` (11 words) and `forms` (5) are not read by any page yet. Decision (2026-12-04): reuse them as tools; see milestone M2 in [ROADMAP.md](ROADMAP.md). Only `events` is used today, on the timeline.
- **Pruning and merging in general** (brief: "extra things get pruned, every mergeable page gets merged"). The four named changes above are done; no further list exists.
- **No automated tests in this repo.** The crawler and the user-path test live in the site repo (`maryamjaberi.github.io/tests/`).

## Fixed on 2026-12-24

- One version only: the old branch `import/ganjoor-no-anonymous` (last commit `cd10035cc50656c5587fb2ac133004b20564eb43`) was deleted. Its useful parts were merged on 2026-12-08 ([PR 13](https://github.com/MaryamJaberi/ganjoor-no-new/pull/13)).
- Home timeline: 12 of the 16 poet links opened a different poet (Rudaki opened Jami, for example). Ids and years now match Ganjoor.
- Home previews: most sample verses and Safarnameh quotes were not in Ganjoor's text of the named poet, and some verses had the wrong metre. All were replaced or confirmed, and Naser Khosrow's journey now starts in Marv, as in his book.
- Home timeline on phones: names, years and bars no longer overlap.
- The `/` and Ctrl+K shortcut worked only if it was the very first key pressed.
- About page: the table for this site's own data was empty; the privacy sentence now says which services the browser contacts.
- Reader notes are now parsed as plain text.

## Known Bugs / Open Points

- The home previews are hand-written in `home()`. New verses must be looked up in Ganjoor before they are published.
- Fonts load from Google Fonts, so Google sees the reader's IP address. Hosting the font here would remove that.
- `styles.css` defines `.g-hero` three times; harmless, but edits there are easy to get wrong.
- The site copy (`maryamjaberi.github.io/ganjoor-no/`) leaves out `SECURITY.md` on purpose (`tools/sync.sh`).
- There is no `LICENSE` file. The only licence mentioned is MIT, for part of the Hafez literary-device data (Raji et al., 2023); see [DATA.md](DATA.md).
- Security: no keys, tokens or `.env` files. No account, server, database, analytics or AI Studio bridge. The app calls only public services: `api.ganjoor.net`, `raw.githubusercontent.com/ganjoor/ganjoor-data`, jsDelivr and Google Fonts. Details in [SECURITY.md](SECURITY.md).

## Tech Stack

- Plain HTML, CSS and JavaScript, no build step and no framework (`index.html`, `app.js`, `styles.css`). Cache-busting by hand: bump `?v=` in `index.html`.
- SVG and HTML/CSS charts; Vazirmatn font from Google Fonts.
- Python 3 + shapely, only for the one-off `build-mideast.py` that made `mideast.json` from Natural Earth.
- Hosting: GitHub Pages through the site repo, which copies this repo's root every 6 hours.

## Where Data / Images Live

- **Live Ganjoor API** `https://api.ganjoor.net/api/` — poets, poems, recitations, metres, word counts, people, literary devices.
- **ganjoor-data open export** on GitHub (jsDelivr as fallback) — people, places, tags, device pairs, and the counts on the About page.
- **This repo:** `data.json` (hand-written teaching layer and timeline events), `mideast.json` (map shapes), `iran.svg`, `realm.svg` (map backgrounds), `favicon.svg`.
- Poet portraits load from `api.ganjoor.net`; nothing is stored here.
- Old versions of `app.js` are only in the git history; the `archive/` folder was removed on 2026-12-08.
- Full map of data to tools: [DATA.md](DATA.md).

## Live Link

https://maryamjaberi.github.io/ganjoor-no/

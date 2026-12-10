# Project Status — Ganjoor No (`ganjoor-no-new`)

Last verified: 2026-12-04 (by reading the files in this repo; the live site was not opened)

## What It Is

Ganjoor No (گنجور نو) is a Persian poetry reading site built on the public Ganjoor API, with data-visualization tools for looking at the whole corpus. It is a static single-page app (RTL, Persian UI) designed and built by Maryam Jaberi. It is not the official Ganjoor site. Its goal and final decisions are in [docs/project-brief.fa.md](docs/project-brief.fa.md).

## What Works Now

Pages and tools wired in the router (`render()` in `app.js`):

- **Reading**
  - Home `#/` (random poem, tool shortcuts)
  - Poets `#/poets`, poet page `#/poet/{id}`, works index `#/cat/{id}`
  - Poem `#/poem/{id}`: text, recitation player with verse-synced highlighting, tabs for music, reader comments, quotations (tazmin) and same-metre poems; "quiet room" reading mode
  - Search `#/search`, with the word counter built in (which poet used a word most)
  - My library `#/library` (bookmarks, notes, read poems; stored in `localStorage` on the device only)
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
- Error page with "retry" and an offline message (`failed()` in `app.js`).

The four page changes decided in the brief:

| Decision | Status in code |
|---|---|
| Remove "Fal-e Hafez" page | **Done** — `#/faal` redirects to home; no page left |
| Remove "two-layer reading" page | **Done** — `#/layers` redirects to `#/discover`; `data.json` reading layer is now unused (see `DATA.md`) |
| Merge poets timeline + contemporaries map | **Done** — listed as one tool "هم‌عصران" with two views (`#/tree`, `#/map`); still two routes and two page functions |
| Word counter inside search | **Done** — `#/words` redirects to `#/search`; word counts run inside `searchPage()` |

## What Is Half-Done

- **Pruning and merging in general** (brief: "extra things get pruned, every mergeable page gets merged") — open-ended; the four named changes above are done, no further list exists.
- **`data.json` teaching layer** — simple/symbolic meaning per verse (15 poems), `lexicon`, `forms`, `topics`, `roots` are not used by any page since two-layer reading was removed (per `DATA.md`). Keep, reuse or remove is undecided.
- **Remote branch `import/ganjoor-no-anonymous`** — an imported, anonymized variant (one commit, 2026-12-04). Compared with `main`: a newer `app.js` (cache-bust `v=47` vs `v=35`, ~1,300 more lines), a new `landing.html`, Maryam's name removed from the footer and meta description, its own `STATUS.md`; no `archive/`, `docs/` or `SECURITY.md`. Not merged; nothing here was changed. Whether to merge or drop it is Maryam's call.
- **No automated tests in this repo.** Tests run from the site repo (`maryamjaberi.github.io/tests/`). Last run recorded in README: 18 Nov 2026.

## Known Bugs / Security Notes

- README lists one open item from the last test run: a clear message when the Ganjoor server does not answer. The code now has a generic error page with retry (`failed()`); whether that closes the item was not re-tested.
- `build-mideast.py` header says `Run: python3 build_me.py` — wrong file name in the comment.
- `DATA.md` counts 242 poets; the site repo's test (`tests/flows.cjs`) expects "۲۴۶" (the live API count); the number in `DATA.md` is probably stale.
- The site repo's copy (`maryamjaberi.github.io/ganjoor-no/`) lacks `SECURITY.md`, `docs/viz-rules.fa.md` and `docs/claude-code-prompt.md`, so the copy is either filtered or behind.
- `LICENSE`: there is none in this repo. The only licence mentioned is MIT for part of the Hafez literary-device data (Raji et al., 2023), in `DATA.md`.
- Security: no keys, tokens or `.env` files found. `.gitignore` blocks key files. The app calls only public endpoints (`api.ganjoor.net`, `raw.githubusercontent.com/ganjoor/ganjoor-data`, jsDelivr, Google Fonts). No tracking or analytics (per `SECURITY.md`). User data stays in the browser's `localStorage`.

## Tech Stack

- Plain HTML, CSS and JavaScript, no build step and no framework (`index.html`, `app.js`, `styles.css`). Cache-busting by hand: bump `?v=` in `index.html`.
- SVG and HTML/CSS charts; Vazirmatn font from Google Fonts.
- Python 3 + shapely, only for the one-off `build-mideast.py` that made `mideast.json` from Natural Earth.
- Hosting: GitHub Pages through the site repo, which copies this repo's root every 6 hours.

## Where Data / Images Live

- **Live Ganjoor API** `https://api.ganjoor.net/api/` — poets, poems, recitations, metres, word counts, people, literary devices.
- **ganjoor-data open export** on GitHub (jsDelivr as fallback) — people, places, tags, device pairs.
- **This repo:** `data.json` (hand-written teaching layer and timeline events), `mideast.json` (map shapes), `iran.svg`, `realm.svg` (map backgrounds), `favicon.svg`.
- Poet portraits load from `api.ganjoor.net`; nothing is stored here.
- `archive/app-v3.js` … `app-v17.js` are old versions, not loaded.
- Full map of data to tools: [DATA.md](DATA.md).

## Live Link

https://maryamjaberi.github.io/ganjoor-no/

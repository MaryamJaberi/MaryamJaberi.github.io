@AGENTS.md

# Notes for Claude sessions in this repo

## Workplace Wellbeing Check (`wellbeing-check/`)

- After any commit that changes `wellbeing-check/` (the old addresses `psychology-wiki/orgsvc.html`, `daneshsara/wellbeing/orgsvc.html` and `daneshsara/psy/orgsvc.html` are redirects to it), run the `wellbeing-tech-docs` agent (`.claude/agents/wellbeing-tech-docs.md`). If it records a business impact, run `wellbeing-business-plan` next.
- Both agents keep their state in `docs/teamweather/docs-agents/state.json` in the private repo `daneshsara-private` and edit two Persian Claude Docs documents (links in that file).
- That state file holds business assumptions. It is private: never copy it into this public repo. If `daneshsara-private` is not attached to the session, ask Maryam to add it.
- Other sessions push to this repo too: always `git pull --rebase` before pushing.
- `nl-startup-expert` (`.claude/agents/nl-startup-expert.md`) keeps business-plan §8.4–8.5 (Dutch rules) current; re-verify after 1 Jan / 1 Jul or when a new service, hire, freelancer or country is added.
- `ip-protection-expert` (`.claude/agents/ip-protection-expert.md`) keeps §8.6 (IP) current. **Before pushing any new technical invention for `wellbeing-check/`, ask Maryam whether to file for protection first — publishing destroys patent novelty.**
- `strategy-leadership-expert` (`.claude/agents/strategy-leadership-expert.md`) keeps the strategy document (diagnosis, guiding policy, power map, negotiation sheets, delegation ladder, crisis playbook, decision journal) current. Run it after a gate condition is met or missed, after a pilot or partner conversation, and when a new partner, hire or market appears. That document and the simple guide carry **no numbers for time or money**; numbers live only in the business plan.
- **The command-room dashboard («اتاق فرمان») must always be current.** Any session that creates or materially changes a document, tool or open decision for this product updates the dashboard dataset in the same session (ids and steps under `dashboard` in `docs/teamweather/docs-agents/state.json` in the private repo `daneshsara-private`). Do not commit the dashboard's list to this public repo.

## Daneshsara Cinema, YouTube Shorts & UI/UX (`daneshsara/`)

- First read `video-standards/STANDARDS.fa.md` in the private repo `solonovate-studio`; the stricter rule wins.
- No video is uploaded, scheduled or replaced on YouTube before Maryam approves that exact file in the command room (`YOUTUBE_OS.md`, rule 10).
- **Always read `daneshsara/core/cinema/STYLE_BIBLE.md` before creating or planning any video, Short, episode JSON, visual scene, or interactive UI/UX page.**
- Follow the anti-repetition rule: never use the same art style, UI/UX system, color palette, Persian font pair, or sound bed on two consecutive videos or pages. Rotate across the 16 visual styles and 6 UI/UX systems (or introduce a fresh one), follow RTL Persian UX rules, and pair minimal music with matching tactile Foley SFX in videos.
- Treat `STYLE_BIBLE.md` as a living playbook: whenever you discover or invent a stronger visual style, UI/UX pattern, color combination, Persian typography pairing, or motion/pacing recipe, upgrade `STYLE_BIBLE.md` and log the addition in its `Upgrade Log`.

## Master Map of Science & Cross-Project Alignment (`SCIENCE_MAP_ALIGNMENT.md`)

- **Always read `SCIENCE_MAP_ALIGNMENT.md` before adding new cosmology, evolution, genetics, history, myth, or poetry pages.**
- Enforce the single-home rule (no duplicating `earth-through-time/`, `earth-through-time/tabar/`, `daneshsara/tabar/`, `iran-myth-atlas/`, or `ganjoor-no/`). Cross-project navigation uses only `daneshsara/core/universe.json` and the Shadow-DOM widget `daneshsara/core/universe-bar.js` (injected post-sync via `tools/sync.sh` for synced siblings).

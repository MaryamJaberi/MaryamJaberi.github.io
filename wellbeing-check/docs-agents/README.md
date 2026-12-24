# Documentation agents

Five agents keep the product documents current. The two that run most often are below; the other three (`nl-startup-expert`, `ip-protection-expert`, `strategy-leadership-expert`) are described in `CLAUDE.md`. Definitions: `.claude/agents/`.

| Agent | Keeps current | Runs |
| --- | --- | --- |
| `wellbeing-tech-docs` | Technical document: architecture, data model, privacy, future architecture, requirements forecast, ADRs, change log | after each change to `wellbeing-check/`, and on the daily scheduled run |
| `wellbeing-business-plan` | Business-plan document: nine scenarios (A to I), recommended path, finance, legal and risk, hypotheses | when the tech agent records a business impact, when a price or decision changes, when pilot results arrive |

The state file `state.json` is private: `docs/teamweather/docs-agents/state.json` in `daneshsara-private`. It holds the last reviewed commit, the document ids and the current business assumptions. The tech agent writes business impacts into `pending_business_impacts`; the business agent clears them.

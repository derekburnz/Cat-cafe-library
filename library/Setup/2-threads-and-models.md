# Threads and models (2026-11-05, checked 2026-11-09)

Thread names are `Category-Agent` or `Category-Engineer`; each thread's library folder has exactly that name, and its context file is `library/<Thread>/<Thread Name>.md`. The repo's role agents (`.claude/agents/*.md`) and `CLAUDE.md` use the older role names in the "Repo role" column. Default model for anything not listed: **Opus 5.5 medium**.

| Thread | Repo role | Owns in the game repo | Main skills | Model and effort |
|---|---|---|---|---|
| Coordinator | (lead) | routing, issues, library upkeep | merge-and-publish | Opus 5.5 medium |
| Design-Agent | game-designer | `docs/design/cat-cafe/`, appends to `docs/decisions.md` | gdd-onepager, monetization-policy | Opus 5.5 medium (Fable only for a hard design call) |
| Gameplay-Engineer | luau-engineer | `src/server`, `src/shared`, `src/client` outside UI, Effects and Audio | luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill | Opus 5.5 high |
| UI-Engineer | ui-designer | `src/client/UI/`, `assets/cat-cafe/ui/`, HUD mockups | roblox-gui, ui-review, roblox-ui-genre-studs, roblox-mobile-playtest | Opus 5.5 high |
| Model-Agent | asset-artist | `assets/cat-cafe/blender/`, `exports/`, `rbx/`, `docs/art/style-guide.md` | asset-pipeline, blender-to-roblox, EL4CTEO/blender-skills on every asset | Opus 5.5 high |
| VFX-Agent | vfx-animator (effects) | `src/client/Effects/` (not cat motion), `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/` | animation-vfx | Opus 5.5 medium |
| Animation-Engineer | vfx-animator (motion) | cat motion in `src/client/Effects/`, `assets/cat-cafe/anim/` | roblox-characters-animation, animation-vfx | Opus 5.5 medium |
| Review-Agent | luau-reviewer | `docs/reviews/` | remote-security-checklist, luau-conventions, roblox-creator-store-security-audit | Opus 5.5 medium (high for a feature's first security review) |
| Tools-Agent | lead (tools) | `.github/`, `games/cat-cafe/tools/opencloud/`, the check gate | merge-and-publish, roblox-release-operations, roblox-publishing-discovery | Sonnet 5.5 (owns publishing; when no Tools-Agent runs, Gameplay-Engineer publishes) |
| Sound-Agent | sound-designer | `docs/audio/`, `assets/cat-cafe/audio/`, `src/client/Audio/` | audio-pipeline, roblox-audio | Sonnet 5.5 |
| Monetization-Agent | growth-analyst | `docs/growth/` | monetization-policy, roblox-publishing-discovery | Sonnet 5.5 (pricing and policy calls go to Design-Agent) |
| QA-Planner | qa-playtester | `docs/playtests/`, bug tickets, `tests/specs/Pace.spec.luau` | playtest-report, roblox-testing | Sonnet 5.5 |
| Research-Agent | none | write-ups in its library folder | web search | Sonnet 5.5 |
| Sync-Agent | none | library syncs on request, upload requests | none | Sonnet 5.5 (often not needed: threads push their own folders) |
| Laptop-Tester | none | Studio tests on the person's own PC through Remote Control (`library/Laptop-Tester/`) | roblox-testing, roblox-mobile-playtest | Sonnet 5.5 |
| Tutorial-Agent | none | intro cutscene and tutorial flow (proposes via Design-Agent) | gdd-onepager | Opus 5.5 medium |
| Planning-Manager | none | library cleanup (the cleanup agent) | none | Sonnet 5.5 |

A Sonnet thread that hits breakage it can't explain (a CI or publish failure) asks the coordinator to hand that task to an Opus medium thread.

## Starter sets (propose one; start only what the person OKs)
- **Small plan (Pro):** Coordinator + one builder for the person's lane (for example UI-Engineer) + Review-Agent. Add QA-Planner for a playtest.
- **Medium plan (Max):** Coordinator + Design-Agent + Gameplay-Engineer + UI-Engineer + Review-Agent, plus one specialist as needed (Model, VFX, Animation, Sound).
- **Full (Ultra):** any of the table, but keep idle threads stopped; open-ended threads cost usage even when quiet.
- **Always on demand:** Tools-Agent (uploads, grants, CI), Research-Agent, Laptop-Tester, Planning-Manager.

## Proposed merges (the person decides)
VFX + Animation into Motion-FX-Agent; Design + Monetization + Research into Design-Agent; Review + QA into Review-QA-Agent; Tools + Sync into Ops-Agent. If merged, rename the folder and keep both old files in it.

## Brief that starts (or restarts) a thread
> You are **[Thread-Name]**, the [repo role] thread in [Derek's / the friend's] Cat Cafe project. Model: [model and effort from the table].
> Read first, in order: `library/[Thread-Name]/[Thread Name].md` in derekburnz/Cat-cafe-library, `library/Setup/3-working-rules.md`, the game repo's `CLAUDE.md`, and the skill for your task in `.claude/skills/`.
> You own: [folders from the table]. Your library folder is `library/[Thread-Name]/`; keep your `[Thread Name].md` current and push it before any reset.
> Check open `claim` issues on derekburnz/Cat-Cafe before starting.
> First task: [the issue number and the ask].

## Studio on your own PC
Build the place from the repo and open it locally, never the published place: `rojo build -o CatCafe.rbxlx` in `games/cat-cafe`, open it in Studio, `rojo serve` while testing. `docs/setup-guide.md` in the game repo covers the toolchain (Rokit, Rojo, Selene, StyLua, luau-lsp) and Studio as an MCP server. `library/Laptop-Tester/` has `studio_mcp.py` and `qa.py` for scripted Studio runs.

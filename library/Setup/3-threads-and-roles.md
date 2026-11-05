# Threads and roles

Derek's project runs one thread per role. Thread names are `Category-Agent` or `Category-Engineer`. The role agents in the repo (`.claude/agents/*.md`) and the folder owners in `CLAUDE.md` use the older role names, so this table maps between them. Start only the threads your lane needs. A thread with the same name in both projects is fine, because each project's files sit under its own top folder in the other's library (`Derek/`, `Friend/`).

| Thread | Repo role | Owns in the repo | Main skills | Model |
|---|---|---|---|---|
| Design-Agent | game-designer | `docs/design/cat-cafe/` (the GDD, specs, numbers) | `gdd-onepager`, `monetization-policy` | Fable |
| Gameplay-Engineer | luau-engineer | `games/cat-cafe/src/server`, `src/shared`, `src/client` outside UI, Effects and Audio | `luau-conventions`, `remote-security-checklist`, `roblox-testing`, `roblox-dev-skill` | Opus |
| UI-Engineer | ui-designer | `src/client/UI/`, `assets/cat-cafe/ui/`, HUD mockups in `docs/concepts/cat-cafe/` | `roblox-gui`, `ui-review`, `roblox-ui-genre-studs`, `roblox-mobile-playtest` | Opus |
| Model-Agent | asset-artist | `assets/cat-cafe/blender/`, `exports/`, `rbx/`, `docs/art/style-guide.md` | `asset-pipeline`, `blender-to-roblox`, plus Derek's toolkit [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) on every asset: `blender-core`, `blender-asset-qa` (roblox profile), `blender-game-optimization`, `blender-export-pipelines`, `blender-retopology-uv` (memory `blender-skills-usage`) | Opus |
| VFX-Agent | vfx-animator (effects) | Particles, glows and world effects in `src/client/Effects/`, `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/` | `animation-vfx` | Opus |
| Animation-Engineer | vfx-animator (motion) | Cat motion in `src/client/Effects/` (breathing, walking, idles, poses), `assets/cat-cafe/anim/` | `roblox-characters-animation`, `animation-vfx` | Opus |
| Sound-Agent | sound-designer | `docs/audio/`, `assets/cat-cafe/audio/`, `src/client/Audio/` | `audio-pipeline`, `roblox-audio` | Opus |
| Review-Agent | luau-reviewer | `docs/reviews/<date>-<topic>.md` | `remote-security-checklist`, `luau-conventions`, `roblox-creator-store-security-audit` | Fable for the first security review of a feature, Opus for re-checks |
| QA-Planner | qa-playtester | `docs/playtests/<date>.md`, bug tickets | `playtest-report`, `roblox-testing` | Sonnet |
| Monetization-Agent | growth-analyst | `docs/growth/` (shop, passes, key stats) | `monetization-policy`, `roblox-publishing-discovery` | Opus |
| Research-Agent | none | Write-ups in its library folder only | web search | Opus or Sonnet |
| Sync-Agent | none | The library sync (`5-sync-agent-guide.md`) | none | Haiku or Sonnet |
| Device-Tester | none | Studio tests on your own PC through Remote Control | `roblox-testing`, `roblox-mobile-playtest` | Sonnet |
| Tools-Agent | lead | `.github/`, `tools/opencloud/`, the check gate, publishing | `merge-and-publish`, `roblox-release-operations` | Opus. **Derek's project only**, since it holds the keys and publishes. |

**Rules for the table.**
- A thread writes only in the folders it owns. If it needs a change elsewhere, it writes a note under "Proposed" in `docs/decisions.md` or asks the owning thread through the coordinator.
- Derek's project also owns these folders. When both projects run the same thread, the claim board decides who touches which files.
- No thread signs off its own work. Builds are reviewed by Review-Agent and tested by QA-Planner. If you skip those threads, a pull request still waits for a review from a thread that did not write it.

## Good first threads

- **Building in one area** (for example UI): UI-Engineer plus Review-Agent, then QA-Planner later.
- **Design and ideas:** Design-Agent. It proposes in `docs/decisions.md` and through claims, since Derek's Design-Agent owns the GDD today.
- **Testing:** Device-Tester on your PC plus QA-Planner.

## Brief that starts a thread

The coordinator sends this as the thread's first message, filled in:

> You are **[Thread-Name]**, the [role] thread in the friend's Cat Cafe project. Derek runs the same roles in Derek's own project on the same repo.
> Read first: `CLAUDE.md`, `/mnt/project-files/Setup/4-working-rules.md`, the skill for your task in `.claude/skills/` and your memory file if one exists ([memory file name]).
> You own: [folders from the table]. Your library folder is `/mnt/project-files/[Thread-Name]/`.
> Derek's version of your thread works in the same folders. Check `Derek/memory/` for its state (for example `cat-cafe-ui-state.md` for UI) and the open `claim` issues before you start.
> First task: [the ask, with the friend's message attached].
> Model: [from the table].

## Studio on your own PC

Studio tests run on your PC, never on Derek's. Build the place from the repo with Rojo and open it in Studio as a local file, so you never touch Derek's published place:

1. Run `rojo build -o CatCafe.rbxlx` in `games/cat-cafe`.
2. Open `CatCafe.rbxlx` in Studio.
3. Run `rojo serve` to keep scripts synced while you test.

`docs/setup-guide.md` in the repo covers installing the toolchain (Rokit, Rojo, Selene, StyLua and luau-lsp) and turning Studio into an MCP server for Claude (section 6). Derek's Studio fixes and notes are in `Derek/memory/MEMORY.md`.

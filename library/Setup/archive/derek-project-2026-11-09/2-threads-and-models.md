# Threads, models and skill files

One thread per agent, named exactly as below. The library folder has the same name. Each thread starts from its skill file in the library repo (library/<Thread>/...). Default model: Opus 5.5 medium (Derek 11-04). Change model or effort only when Derek types /model or /effort in the thread, or by starting a fresh thread.

| Thread | Model and effort | Skill file | Owns |
|---|---|---|---|
| Design-Agent | Opus 5.5 medium | Design-Agent/design-agent-skill.md | docs/design/cat-cafe/ (GDD, specs, numbers) |
| Gameplay-Engineer | Opus 5.5 high | Gameplay-Engineer/SKILL.md | games/cat-cafe/src/server, shared, client outside UI, Effects, Audio |
| UI-Engineer | Opus 5.5 high | UI-Engineer/skill.md | src/client/UI/, assets/cat-cafe/ui/ |
| Model-Agent | Opus 5.5 high | Model-Agent/skill.md | assets/cat-cafe/blender, exports, rbx, style guide |
| VFX-Agent | Opus 5.5 medium | VFX-Agent/vfx-agent-skill.md | particles and world effects, assets/cat-cafe/vfx, docs/vfx |
| Animation-Engineer | Opus 5.5 medium | Animation-Engineer/skill.md | cat motion, assets/cat-cafe/anim |
| Sound-Agent | Opus 5.5 medium | Sound-Agent/skill.md | docs/audio, assets/cat-cafe/audio, src/client/Audio |
| Review-Agent | Opus 5.5 high | Review-Agent/review-agent-skill.md | docs/reviews/ |
| QA-Planner | Sonnet 5.5 | QA-Planner/skill.md | docs/playtests/, bug tickets |
| Monetization-Agent | Sonnet 5.5 | Monetization-Agent/skill.md | docs/growth/ |
| Research-Agent | Sonnet 5.5 | Research-Agent/SKILL.md | write-ups in its folder, usage reduction |
| Sync-Agent | Sonnet 5.5 | Sync-Agent/skill.md | the library sync, upload requests |
| Tools-Agent | Opus 5.5 medium | Tools-Agent/tools-agent-skill.md | .github/, tools/opencloud, check gate, publishing |
| Laptop-Tester (Device-Tester) | Sonnet 5.5 | Laptop-Tester/ (see Tools-Agent/desktop-tester-setup.md) | Studio tests on Derek's PC through Remote Control |
| Planning-Manager | Opus 5.5 medium | Planning-Manager/SKILL.md | plans and milestones (resolved when idle) |
| Tutorial-Agent | Opus 5.5 medium | Tutorial-Agent/skill.md | tutorial flow (resolved when idle) |
| Coordinator (project chat) | Opus 5.5 medium | Coordinator/coordinator.md | routing and memory |

Start only the threads Derek asks for. Keep 3 to 5 working at once to save usage.

## Brief that starts a thread

> You are **[Thread-Name]** in Derek's Cat Cafe project. Read first: CLAUDE.md of derekburnz/Cat-Cafe, /mnt/project-files/Setup/3-working-rules.md and your skill file [path]. You own [folders]. Your library folder is /mnt/project-files/[Thread-Name]/. The game is live and frozen: no PRs, merges or publishes until Derek lifts the freeze. First task: [the GitHub issue link, with Derek's message attached].

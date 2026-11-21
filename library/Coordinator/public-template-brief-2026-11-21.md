# Brief: build Derek's Roblox game starter template from this library

You are running in the Claude desktop app. Derek added his private library repo as a local folder: he downloaded it from GitHub as a ZIP and unzipped it, so you have files on disk but no git and no GitHub access. The library holds everything his project for one Roblox game (Catch a Cat Cafe) learned.

Your job is to turn it into a clean, game-neutral starter template. This template is mainly for Derek himself: he will start every future Roblox game from it. Secondarily he may make it public and share it with friends. When a new project starts, the template repo is attached to a new Claude project and the owner types "setup". They get the same working setup Derek built: the agent threads, the skills, the review and publish pipeline, the rules, his working style and the growth and video playbooks. None of the facts from the old game come with it.

Derek wrote this goal himself. This brief was written by the Claude thread that kept his library in order, so it names the real files to draw from. Make reasonable choices without stopping to ask. List every choice you made at the end of your output, so Derek can check them in one place.

## Who the finished repo is for

The main reader is Derek starting his next game. He knows networking and Linux, but not much Luau or Roblox Studio, so the setup should keep explaining Roblox concepts the first time they come up. Sometimes he will have a game idea and sometimes not. A friend reading it later should also be able to follow it, so nothing may depend on knowing the old project. Both will run the same kind of Claude project Derek used:
- A project chat with a coordinator Claude.
- One thread per agent role.
- A shared files folder.
- Project memory.
- Remote Control into their own PC for Studio work.

The starter repo has to do two things. It must teach Claude what to do when the person says "setup". It must also give each agent a clean starting file to work from.

## What the finished repo must contain

This is Derek's list, with notes on what each item means.

1. **A `.gitignore`.** The library already has one: `.pyc`, `__pycache__`, `.DS_Store` and `Thumbs.db`. Add the usual Roblox and Blender noise too, such as `*.rbxl.lock`, `*.blend1` and `sourcemap.json`. Keep it short.

2. **A `README.md`** that does three jobs:
   - **For the person:** what this repo is, what they need first (a GitHub account, Roblox Studio on a PC, a Claude plan with projects) and how to start: attach the repo to a Claude project and type "setup".
   - **For Claude on "setup":** a numbered list it follows. Model it on Derek's rebuild guide in this library's `README.md`, section "If you are the coordinator of a new project, do this". That guide is the proven shape: paste project instructions, seed memory, copy role folders to the shared folder, create threads with the person's OK, recreate scheduled tasks, connect Studio, then tell the person what is done and what waits on them.
   - **For later:** the roster table (each agent, its model and effort, what it owns, when it runs) and a "what is where" table of the repo.

   The setup steps must handle a person with no game idea. In that case Claude starts with the Planning agent before anything else, and the game repo is made only once there is a one-page design.

3. **An issue template.** Make it game-neutral. Start from the library's `.github/ISSUE_TEMPLATE/upload-request.yml` and from the forms Derek's game repo used, which `memory/files-2026-11-21/` and the game repo's `CLAUDE.md` rule 15 describe:
   - A "Task" form with an area label.
   - A "Claim work" form for files shared between two projects.
   - Area labels: `ui`, `animation`, `gameplay`, `model`, `sound`, `vfx`, `store-art`, `tools`, `qa`, `design`, plus `needs-owner` (Derek's was `needs-derek`).

   Put the forms where they will work in the game repo that setup creates (see item 6). Also keep a copy at the starter repo's own `.github/ISSUE_TEMPLATE/` if that helps people report problems with the template itself.

4. **A `library/` folder** with one folder per agent:
   - Each folder holds that agent's starting md file, named the way Derek's are: `library/<Thread>/<Thread Name>.md`, with hyphens turned into spaces, for example `library/Growth-Agent/Growth Agent.md`.
   - The Coordinator is included, with its own md file that works as its skill: routing table, top rules, idle check and how to start threads.
   - Each agent's helper agents sit inside its folder, each with its own starting md. Examples: `library/Growth-Agent/Monetization-Agent/Monetization Agent.md` and `library/Growth-Agent/Research-Agent/Research Agent.md`.
   - A new **Planning-Agent** goes in, for people who have not picked a game idea yet.
   - Each agent's model and job must be stated the same way in three places: the README roster, the Coordinator md and the agent's own md.

5. **A `library/Setup/` folder** with the general working rules and a starter project-instructions text and memory seed. Derek's are `library/Setup/0-project-instructions.txt`, `1-coordinator-guide.md`, `2-threads-and-models.md`, `3-working-rules.md`, `4-library-and-sync.md` and `memory-seed/MEMORY.md`. These are the best starting point, once stripped.

6. **A starter game repo folder.** This item is not on Derek's list, and I recommend adding it. Derek asked for "the same skills/tools", and in his setup those live in the game repo, not the library. Without them a new game gets the threads but none of the know-how.

   Add a folder such as `starter-game-repo/` that setup copies into the person's new game repo. It holds:
   - A `CLAUDE.md` with studio rules, made from the game repo's `CLAUDE.md`. Its text is in this library's memory and setup files. The original is the public repo `derekburnz/Cat-Cafe`, if you can reach it.
   - `.claude/agents/` and `.claude/skills/`. Copy them from `library/Sync-Agent/repo-mirror/agents/` and `library/Sync-Agent/repo-mirror/skills/`.
   - The issue forms and the label list.
   - A Rojo layout (`default.project.json`, `src/server`, `src/client`, `src/shared`).
   - `rokit.toml`.
   - The check gate script: rojo sourcemap, luau-lsp, selene and stylua.
   - A publish workflow outline that uses Roblox Open Cloud with the key held as a GitHub Actions secret.

   Where you cannot see the original file, write a clean minimal version and say so in your list of choices. Do not invent features you cannot justify.

## What to keep

Keep everything that would help any Roblox game made by a small team with Claude agents. For each piece, explain the reason in the starter file, because that is what lets future Claudes use judgment instead of copying rules blindly.

**The working model:**
- One coordinator plus role threads.
- Every ask becomes a GitHub issue with an area label, and work is claimed before it starts.
- One feature per branch and PR.
- Review by a separate agent before merge, because no agent signs off its own work.
- Auto-merge once review passes.
- Merges to main publish to Roblox from GitHub Actions.
- New features ship behind live on/off switches (Derek's LiveFlags and `flags.yml`). They go on as soon as they publish, and the off switch stays for instant rollback.
- Servers are never restarted unless the owner says so.
- Threads never sit idle while issues are open: they park what is stuck and take the next issue.
- Deliverables go to the shared folder and the library, so nothing lives only in a chat.

The sources are `library/Setup/3-working-rules.md`, `memory/project-instructions.md` and `library/Coordinator/Coordinator.md`.

**The rules that protect players and the owner.** Keep these as general rules:
- Server authority and remote validation (skill `remote-security-checklist`).
- Monetization policy for paid random items, with odds always shown and no dark patterns for a young audience (skill `monetization-policy`).
- Original IP only.
- Creator Store assets scanned for scripts before use.
- Secrets only in environment variables or GitHub secrets, never in files, chat or memory.
- Uploads owned by the group, not a person: see memory `user-owned-images-trap-2026-11-18.md`.
- Tutorial rules: the player taps every step (dim plus arrow), no menu opens by itself and every tutorial change ships behind an off switch. See `tutorial-skips-2026-11-20.md` and the Design-Agent md.

**The skills.** Keep all of `library/Sync-Agent/repo-mirror/skills/`, with these conditions:
- The third-party ones are MIT and listed in `skills/THIRD_PARTY.md`. Keep each one's `LICENSE` and keep `THIRD_PARTY.md`, because a public repo must keep those notices.
- About 23 skill and agent files mention the old game or its owner. Rewrite those parts to be general. Do not rewrite the third-party skills; they should already be clean. If one is not, note it rather than edit it.
- Keep the agent definitions in `repo-mirror/agents/` (game-designer, luau-engineer, luau-reviewer, qa-playtester, ui-designer, asset-artist, vfx-animator, sound-designer, growth-analyst), made game-neutral.

**The hard-won lessons.** These are in `memory/files-2026-11-21/`. Turn the general ones into a short "known traps" section in the relevant agent md or in `Setup/3-working-rules.md`. Good examples:
- Luau's 200 local variable limit per function (`luau-200-locals-limit.md`).
- A UIGradient on a text label tints the text too (in `MEMORY.md`).
- SurfaceGui axes (`surfacegui-top-axes.md`).
- The beam texture trap.
- The stylua vendor trap.
- CI and Actions traps, and stuck required checks (`ci-and-actions-traps.md`, `ci-stuck-required-checks.md`).
- Analytics custom event caps (`analytics-custom-event-cap.md`).
- Never resetting a one-branch thread to main while its PR is open (`one-branch-reset-trap.md`).
- PC recording and capture tips.
- Never saving the QA place and never joining live servers for tests.

Leave out lessons that only make sense for the old game's features.

**The growth playbook:**
- How Roblox Home recommendations work and what moves them: tap rate on the icon, quitting in the first minute, quitting between 1 and 3 minutes and the icon and thumbnails. Sources: `library/Growth-Agent/video-research-2026-11-16/` (it has an index file), `library/Growth-Agent/research/`, `home-recs-*` folders and memory `home-recs-2026-11-20.md`.
- How to set up funnels with analytics events. Sources: `funnels-2026-11-20/` and `funnel-tracking-changes.md`.
- How to run a benchmark and a go or no-go read. Use `library/Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md` and `go-no-go-2026-11-19/` as the format only. Replace the numbers with blanks, but keep the "typical game" reference column if its source is a public Roblox benchmark. Say where the number came from.
- How to read A/B tests.
- How to write store copy and event cards.
- Ads basics. `library/Coordinator/roblox-sponsored-ads-bidding.png` and the `ads-*` folders hold the method. Keep the method and drop the spend and results.

**The video playbook.** Derek specifically wants this kept:
- **Reels study:** `library/Growth-Agent/reels-study-2026-11-21/README.md` gives the format rules for short videos, plus the trial reels and keyword captions advice.
- **Story video kit:** `library/Growth-Agent/story-kit-v3/` (`tools/assemble.sh`, `src/kokoro_voice.py`, `src/revoice.py`) and memory `social-video-v3-process.md`. This is the open-with-a-trend-line story format, the end card with the icon plus a join line, and captions made of the game name, link, a few plain search words and tags.
- **Video tools:** `library/Motion-FX-Agent/video-tools/`, with `story-clips/story.py`, `page-video-2026-11-19/cut.sh` and `social-clips-2026-11-19/shot-list.md`.
- **Game page video rules:** real gameplay, no on-screen text, smooth takes (in `MEMORY.md`).
- **Buffer posting workflow:** the person approves every push.

Ship the scripts as tools with a short README each. Check each script for hard-coded paths, game names or keys and make them parameters. Do not ship any rendered video, voice file, picture or zip from the old game.

## What to strip

Strip everything specific to Catch a Cat Cafe and to Derek's accounts and machines. A new game must not inherit any of it, and some of it is private. That includes:
- The game's name and every working title (Catch a Cat Cafe, Cat Cafe, purr-pot), the slug `cat-cafe` and code names like `CatCafe*`. Paths such as `games/cat-cafe/` become a placeholder like `games/<game-slug>/`.
- Every feature, area, cat, item, event and switch name from the game: Moonstag, Picnic Party, Park, Alleyway, Mystic Pool, Snowglobe Village, Cherry Blossom Grove, Harvest Hollow, DragonKeep, Rank Up tiers, rankTapLook and so on. Keep a switch only as an example of the method, with a made-up neutral name.
- All ids: the place id, the universe id, the group id and group name (Creampuff Games), asset ids, thread ids (`cmsg_...`), session ids, run ids, commit SHAs, PR and issue numbers (every `#1234`) and Remote Control environment ids.
- All dated facts, numbers and results: funnel percentages, D1 and D7, playtime, ad spend, benchmark stamps, scheduled task times, and the folder names with dates in them. A starter folder holds a template, not a log.
- Derek's personal and account details:
  - His GitHub username, email and Roblox group. His time zone can become a setup question ("what time zone are you in?") with ET as the default.
  - His machine names and paths, such as DESKTOP-DFOGFG7 and `C:\Users\Derek\...`. Setup should ask for the PC name and game folder instead.
  - His accounts and logins: Roblox, Creator Hub, Buffer, social and ads. Keep the rule that Claude never types passwords or codes and uses the owner's signed-in browser only when the owner says so.

**What to keep from Derek himself.** Because the template is mainly his, keep his general working preferences and studio rules as the defaults, written as "owner preferences" that setup confirms in one question (so a friend can change them):
- Answer first, in plain short words.
- No emojis, no dashes and no Oxford commas.
- Lists only when asked.
- No decision cards in the project chat: plain text options with a recommended pick.
- No new threads unless the owner says so in their own words.
- Never stop: threads keep working through open issues and PRs, park what is stuck and take the next one.
- Auto-merge every PR once Review-QA passes it.
- Publish silently, and never restart servers unless the owner says so.
- A switch goes on the same hour its PR publishes, and off switches stay for rollback.
- Every tutorial change ships behind an off switch.
- Studio runs only on the owner's PC through the Sync agent.
- Original IP and young-audience rules.
- Buffer and social posts go out only on the owner's say.

Strip only the things tied to the old game, its dates and its accounts.
- The friend collaborator, the second project and the `friend/` branch rule. You may keep a general "two projects share one repo" section as an option, with no names.
- Secrets. The library is meant to hold names only, never values, but scan anyway:
  - Keep the secret names as a list the person must create themselves: `ROBLOX_PUBLISH_KEY` (or a neutral name like `ROBLOX_OPEN_CLOUD_KEY`) and `ROBLOX_GROUP_KEY`.
  - Keep the repo variables `AUTO_PUBLISH` and `AUTO_RESTART` and what each does.
  - Explain how to make an Open Cloud key with the right scopes, without any value.
- Everything in `library/Derek-uploads/`, `library/Archive/`, `memory/archive/`, every `archive/` and `handovers/` subfolder, `key-stats-private/`, and all pictures, zips, videos and `.tgz` files.

## The agents to set up

This is the roster I recommend. Change it if you see a better split, and explain why. Derek's roster and reasons are in `library/Setup/2-threads-and-models.md`. The models available are Fable 5.2 (most capable, most expensive), Opus 5.5, Sonnet 5.5 and Haiku 5.5. Derek's rule of thumb, from the game repo's `CLAUDE.md` rule 11, is: Fable for design, architecture and hard bugs; Opus for building; Sonnet or Haiku for chores. Write the model and effort for each agent and the reason, so a person on a smaller plan knows what to downgrade first.

| Agent | Model | Job | Helper agents inside its folder |
|---|---|---|---|
| Coordinator | Opus 5.5 medium | Project chat, turns asks into issues, routes work, keeps threads moving, idle check | none |
| Planning-Agent (new) | Fable 5.2 high, only while planning | Helps a person with no idea find one, then writes the one-page design (skill `gdd-onepager`) and the first milestone plan | Idea-Research |
| Design-Agent | Opus 5.5 medium (Fable for hard calls) | Specs, economy, tutorial, UI looks, decisions log | Tutorial-Agent |
| Gameplay-Engineer | Opus 5.5 high | All Luau code, UI wiring, CI, publish and switch workflows | UI-Engineer, Tools-Agent |
| Review-QA-Agent | Opus 5.5 medium | Reviews every PR at its head, arms auto-merge, test plans, playtests | Review-Agent, QA-Planner, Device-Tester |
| Motion-FX-Agent | Opus 5.5 medium | Effects, animation, sound, video tools | VFX-Agent, Animation-Engineer, Sound-Agent |
| Model-Agent | Opus 5.5 high | Blender models, areas, icons, store pictures | none |
| Growth-Agent | Sonnet 5.5 (Opus for big reads) | Stats, funnels, benchmarks, store copy, icon tests, social video plan | Research-Agent, Monetization-Agent, Social-Video-Agent |
| Sync-Agent | Sonnet 5.5 | Studio on the person's PC through Remote Control, library and memory sync | none |

There is a name clash to watch. Derek's old `Planning-Manager` (inside `library/Sync-Agent/`) was a sync and housekeeping role, not game planning. Do not reuse its content for the new Planning-Agent.

Each agent md should be short and fit a fresh start. A good shape is:
1. Role and lane, with the folders it owns.
2. Model and when to switch.
3. What to read first.
4. How it takes work (issues, claim, branch, PR, review).
5. Known traps.
6. Which skills it uses.

Derek's current files hold months of dated sections. Draw the lasting rules from them and leave the history behind.

## How to work, given the budget

Derek is paying for this run from a fixed API credit, so be economical. The repo is a local unzipped folder, so read files from disk; there is no git history to search.
- Do not read every dated folder.
- Read these in full: `README.md`, `library/Setup/*`, `memory/project-instructions.md`, `memory/project-memory.md`, `library/Coordinator/Coordinator.md`, `library/Coordinator/scheduled-tasks-2026-11-21.md`, each role md, `library/Sync-Agent/repo-mirror/` and the growth and video sources named above.
- Read the topic files in `memory/files-2026-11-21/` by name when a name looks general: lane, trap, process, policy or checklist.
- Skim dated folders only to find a method worth keeping.

## Where to put the output

Build the template in a new folder next to the library folder (a sibling, not inside it), named `roblox-game-template`. Do not change anything inside the library folder. If you cannot write outside the library folder, use `roblox-game-template/` at the library's top level instead and say so.

You cannot push to GitHub, and you should not try. When you are done, tell Derek in a few plain lines how to upload it as a new repo:
1. On github.com, create a new empty repository (private for now; he can make it public later).
2. On its empty page, choose "uploading an existing file", drag in everything inside `roblox-game-template/` (including `.github` and `.gitignore`; turn on showing hidden files if they don't appear) and commit.
3. Or, with Git installed: `git init`, `git add .`, `git commit -m "Starter template"`, `git remote add origin <new repo URL>`, `git push -u origin main` from inside the folder.
4. Optionally, mark it as a template repository in Settings, so each new game can start with "Use this template".

## Final scrub before you finish

Run these checks over `roblox-game-template/` and fix every hit, or explain why one is fine.
1. Search, ignoring case, for: `cat cafe`, `catcafe`, `cat-cafe`, `purr`, `derek`, `burnz`, `creampuff`, `moonstag`, `gmail`, `DESKTOP-`, `C:\Users`, `cmsg_`, `cse_`, `env_`, `session_`. Also search for `friend` and keep only general uses (such as sharing the template with friends), never the old collaborator rules. In the template, call the person "the owner", not Derek.
2. Search for:
   - Any run of 9 or more digits (place, universe, group and asset ids).
   - Any `#` followed by 3 or more digits (PR and issue numbers).
   - Any 7 to 40 character hex string that looks like a commit SHA.
   - Anything that looks like a key or token: `ghp_`, `sk-`, `Bearer`, long base64 strings.
3. List any image, video, archive or binary file left in the folder. There should be none unless you made it new and neutral.
4. Confirm every third-party skill folder still has its `LICENSE`, and that `THIRD_PARTY.md` is present.
5. Read the README once from top to bottom as someone with no memory of the old project would. Then follow the "setup" steps in your head with a person who has no game idea, and check that nothing points to a file that does not exist.

## What to send back

Reply with:
- Where the output is.
- The file tree.
- The result of each scrub check.
- The list of choices you made, one line each.
- Anything you could not do and why.

Keep the reply short and plain. The files hold the detail.

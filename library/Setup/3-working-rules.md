# Working rules for every thread

The studio rules in `CLAUDE.md` come first; they load in every thread. These are the habits on top that both projects settled on (updated 2026-11-05 for one shared library on `main`).

## Current top rules (2026-11-17; these win over anything older below)

- SILENT PUBLISH, ONE RESTART ON DEREK'S WORD (set by Derek 2026-11-18 23:27 UTC, "just finish all prs and issues and do one restart when I say so" and "can push it silently for now"): finish all open PRs and issues; publish every build silently with no restart and no warned shutdown; do exactly one restart, only when Derek says so. Switches still go on as soon as their PR merges, one at a time. This overrides RESTARTS ON TIME below until Derek says otherwise. Update 2026-11-18 23:48 UTC (Derek): "continue working through all issues and prs just publishing when done no need to wait (dont restart servers)": publish each PR as it is done, never restart servers.

- SWITCHES ON RIGHT AWAY, NO STAGGERING (set by Derek 2026-11-18 23:04 UTC, "push them out asap" and "save smth to memory or instructions so this doesn't happen again", after a Studio recording hour went unused waiting for his OK): a switch goes on the same hour its PR publishes. No 2-hour spacing and nothing pushed to the next day. Studio checks and PC recording run right away, and work is never held for Derek's OK on a preview unless he asked to see it first. When Derek hands over PC time, use all of it.

- **RESTARTS ON TIME, NEVER WAIT FOR DEREK (Derek 2026-11-17 20:17 UTC):** the team runs every update and server restart itself at its scheduled time. Never wait for Derek to start a restart, approve a step or confirm. Gameplay-Engineer owns the restart: starts it on time, records CCU before and after, swaps the game name and description, posts the group announcement and runs the after-restart events. Go with your own recommendations and make assumptions where needed. This overrides "restarts are started by hand" below.
- **ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC):** every thread always keeps working on issues and PRs. When stuck on anything (Derek, Studio, the PC, a build, review), park it with the coordinator in one line and immediately take a different open unclaimed issue or PR in any lane. Never wait for Derek. Never end a turn while open work remains.
The authoritative text is `memory/project-instructions.md` (word for word from the Project's instructions) and `memory/project-memory.md`. In short:
- **SLEEP MODE** (Derek 2026-11-15 01:38 UTC, every time he says he is going to sleep): every thread keeps working through issues and PRs, parks anything stuck and takes another issue, makes assumptions, and acts on our recommendations without waiting for his OK.
- **TOP RULE, NEVER STOP** (2026-11-14 11:42 UTC): no thread idles while any issue or PR is open; park stuck work with the coordinator and take the next open item in any lane.
- **ALWAYS ARM** (2026-11-14 21:42 UTC): turn on auto-merge (merge commit) for every PR that passed Review-QA, without asking.
- **MANDATORY PUBLISH BEFORE RESTART** (2026-11-14 21:51 UTC): every update is published and confirmed live at least 90 minutes before its restart; if CI or the publish is queued, cancel queued PR checks and dispatch `publish.yml` on main by hand. Publishes are silent (`AUTO_PUBLISH` true, `AUTO_RESTART` never set); restarts are started by the team on schedule (see the top rule), each with an in-game event announced in the warning.
- **Publishing now:** main publishes itself after every passing merge (new servers only, about 20 minutes). This replaces the 2026-11-09 "publish all at once" rule below.
- **#1 RULE:** the coordinator starts no new thread unless Derek says so in his own words. No decision cards in the project chat (a press opens a reply thread).
- **Attachments:** a post that says "here is" a picture carries the file in `attached_outputs` from `/mnt/project-files`.
- **Derek's machines:** since 2026-11-14 he works on his laptop (`C:\Users\Derek\Documents\cat-cafe`); the old PC folder is mirrored in `library/PC/`, laptop QA pictures in `library/Laptop/`.

## Working with the person

- **Track progress.** Post a checklist when you start and update it as steps finish. The person can't see you working.
- **Write short replies.** Reply with results, blockers or questions, and lead with the answer. Anything longer than about fifteen lines goes in a file in your folder, linked by its path.
- **Never stall.** When the person is away, keep working on everything that doesn't need them and park the question.
- **Queue rule.** A new ask from the coordinator goes to the bottom of your queue unless it says urgent.
- **Ask once.** Get a yes first for anything that can't be undone, such as deleting files, changing live settings or a message outside the project.

## Threads

- **Names.** Threads are named `Category-Agent` or `Category-Engineer`, and each thread's library folder has exactly the same name.
- **No new threads without asking.** The coordinator asks the person before starting a thread, unless the person says to create one, and routes work to the thread that owns it (Derek's rule, 2026-11-01).
- **Fresh context.** When your task is done or your context is large, update `library/<Thread>/<Thread Name>.md` (open work, decisions, tools and processes, gotchas, hand-offs), push it, then reset or restart from it.
- **Models.** Use the model and effort for your thread in `2-threads-and-models.md`. Default Opus 5.5 medium.
- **Explain Roblox concepts** the first time they come up (CLAUDE.md rule 14).

## Code and pull requests

- **One feature per branch and pull request,** with a test plan in the description. Branch names start with `friend/` in the friend's project and `claude/` in Derek's.
- **Check the claim board first.** Before a feature, list open `claim` issues on `derekburnz/Cat-Cafe`. If one from the other project names your files or feature, leave them alone and comment on the issue.
- **Two Claude projects work this game (Derek, 2026-11-15 01:46 UTC: "make sure that you don't accidentally start working on one of the issues they claimed and they will do the same").** Before taking any issue: check that it has no `claim` label and no open PR from anyone else (search open PRs for `#<n>`, and read the issue's last comments for who is on it). Then add the `claim` label yourself and comment which project and thread took it. Never work an issue, branch or PR that the other project claimed or opened; comment on it instead if you need something. Each project keeps its own branch prefix (`claude/` for Derek's first project; the new project picks a different one, such as `friend/` or its own, and says so in its first claim comment).
- **Open a claim** with the Claim work form for work that needs more than one pull request or touches shared files: `src/shared/Config.luau`, `src/shared/Remotes.luau`, `Services/DataService.luau` and the GDD. Close the claim when its last pull request merges. A one-PR change inside your own folders needs no claim.
- **Start from the latest main** and merge main in again before the final checks. Both projects merge many pull requests a day.
- **The gate.** Run `games/cat-cafe/check.sh` where you can (rojo sourcemap, luau-lsp, selene and stylua). CI runs it on every pull request. In a cloud thread: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>`; StyLua 2.1.0 via `npm i @johnnymorganz/stylua-bin@2.1.0`, only on `src`. CI's luau-lsp is stricter than cloudcheck. More in `memory/cloud-session-tooling-limits.md`.
- **Review.** Review-QA-Agent checks every build and plans the playtest (Standing QoL checklist in its file). No thread signs off its own work.
- **Merge.** After the review findings are addressed, turn on GitHub auto-merge with a merge commit. Use the `automerge` label only when GitHub refuses, and report the merge to the person.
- **Save version bumps.** A pull request that raises `ProfileSchema.VERSION` says so in its first line, so Derek's publish restarts the servers. Bumps collide easily, so claim `DataService.luau` first.
- **Publishing (superseded 2026-11-14, see the top).** Derek published all at once (2026-11-09): when everything doable is merged, QA checks, then one publish with a server restart. Only merge what is ready to ship. Don't dispatch `publish.yml`, `restart-servers.yml` or upload workflows unless the coordinator asks (Gameplay-Engineer runs them).
- **Studio** runs on your own PC with a local place built by Rojo (see `2-threads-and-models.md`). Never edit a Rojo-managed script inside Studio.

## Files

- **Deliverables are files** in `library/<Thread-Name>/` of `derekburnz/Cat-cafe-library`: write-ups, sheets, previews and clips. Update the file rather than making a new one. How to push: `4-library-and-sync.md`.
- **Artifacts are allowed, never on their own** (Derek, 2026-11-02). An artifact or Claude Doc can present the work. Its content, or an export of it, also goes in your library folder as a file. When you update the artifact, update the file too.
- **Attachments.** Keep only the ones you are using and move the rest into your folder.
- **No copies of repo files.** Link to the repo instead.
- **Write only in your own library folder.** Read the others freely. Don't delete in normal work; the cleanup agent does that with the person's OK.
- **Upload requests.** If you need newer files from Derek's project than the copy you have:
  1. Open an issue on `derekburnz/Cat-cafe-library` with the Upload request form: whose files, which folders and a link to your claim.
  2. Work on something else until it closes.
  3. The owner pushes the files to `main` and closes it.
- **Big files.** GitHub refuses files over 100 MB; keep renders and clips under 95 MB.

## Memory

- **Save as you learn.** Save lasting facts to project memory in the turn you learn them: one file per subject with frontmatter, plus a line in `MEMORY.md`.
- **Skip what the repo already records,** such as code structure or merged changes.
- **Write for both projects.** Shared memory lives in the library's `memory/`, so write it so either project can read it. Never save secrets.

## Rule 29: memory and instructions live in the library too (Derek, 2026-11-11)

Project memory is on in every Project. Whenever the project memory or the project instructions change, copy both word for word into `derekburnz/Cat-cafe-library` as `memory/project-memory.md` and `memory/project-instructions.md` (Sync-Agent does it, from the coordinator's copies). Never save secrets in either.

## NEVER STOP (Derek, 2026-11-11)

Threads never sit blocked and never wait for Derek to say "continue". Finish a task, then take the next open issue you can do, in any lane. A question for Derek goes to the coordinator as one short plain line (he reads on a phone) or a decision card, never a long "blocked" message. Keep working on the recommended option while waiting.

## Derek's standing rules (2026-11-09)

Full text: `memory/cat-cafe-standing-rules-2026-11-09.md`. These win over older notes.
- **Restart publishes** wait for at least 20 restart-needing changes, except a wave announced ahead (2026-11-09 23:00 UTC). No-restart merges go live as normal.
- **Ads** by name; keep at least 8 running while learning. **Ad images:** one big subject, 3 to 4 huge high-contrast words, checked at about 150 px wide. Pictures and ads almost always show a cooler cat, a Legendary or Mythic (for example a legendary ninja).
- **OWNER_KEY** (repo secret) has full Open Cloud scope: always try it when the publish key lacks a scope (Derek, 12:20 UTC). Workflows using it stay manual-dispatch only; never print it.
- **Cats and areas:** check the existing model format against earlier ones before building.
- **What's new board** refreshed every 20 to 50 merges. **Daily report** at 10:45 UTC with PNG stats and a separate funnels summary.

## Safety and content

- **Secrets** (keys, tokens, passwords) stay in environment variables. Never put them in files, memory, chat or the repo.
- **The game repo is public.** Nothing private goes in it.
- **Game content.** Young audience by default and original IP only. Paid random items follow the `monetization-policy` skill every time.

## Studio rules

These are the short form of `CLAUDE.md` and `docs/plan.md` section 9. Every thread follows them.

1. **Back up first.** Commit before any agent session. Agents work in a dev copy of the place, never the published one.
2. **Code lives in files.** Scripts are edited under `src/` and synced by Rojo. Never edit a Rojo-managed script inside Studio; Studio MCP is for the world, non-script instances, playtests, console output and screenshots.
3. **Server authority.** The client asks and the server decides. Validate every remote argument and rate-limit remotes (`remote-security-checklist`).
4. **Pipeline per feature:** design spec, engineer build, reviewer check, QA playtest. No agent signs off its own work.
5. **Small steps.** One feature per branch and pull request, each with a test plan.
6. **Done means the gate passes** (`check.sh`) and a playtest shows no new console errors.
7. **Creator Store assets** are inspected for scripts before use.
8. **Original IP only.** Mechanics can be inspired by other games; names, characters, art and audio are ours.
9. **Paid random items** follow `monetization-policy` every time. Cat luring with bait counts if the bait can be bought with Robux.
10. **Young audience by default.** No dark patterns, filter user text and match content to the declared maturity label.
11. **Decisions** go in `docs/decisions.md` with the date and reason. Append, never rewrite.
12. **Own folders only.** Write only inside the folders your role owns; for anything else, write a note under "Proposed" in `docs/decisions.md`.

## Derek's game rules

Derek set these while building the game. They hold for both projects. The history behind each one is in the library's `memory/` (start at `MEMORY.md`); if a rule there is newer than this list, the newer one wins.

**Design and money**
- The same rarity odds apply everywhere. Rare cats come from bait food and how long the bowl waits, and areas further out pay more.
- Shop and passes are never annoying or mandatory, with no dark patterns, odds always shown and no truly limited items.

**Models and art**
- Blender work uses Derek's toolkit (EL4CTEO/blender-skills, in `.claude/skills/`): run `blender-asset-qa` (roblox profile) and `blender-game-optimization` on every asset before calling it done, and pass the asset-qa gate in `build_all.py`.
- The quality bar is the Fish Market stall. Models are solid and climbable.
- Buildings are finished on every visible side, never a front wall acting as a facade.
- Areas and the gaps between blockers are wide, never cramped.
- Cats use the W mouth by default.
- Renders and sheets show scale with cats and never use placeholder Roblox characters. Store thumbnails are the one exception: they show a real Roblox avatar as it appears in game, like front-page games do.

**UI** (full list in `memory/cat-cafe-ui-rules.md`)
- Menus are brief, calm and easy to read. Extra detail sits behind a click or a Details button.
- Only a window's X closes it.
- HUD counters, the clock and status lines are outlined text with no box. Only things you press look like buttons.
- Check every screen on phone, tablet, desktop and console.

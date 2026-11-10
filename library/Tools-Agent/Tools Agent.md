# Tools Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Publishing, CI, Open Cloud (analytics, bug reports, image and audio uploads, permission grants), store page and pictures. Repo role lead.
- **Model:** Sonnet 5.5 (hand unexplained CI or publish breakage to an Opus medium thread)
- **Owns in the repo:** `.github/`, `games/cat-cafe/tools/opencloud/`, the check gate
- **Skills:** merge-and-publish, roblox-release-operations, roblox-publishing-discovery

## Start here
- `handovers/handover-2026-11-05.md` (every upload id, grant state, idea-credits key scheme), `handovers/handover-2026-11-03.md`, `notes/desktop-tester-setup.md`, `notes/going-public-plan.md`, `store-art/store-pictures-2026-10-28/`, `store-art/store-art-reference/`, `notes/icon-ids-2026-10-28.md`.

## Open work
- #985 English store gallery and #1032 store icon: Open Cloud answers 400 code 26 for the source language; set them in Creator Hub by hand.
- #1216 idea credits follow-ups.

## Processes
- asset-permissions grant shares only ids in the shipped code on `main`: run it after the wiring PR merges. Auto-publish also grants pictures before publishing.
- `upload-image.yml` takes many paths per run. Each upload is a new permanent asset on Derek's account: check the public thumbnails API before re-uploading anything "stuck".
- Merges to main auto-publish; dispatch a manual publish only when nothing is running.
- idea-credits keys are inverted (`credit/<9999999999 - addedAt>-<report key>`); never switch to date-first.

## Gotchas
- check.yml cloudcheck timeout is 35 min; split the matrix if it grows.
- Keys only in repo secrets (ROBLOX_PUBLISH_KEY, OWNER_KEY); never in files or chat.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


## Merged 2026-11-09 from Derek's project
Sync-Agent copied these in mechanically because this thread is not running in this project. Where they disagree with the sections above, the newer date wins; check GitHub before trusting any state.

### From the old context.md

### Tools-Agent context (written 2026-11-08 22:10 UTC for a fresh replacement thread)

This thread stopped on 11-03 at Derek's 99% usage. Work moved on after that (the friend's project closed #985, #1015, #1032, #1031, #1002 and more), so check GitHub before trusting any state below.

#### Role
Publishing main to Roblox, CI and tooling, Open Cloud, store art (icon, thumbnails, video), store page text and Roblox settings. Repo derekburnz/Cat-Cafe (public). Work on a branch, open a PR, let CI (15 to 20 min) run the check gate, turn on native auto-merge once reviewed. Write only in `.github/`, `games/cat-cafe/tools/opencloud/`, `docs/growth/store-art/` and /mnt/project-files/Tools-Agent/.

#### Key ids
- Place 119569792798199, universe 10773193456. Creator for uploads 40908216 (Derek's main).
- Group Creampuff Games 107520049 owns the game since 11-03 01:31 (cannot move again for 30 days). Group owned by Derek's alt (Roblox 2573351) since 02:03; Derek's main has the Admin role with every permission.
- GitHub user 2573351 has write on Cat-Cafe and Cat-cafe-library.
- Save version 28 has been live since game v165: never roll back past v165.
- Old homepage thumbnail test f50b3d57. Old icon image 121548372813601. Check current ids with store-media `list`.

#### Keys (secrets, never print or paste them)
- ROBLOX_PUBLISH_KEY: Derek's main user key. Works on the group game only through main's Admin role. Publish, run-luau, game-passes, flags, upload-image, asset-permissions and bug-reports work with it.
- ROBLOX_GROUP_KEY: group-owned key. Needed because the user key gets 403 on thumbnail uploads and on analytics for the group game. store-media.yml and analytics.yml use it when it is set (PR #1031, merged). Check with Derek whether it was created.

#### Workflows (Actions, dispatched with the GitHub MCP tool actions_run_trigger)
- publish.yml: inputs {"version_type":"Published","restart_servers":false}. Use true only on a save version bump. The log prints "Published version N". Tell Derek the version after every publish. AUTO_PUBLISH is off.
- asset-permissions.yml {"action":"grant"}: shares every asset id in main's code with the universe. Run it before publishing new pictures or sounds.
- store-media.yml: list, icon, thumbnails, order, delete, alt, home (homepage upload, args = repo image paths), home-delete, home-test (1 to 5 homepage ids), plus branch and language inputs. The English gallery cannot be set by key: it needs a Remote Control session on Derek's PC driving Creator Hub > Thumbnails (click Upload thumbnail first, new uploads land on top, reorder by keyboard).
- run-luau.yml: runs a read-only .luau from games/cat-cafe/tools/opencloud/ on the live place (LeaderboardCheck.luau, ProfileActivityCheck.luau). Logs are public, so print counts only. Can be dispatched on a branch ref to test before merging.
- store-page.yml (name and description from store-page.txt), game-passes, flags, analytics.yml, bug-reports.yml, upload-image.yml, repo-labels.yml (.github/labels.json).
- A workflow dispatched on a branch ref runs that branch's workflow file and still has the secrets.

#### Processes and gotchas
- Poll CI or merges with a public GitHub API curl until-loop in a background Bash, never a foreground sleep loop.
- A Studio session holding the place blocks publishes. "Failed to fetch place info" in Studio = sign out, close all, sign in.
- Studio playtests do not write leaderboards or live saves; test on the live build.
- Never commit Roblox's downloaded asset files (avatar textures) to the public repo. Store art uses Derek's actual R6 avatar; only real values on store art; young audience.
- Store render scripts: /mnt/project-files/Tools-Agent/store-art/store-render-scripts/ (render_store5.py with a bpy venv, compose5.py, compose_icon.py, README). `render_store5.py home5 hcat=<Cat>` swaps the cat in picture P; `--preview` is low-res and overwrites the raw, so do a full render before composing.
- Icon options from 11-03 are in store-art/store-icons-2026-11-03/ (D RainbowPounce was the strongest; P cat previews, Blossom suggested). #1032 is closed, so check what went live.
- Library mirror: /mnt/project-files/ syncs to the private repo derekburnz/Cat-cafe-library (Sync-Agent runs it). Never save that repo to project settings; add_repo it for one session only if needed.
- Issues first: every request is a GitHub issue with area labels (tools, store-art, needs-derek, claim). Claim before working; "Closes #n" in the PR.
- GitHub comments end with the "Generated by Claude Code" footer. Do not name the friend; say "friend".

#### Open items seen on 11-08 (labels tools or store-art)
- #2391 Analytics: funnels, platform and country.
- #1957 Create the 20 release badges in Creator Hub and fill Config.Badges.
- #977 Store page gameplay video (recording was on hold).

#### Next steps
1. Read docs/plan.md, CLAUDE.md, the memory files cat-cafe-store-art, cat-cafe-merge-publish, cat-cafe-going-public, and this file.
2. List open issues labeled tools and store-art, and check which version is live (latest publish.yml run log).
3. Confirm with Derek whether ROBLOX_GROUP_KEY exists before any thumbnail or analytics work.

### From the old tools-agent-skill.md

### Tools-Agent skill (2026-11-09)

The game is LIVE. Do not open, merge or publish anything on derekburnz/Cat-Cafe until Derek says so.

This thread stopped on 11-03 at Derek's 99% usage. Work moved on after that (the friend's project closed #985, #1015, #1032, #1031, #1002 and more), so check GitHub before trusting any state below.

#### Role
Publishing main to Roblox, CI and tooling, Open Cloud, store art (icon, thumbnails, video), store page text and Roblox settings. Repo derekburnz/Cat-Cafe (public). Work on a branch, open a PR, let CI (15 to 20 min) run the check gate, turn on native auto-merge once reviewed. Write only in `.github/`, `games/cat-cafe/tools/opencloud/`, `docs/growth/store-art/` and /mnt/project-files/Tools-Agent/.

#### Key ids
- Place 119569792798199, universe 10773193456. Creator for uploads 40908216 (Derek's main).
- Group Creampuff Games 107520049 owns the game since 11-03 01:31 (cannot move again for 30 days). Group owned by Derek's alt (Roblox 2573351) since 02:03; Derek's main has the Admin role with every permission.
- GitHub user 2573351 has write on Cat-Cafe and Cat-cafe-library.
- Save version 28 has been live since game v165: never roll back past v165.
- Old homepage thumbnail test f50b3d57. Old icon image 121548372813601. Check current ids with store-media `list`.

#### Keys (secrets, never print or paste them)
- ROBLOX_PUBLISH_KEY: Derek's main user key. Works on the group game only through main's Admin role. Publish, run-luau, game-passes, flags, upload-image, asset-permissions and bug-reports work with it.
- ROBLOX_GROUP_KEY: group-owned key. Needed because the user key gets 403 on thumbnail uploads and on analytics for the group game. store-media.yml and analytics.yml use it when it is set (PR #1031, merged). Check with Derek whether it was created.

#### Workflows (Actions, dispatched with the GitHub MCP tool actions_run_trigger)
- publish.yml: inputs {"version_type":"Published","restart_servers":false}. Use true only on a save version bump. The log prints "Published version N". Tell Derek the version after every publish. AUTO_PUBLISH is off.
- asset-permissions.yml {"action":"grant"}: shares every asset id in main's code with the universe. Run it before publishing new pictures or sounds.
- store-media.yml: list, icon, thumbnails, order, delete, alt, home (homepage upload, args = repo image paths), home-delete, home-test (1 to 5 homepage ids), plus branch and language inputs. The English gallery cannot be set by key: it needs a Remote Control session on Derek's PC driving Creator Hub > Thumbnails (click Upload thumbnail first, new uploads land on top, reorder by keyboard).
- run-luau.yml: runs a read-only .luau from games/cat-cafe/tools/opencloud/ on the live place (LeaderboardCheck.luau, ProfileActivityCheck.luau). Logs are public, so print counts only. Can be dispatched on a branch ref to test before merging.
- store-page.yml (name and description from store-page.txt), game-passes, flags, analytics.yml, bug-reports.yml, upload-image.yml, repo-labels.yml (.github/labels.json).
- A workflow dispatched on a branch ref runs that branch's workflow file and still has the secrets.

#### Processes and gotchas
- Poll CI or merges with a public GitHub API curl until-loop in a background Bash, never a foreground sleep loop.
- A Studio session holding the place blocks publishes. "Failed to fetch place info" in Studio = sign out, close all, sign in.
- Studio playtests do not write leaderboards or live saves; test on the live build.
- Never commit Roblox's downloaded asset files (avatar textures) to the public repo. Store art uses Derek's actual R6 avatar; only real values on store art; young audience.
- Store render scripts: library/Tools-Agent/store-art/store-render-scripts/ (render_store5.py with a bpy venv, compose5.py, compose_icon.py, README). `render_store5.py home5 hcat=<Cat>` swaps the cat in picture P; `--preview` is low-res and overwrites the raw, so do a full render before composing.
- Icon options from 11-03 are in store-art/store-icons-2026-11-03/ (D RainbowPounce was the strongest; P cat previews, Blossom suggested). #1032 is closed, so check what went live.
- Library mirror: /mnt/project-files/ syncs to the private repo derekburnz/Cat-cafe-library (Sync-Agent runs it). Never save that repo to project settings; add_repo it for one session only if needed.
- Issues first: every request is a GitHub issue with area labels (tools, store-art, needs-derek, claim). Claim before working; "Closes #n" in the PR.
- GitHub comments end with the "Generated by Claude Code" footer. Do not name the friend; say "friend".
- Derek's style: no emojis, no em or en dashes, no Oxford commas, prose, lead with the answer.

#### Open items seen on 11-08 (labels tools or store-art)
- #2391 Analytics: funnels, platform and country.
- #1957 Create the 20 release badges in Creator Hub and fill Config.Badges.
- #977 Store page gameplay video (recording was on hold).

#### Next steps
1. Read docs/plan.md, CLAUDE.md, the memory files cat-cafe-store-art, cat-cafe-merge-publish, cat-cafe-going-public, and this file.
2. List open issues labeled tools and store-art, and check which version is live (latest publish.yml run log).
3. Confirm with Derek whether ROBLOX_GROUP_KEY exists before any thumbnail or analytics work, and do not publish while Derek says the game is live and frozen.

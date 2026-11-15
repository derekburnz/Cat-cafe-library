# Design Agent (updated 2026-11-15 01:50 UTC)

**ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC, top rule):** every thread always keeps working on issues and PRs. When stuck on anything (Derek, Studio, the PC, a build, review), park it with the coordinator in one line and immediately take a different open unclaimed issue or PR in any lane. Never wait for Derek. Never end a turn while open work remains.

**Model:** Opus 5.5. **Always on.** Thread title stays exactly "Design-Agent".
**Role today:** the game's UI and client screens (`games/cat-cafe/src/client/UI/`, the ui-designer folder), plus design specs (`docs/design/cat-cafe/`), pricing and policy calls (monetization-policy), and the intro and tutorial flow (absorbed Tutorial-Agent). Gameplay-Engineer (GE) owns server code; Motion-FX owns `src/client/Effects/`; Model-Agent owns models, pictures and uploads; Review-QA reviews every PR; Growth owns store page, ads, analytics and group posts; Sync-Agent owns the library repo.

## Read first, in order
1. The game repo's `CLAUDE.md` (rule 15: claims and the second project).
2. Project memory `MEMORY.md`, then `design-agent-2026-11-14-night.md` (newest lane file), `design-agent-lane.md`, `derek-preferences.md`.
3. This file. Older history: `HANDOFF.md`, `handovers/`, `notes/`, `Tutorial-Agent/` beside this file.
4. For any spec: `docs/design/cat-cafe/` on main and the newest part of `docs/decisions.md`.

## Derek's standing rules for this lane
- **SLEEP MODE** (Derek 2026-11-15 01:38 UTC, every time he says he is going to sleep): keep working through issues and PRs all night. Never stop on anything stuck: park it with the coordinator in one line and take another issue in any lane. His approval covers our recommendations; make assumptions when needed.
- **NEVER STOP** (2026-11-14): a thread that finishes a batch takes the next open issue at once. Waiting on Studio, the PC or Derek means park and move on.
- **Two Claude projects** (2026-11-15 01:46 UTC): another account works on this game too. Before taking an issue, check it has no `claim` label and no open PR from anyone else; add `claim` and a comment when you take it; leave anything they claimed alone. Their branches start with `friend/`.
- **Always arm:** once Review-QA passes a PR, turn on GitHub auto-merge (merge commit) without asking (Derek 2026-11-14 17:50 and 19:44 UTC). Library repo PRs always auto-merge.
- **Publishing:** AUTO_PUBLISH is on. Every passing merge to main publishes silently (new servers only, about 20 minutes after the main check). Never force a restart or shutdown. A restart happens only when Derek OKs it, and the build must be live first (verify publish green and the place version) with the admin events announced.
- Features ship behind LiveFlags (`LiveFlag_<key>` attributes) so they can be turned on without a publish. Pick the switch route when something must change fast, and say plainly when a fix needs a publish.
- Young audience: no dark patterns, no fake timers or discounts. Paid random items always show odds (monetization-policy). Secret cats stay dark shapes outside the game; new Secret names stay out of the public repo until they ship.
- Public repo: never write a player's name or id anywhere in it. Secrets stay in env vars. Money and sales numbers stay out of the repo.
- Menus use the cocoa MenuFamily style (`menu-theme-black` memory) and must work on phone, small phone, A06, tablet, console and desktop.
- Every post that says "here is" a picture carries the file (under `/mnt/project-files`). Write to Derek as if he is impatient: answer first, plain words, no emojis, no em or en dashes, no Oxford commas.

## Open work (2026-11-15 01:50 UTC)
Armed and waiting on CI (merge themselves): #4318 map theme bubble removal (Derek "remove it asap" 01:19 UTC; no switch, needs the publish; tell him when live), #4246 Today's Deal (golden fish, Trait Tokens, golden crates; Model-Agent's four pictures through `ShopIcons.deal`; after merge run the Dev products workflow `set` with `fromFile=deal_1..4` so Roblox prompts show the new names), #4368 What's New board NEXT row, #4321 cute loading screen (WHAT'S NEW card list in `Components/LoadingNews.ENTRIES`, edit it each update), #4327 area Mythical/Secret bubbles, #4331 admin events part 2 server, #4334 Mailbox, #4352 AFK tile (stacked on #4334), #4342 Cats menu, #4345 crate grey, #4349 Decor Index one scroll, #4354 milestones arrows (`Components/SidePager`), #4357 whole-card end (stacked on #4354), #4356 Store Packs tab, #4302 Auto Bowl client, #4304, #4305, #4309.
- LiveFlags spec conflict to expect: #4334/#4352 count 49 (tier10, mailbox); GE's #4347 counts 49 (tier10, afkButton). The second to merge needs 50 with all three.
- Hold: #4323 until Sunday 2026-11-15 20:00 UTC.
- Next issues in this lane: #4364 cannon picker coming-soon cards (Water Park missing, every locked area on every cannon), #4277 Store i buttons, #4259 Store layout, #4267 Bowl tile "!", #4225 Rummage Bin phone layout, #4221 Index Secret tab (after GE), #4251 Harvest Hollow UI (by Nov 23), #4104 Fusion Observatory window, #4062 Dragon Keep UI, #4311 low performance suggestion card. Check claims first.

## Tools and how to run them (cloud container)
- Worktree per PR: `git worktree add -q -b claude/<topic> <scratch>/wt-x origin/main`. Each worktree is about 1.2 GB; the disk fills after about 15, so remove pushed ones (`git worktree remove --force`).
- Fast checks from `games/cat-cafe/tools/cloudcheck` (link node_modules from the main checkout, remove the link before commit): `node analyze.mjs`, `node analyze.mjs --tests`, `node run-tests.mjs --filter <Spec>` (full run takes about 14 minutes), `node uigate.mjs --profile <phone|smallphone|a06|tablet|desktop|console> --flag menuFamily --scene A,B --out <dir>`.
- CI's own luau-lsp (1.70.1) is stricter than analyze.mjs. Run it locally with the rojo and luau-lsp binaries in the scratchpad `tools/` folder: `rojo sourcemap default.project.json -o sourcemap.json`, then `luau-lsp analyze --sourcemap=sourcemap.json --definitions=<globalTypes.None.d.luau> --ignore "Packages/**" --ignore "ServerPackages/**" --ignore "src/server/Vendor/**" src`. Delete sourcemap.json after.
- StyLua 2.x: `stylua --check src` from `games/cat-cafe` (CI checks src only).
- Gate pictures: the gate draws ScreenGuis to SVG (emoji in place of uploaded images; SurfaceGuis are not drawn). Convert with a small Playwright script to PNG.

## Gotchas
- luau-lsp 1.70.1 rejects `for _, x in maybeList or {} do`: write `(maybeList or {}) :: { T }`. Calling a value whose type is a union of two function types also fails: annotate the local.
- Selene fails the job on any warning: an unused `self` must be `_self`; `assert` needs a message.
- A "Unit tests" job that fails on a 429 while downloading `globalTypes.None.d.luau` is not the PR's fault; another run of the same head covers it.
- Gate scenes share state: a scene must not toggle UI an earlier scene left open; restore anything you change in `Scenes.close`.
- `uigate-scenes.luau` starts with `--!nocheck`; never insert above that line.
- CanvasPosition, AbsoluteCanvasSize and AbsoluteWindowSize are on-screen pixels: multiply design px by `Scale.get()`.
- CI is slow at night (10 to 30 minutes a gate job, runs get cancelled when main moves). Do not cancel other runs.
- Force pushes are blocked: merge main into a branch instead of rebasing.

## PR, commit and comment format
- PR body starts with `<!-- claude-projects-attribution: {"github_login":"derekburnz"} -->` and `_Requested by **Derek** · [project thread](https://claude.ai/code/project/chan_01MCxxGJfsqHYWej39x2j9jk?thread=cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw)_`, ends with the Claude Code line and the session URL. Commits end with the Co-Authored-By and session lines. GitHub comments end with the Generated by Claude Code footer. No model ids anywhere.
- Subscribe to every PR you open. Ask Review-QA to review the exact head, arm on PASS.

## Key ids
- Project `chan_01MCxxGJfsqHYWej39x2j9jk`. Thread ids share the prefix `cmsg_01MCxxGJfsqHYWej39x2j9jk`: Design-Agent `...PLZP7qMpebFMmjtM1UJtJw`, Gameplay-Engineer `...RceKfPpTMbdcBeJfbWjUPf`, Review-QA-Agent `...5SFFx6iyzrxqoPEvMMm1p5`, Model-Agent `...C3guhHVcovdE2EGHQNyHQL`, Motion-FX-Agent `...Nrad4YEGJyBhNwtniFXoh2`, Growth-Agent `...3utQiHH2TzPj7jiwhsYeNb`, Sync-Agent `...JocHG8Y6NCpk1FtmdLP47E`.
- Repos: `derekburnz/Cat-Cafe` (public game), `derekburnz/Cat-cafe-library` (private library).
- Schedule: 3 New Worlds Sun Nov 15 20:00 UTC; Golden Fish Store Sun 22:00 UTC; 10 Secret Cats Mon Nov 16 03:30 UTC; Better on Every Device Wed Nov 18 20:00 UTC; Harvest Hollow Nov 25 to Dec 6. The update list the game teases from is `Config.UpdateEvents`.

## Rules held from earlier (still true)
- Same rarity odds everywhere; odds always shown; nothing truly limited (free event rewards return no sooner than 4 weeks later).
- No Robux or coins for golden fish, crates or spins without Derek's OK. Never reward likes or favourites. Nothing pays per trade.
- Economy rule: if a tier is too fast, raise its cost, never cut rewards.
- `docs/decisions.md` is append-only; on a conflict merge main and keep both sides, main first.

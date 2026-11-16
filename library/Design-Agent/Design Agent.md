# Design Agent (updated 2026-11-15 12:25 UTC)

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
- **ART RULE, BANNED PICTURE** (Derek 2026-11-16 16:51 UTC, banned twice): never use the wooden crate with the gold cat coin icon (`assets/cat-cafe/ui/icons-clean-2026-11-03/Icon_Clean_Crate.png`, old asset 81784091360384) in the game, previews, mockups or posters. Use the Classic Crate (`exports/icons/CatCafe_Icon_Crate_Classic*.png`, Crate_Classic 72888217681662) or the area crates. Game fix: Cat-Cafe #4887.
- Menus use the cocoa MenuFamily style (`menu-theme-black` memory) and must work on phone, small phone, A06, tablet, console and desktop.
- Every post that says "here is" a picture carries the file (under `/mnt/project-files`). Write to Derek as if he is impatient: answer first, plain words, no emojis, no em or en dashes, no Oxford commas.

## Open work (2026-11-15 12:25 UTC)
**Held, never pushed (patches in `patches/held-2026-11-15/`, README there says base, head and how to land):** #4437 money boost card (UI half, stacks on GE's #4444), #4438 part 2 Starter Bundle moment, #4061 Ticket Booth This week tab plus decor source labels (stack on GE's `claude/booth-weekly-shelf`), #4224 gap 4 luck card on controller. All four passed Review-QA and apply to main `907c98a02` with `git am -3`. They were held by the coordinator's freeze (no game repo pushes before 18:30 UTC Nov 15 unless for the 20:00 update).

**Open PRs on the game repo:**
- #4093 Store Robux / Fish switch (#4055): Review-QA PASS, armed; Sync-Agent was asked to put it in a Sunday batch.
- #4107 Fusion Observatory window: PASS at `5a805f79b`; arm together with GE's #4136 (server) after the Sunday 20:00 UTC update.
- #4435 Harvest Hollow Thankful Board face and note picker (#4251): arm with GE's #4401 chain for Wed Nov 18.
- #4323 What's New (3 new worlds, Tiers 8 to 10): merge only after the Sunday 20:00 update is live.
- GE's #4444 (money card server half) is armed; the UI half above stacks on it.

**After 20:00 UTC Nov 15:** arm #4107 with #4136; merge #4323; run the Dev products workflow `set` for the #4246 Today's Deal products after the restart so Roblox prompts show the new names.

**Nov 16:** the second cat and Tier 2 drop-off read (plan in `/mnt/project-files/Design-Agent/dropoff-2026-11-15/second-cat-and-tier2.md` section 6: cuts and decision table; fixes #4388 rankFirst and #4389/#4385 checkInCalm went in for it) and the #3951 decision. **Nov 17:** #4192.

**Accepted card texts from GE's #4447:** Sky Mail "Tip piles pay 10% more", Hoarder "Crate repeats give 25% more fish", Bait Whisperer "Bait cats come 15% sooner".

**Next issues in this lane** (check `claim` labels first): #4364 cannon picker coming-soon cards, #4277 Store i buttons, #4267 Bowl tile "!", #4225 Rummage Bin phone layout, #4221 Index Secret tab (after GE), #4251 rest of the Harvest Hollow UI (by Nov 23), #4062 Dragon Keep UI, #4311 low performance suggestion card.

## Tools and how to run them (cloud container)
- Worktree per PR: `git worktree add -q -b claude/<topic> <scratch>/wt-x origin/main`. Each worktree is about 1.2 GB; the disk fills after about 15 (commands then fail with "No space left on device"), so remove pushed ones (`git worktree remove --force`); their commits stay in the main checkout's `.git`.
- Fast checks from `games/cat-cafe/tools/cloudcheck` (link node_modules from the main checkout, remove the link before commit): `node analyze.mjs`, `node analyze.mjs --tests`, `node run-tests.mjs --filter <Spec>` (full run takes about 14 minutes), `node uigate.mjs --profile <phone|smallphone|a06|tablet|desktop|console> --flag menuFamily --scene A,B --out <dir>`.
- CI's own luau-lsp (1.70.1) is stricter than analyze.mjs. Run it locally with the rojo and luau-lsp binaries in the scratchpad `tools/` folder: `rojo sourcemap default.project.json -o sourcemap.json`, then `luau-lsp analyze --sourcemap=sourcemap.json --definitions=<globalTypes.None.d.luau> --ignore "Packages/**" --ignore "ServerPackages/**" --ignore "src/server/Vendor/**" src`. Delete sourcemap.json after.
- StyLua 2.x: `stylua --check src` from `games/cat-cafe` (CI checks src only).
- Gate pictures: the gate draws ScreenGuis to SVG (emoji in place of uploaded images; SurfaceGuis are not drawn). Convert with a small Playwright script to PNG.

## Gotchas
- The spec shim cannot load Theme (no Roblox types): pure logic modules use `ShortNumber` plus "$" instead of Format. A modal close slides out, so wait `UIShim.advance(0.6)` before asserting it is hidden. A nil in a spec override table is skipped; clear the field after building.
- AskCard on a phone is compact and hides its line, so a card that needs its words on a phone is a centred Panel modal.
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

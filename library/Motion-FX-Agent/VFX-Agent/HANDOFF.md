# VFX-Agent handoff (2026-11-11, 17:20 UTC)

Derek2 is moving the work to a fresh project. Read this file first, then `VFX Agent.md` in this folder: it has the lane rules, process, budgets and gotchas, and they all still hold.

## Open PRs, all armed for auto-merge (merge commit)
Each one passed Review-Agent. All that's left is green CI.

| PR | What | Notes |
|---|---|---|
| #3352 | Cat Arcade leaderboard: Prizes / Leaderboard tabs, top 10 across servers (closes #3338) | Stacked on #3327 (it contains that branch). New `server/Services/ArcadeBoard.luau` writes the OrderedDataStore `CatCafe_LB_Arcade` (value `Arcade.score(best, bestCircles)`, key user id). Never in Studio. Owners and the main boards' hide list (`CatCafe_LB` / `CatCafe_LB_Hidden`) are never shown. `ArcadeState.top` carries the rows. Gate scene `ArcadeLeaderboard`. |
| #3327 | Arcade: owner accounts never take the server best | |
| #3316, #3322, #3325, #3331, #3337 | Older armed PRs (#3337 = Use all potions, #3331 = no cannon zoom, #3325 = tablet UI gate tools) | At 16:45 their UI gate merge job kept failing on "desktop TipJar tap 134x34". The cause: re-runs reuse the main SHA from the first run (3bf6557), which is from before #3319's fix. Re-running doesn't help, so I merged main into each branch with update-branch; CI was running at handoff. |

If a PR is still red: read the merge job log. "checked main X, not Y" or a finding that isn't yours means the shards are stale, so update the branch from main (don't just re-run).

## Merged today (from this thread)
- #3345: Cat Arcade look (#3338): prize pictures, PLAY with ▶ and a shine (`Effects/ArcadeFx.shine`), 640x720 window, neon board, gold banner pill, "Next prize" line while playing, walk-in ring (WorldBuilder `buildArcadeCabinet` + WalkUpController KINDS; walking out mid-game keeps it open).
- #3354: tab icons (closes #3350): Day Cart, Upgrades, Quests, Trade.
- #3355: Spa symbol (part of #3347): the drawn tub `Icon_Clean_Spa` on the Spa's ring card (`WalkUpCircles.Icon.image`, new field) and the cannon picker line.

## Open issues to finish
1. **#3347, the other station ring icons.** Museum 🏺, Picnic 🧺, Yard Sale 🏷️, Pond 🎣, Lost & Found 🧦, Index Boards 📖 and Arcade 🕹️ are still emoji cards.
   - Derek2 said "ok" at 17:13 to drawing and uploading these 7 icons. Nothing has been drawn or uploaded yet.
   - The plumbing is done: set `image = "rbxassetid://..."` on each entry in `WorldBuilder` `ICON_EXTRA` / `ICON_BOARD` / `ICON_ARCADE`. The card draws the picture over the emoji.
   - Uploads go through the `merge-and-publish` skill's image upload. Keep the clean-icon style (rounded square, bright two-colour fill, thick dark outline, one bold symbol).
2. **Arcade cabinet header picture (#3338 follow-up).** Derek2's earlier "ok" (15:38) and the 17:13 one both read as OK to upload a drawn cabinet picture for the Arcade window's header badge. It currently shows the 🕹️ glyph in `Screens/Arcade.luau` (`Panel.new{ icon = "🕹️" }`). Add `image =` once uploaded.
3. **Garden Nursery tab icons (#3350 leftover).** I left them out because the first tab's icon sits under Roblox's top-left menu on small phones (gate topbar finding). It needs the tab row moved, or the icons only on tabs 2 and 3.
4. **Pre-existing gate finding.** smallphone `CannonOpensSpa` topbar: the Spa window's ♨️ badge is under Roblox's menu. It's on main already and isn't in CI's profiles.

## Older VFX branches
- `friend/ruins-water` merged as #3282.
- `friend/vfx-doc-sync` (effects-list rows for Golden find, arcade glow, paw badge) is pushed but not on main. Check whether it has a PR. If not, open one; if it's stale, merge main into it first.

## Gotchas learned today
- Run StyLua only on `src` (and your own new spec file) from `games/cat-cafe`. Running it on `tools/cloudcheck/uigate-scenes.luau` reformats the whole 13k-line file. Format new gate scenes by hand.
- `Button.new`: give the tab size's Y an offset (e.g. `UDim2.new(0.5, -GAP/2, 0, TAB_H)`), not a scale. The touch Hit pad only grows sides sized in offset, so a scale Y fails the 44 px tap check on phones.
- StyLua strips the `;` that separates statements starting with `(`. Use locals instead of `(x :: T).Prop = ...` chains back to back.
- The UI gate takes one `--scene` per run. Comma lists run only the first. Each scene takes about 20 s per profile.
- `svgshot.cjs` needs absolute paths.
- Arcade scores: `Arcade.score = points*1000 + (999 - circles)`; `Arcade.fromScore` reverses it.

## Thread ids (old project, for reference only)
Gameplay-Engineer cmsg_01YWMcUWHwZQ8ZPBh79rY8AJRuTf8kcPvEWXGdiKswqsnF, Review-Agent cmsg_01YWMcUWHwZQ8ZPBh79rY8AJG53bnAmJ9EnAVW5KKjeWep, QA-Planner cmsg_01YWMcUWHwZQ8ZPBh79rY8AJ8mDZWawnrHkyEedsaJCfE8.

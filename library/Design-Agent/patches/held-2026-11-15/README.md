# Design-Agent held work, 2026-11-15

Four finished game repo branches that were never pushed: the coordinator froze game repo pushes until 18:30 UTC Nov 15 (Sunday 20:00 update protection), then the project was closed. Each one passed Review-QA on the exact head below. Every patch set applies cleanly to game repo main `907c98a02` with `git am -3` (checked 12:20 UTC Nov 15).

| Folder | Issue | Branch name used | Head | Base it was built on |
|---|---|---|---|---|
| `4437-money-card/` | #4437 money boost card (UI half) | `claude/money-card` | `bc30b598b` | GE's `claude/money-card-source` `0a03a9bf4` (PR #4444, armed) |
| `4437-money-card-with-ge-half/` | #4437 both halves | same | same | `e93d33a3e` (main); use this one if #4444 did not merge |
| `4438-starter-moment/` | #4438 part 2, Starter Bundle card after a rank up or second day | `claude/starter-moment` | `bf8ac820b` | `56e0ccc94` |
| `4061-booth-week-tab/` | #4061 Ticket Booth "This week" tab, plus decor "From the Ticket Booth / Harvest Stall" labels (#4251) | `claude/booth-week-tab` | `794ab77d2` | `372ffeb45` (#4429, merged) |
| `4224-pad-luck-card/` | #4224 gap 4, luck card takes controller focus and closes on B | `claude/pad-luck-card` | `ecefdbd77` | `884a6e431` |

## How to land one
```
git switch -c claude/<topic> origin/main
git am -3 <folder>/*.patch
cd games/cat-cafe/tools/cloudcheck && node analyze.mjs && node analyze.mjs --tests
```
Then open the PR, ask Review-QA for a same-code check and arm auto-merge (merge commit).

## Notes per branch
- **#4437 money card.** Behind LiveFlag `moneyCard` (on by default; false sends the HUD 2x Money button straight to the Roblox prompt). First tap of a session for a rung above the one owned opens the card: "Now $X a minute", "With 2x Money $Y a minute", "Yours forever", Buy shows the price. Buy fires the prompt with source `money_card`; telemetry `money_card` with shown, buy, closed, hidden. QA hook `UI.tips.showMoneyCard(rung?)`. Spec `MoneyCardLogic.spec.luau`; gate scenes `MoneyCard`, `MoneyCardShown`. Goes live from the publish after merge, no restart. Pictures in `/mnt/project-files/Design-Agent/money-card-2026-11-15/` (copied by Sync).
- **#4438 starter moment.** `shared/StarterSuggest`: the first-visit timer is gone; the card is due 45 s after reaching rank tier 2 (RANK_SETTLE, RANK_TIER) or 120 s into a later day (RETURN_SETTLE, DAY_SECONDS), plus the old guards. Spec has 8 cases.
- **#4061 booth week tab.** Prizes and This week tabs in the Ticket Booth (tap height from `Scale.tapHeight`), week rows from the server view's `week` field, rush line shows when the week ends, Plush Cat picture. Meant to stack on GE's `claude/booth-weekly-shelf` (server half): land GE's branch first, then this one. Gate scene `TicketBoothWeek`.
- **#4224 gap 4.** `LuckChip`: `GamepadNav.card("luckCard", ...)`, hint reads "Press B to close" only with padControls on and a controller in use. Gate scene `GamepadLuckCard`.

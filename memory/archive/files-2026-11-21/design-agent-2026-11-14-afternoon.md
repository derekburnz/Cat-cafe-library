---
name: design-agent-2026-11-14-afternoon
description: Design-Agent PRs and picks 13:00-14:30 UTC Nov 14: Starter pop-up card, rank spotlight, Admin Wheel UI, Tier 3-7 kinds check
metadata:
  type: project
  modified: 2026-11-14T14:14:05.431Z
---

- Starter Bundle pop-up (Derek 12:45 UTC: good art, stays until X, X visible from the start): ask card gained `picture`, `line`, and no `seconds` = no timer and no auto close, in PR #4194 (stacked on #4186). On phones the picture runs down the card's left side, the title sits beside it and the line is left out, so the card is no taller (Review-QA found the X on the goal arrow on small phones). GE's #4180 should pass title "Starter Bundle", picture rbxassetid://125781962090599, line "Epic cat Sprinkles, 2x Money and 20 potions", one Buy R$99 button, no seconds. Merge order: #4186, #4194, #4180. Sheet: Design-Agent/for-derek-2026-11-14/starter-popup-with-art-all-devices.png.
- Sprinkles already earns at the Epic rate of the player's best open area (GE), which answers Derek's 12:45 cat ask.
- On the budget phone (a06) every ask card touches the HUD fold button's corner. This is older than #4194 and has not been fixed.
- Rank up spotlight #4196 (auto-merge armed, CI re-ran 14:15 UTC): a cutscene counts as a card, so with Tier 2 at 3 kinds (#4188/#4199, no switch) the goal card lights as the bait cat's card closes.
- Admin Wheel (#4195, Derek OK'd the prizes and the 10 events; target Sun 20:00 UTC, behind `adminEvents`, off by default):
  - Server: #4200 (lane) and #4204 (wheel, Model-Agent).
  - UI: #4210, based on claude/admin-wheel. It has the 2 min warning banner, a HUD timer pill with a Spin! button and the Spin window, with slices sized by their odds.
  - 14:25 UTC: merged claude/admin-wheel (Motion-FX #4202) into #4210. Agreed with Motion-FX and Review-QA: AdminEventBar is the ONE admin banner and timer; with it up UI.cafeEvent.tick skips EventBanner's admin cards and the chip line, keeps the chat line; the bar plays uiGiftReady/stationReveal. My module is Components/AdminBarLogic (spec AdminBarLogic.spec.luau).
  - #4210 code PASS by Review-QA at 58e988742; arm after #4204 merges (retarget to main). Studio look pending.
  - Part 2 UI (#4197) is PR #4217, stacked on #4210: banner line from effects keys (line, wheel, bowlSpeed, catStorm, golden+rainbow, money, traitFree, hunt+found, fountain, crates, speed); Secret Hunt adds "1/3" to the timer. The server must use these keys.
  - The gate draws rotations flat, so the wheel needs a Studio look.
  - Mock-up: Design-Agent/admin-wheel-2026-11-14/admin-wheel-mockup.png.
- #4189: the new kinds figures (8, 17, 20, 30, 38) all fit, since each area has 10 cats that spawn (20, 30, 40, 50 and 60 kinds open). Commented on the issue.
- Disk tip: the scratchpad worktrees are about 1.1 GB each, so remove finished ones. Point tools/cloudcheck/node_modules at /home/user/Cat-Cafe/games/cat-cafe/tools/cloudcheck/node_modules (the wt-overlap link is broken).

- Admin events part 2 SERVER side is Design-Agent's (coordinator 14:31 UTC, GE agreed). Branch claude/admin-events-2 (worktree scratchpad/wt-ae2) = claude/cat-storm + claude/admin-wheel merged, plus commit 762f09828: Golden Hour, Money Storm, Trait Party (30 free rolls/account/party, odds unchanged), Speed Rush (shoes lent; no cannon change). NOT pushed yet: Actions backlog, coordinator asked no needless pushes until 22:00 UTC Nov 14. #4217 has a local commit 0739504ec (Trait Party and Speed Rush lines) also unpushed. Next: Secret Hunt, Fish Fountain, Crate Drop (Motion-FX wants the crate Model attribute AdminCrate = true and the pickup names).
- Growth 14:55 UTC: What's New rows "Tiers 2 to 7 much easier" when #4199 is live; Sunday "3 new worlds: Tiers 8 to 10" + one per area. PR after 22:00 UTC.
**Why:** later threads continue these PRs without re-asking.
**How to apply:** arm each PR after Review-QA's PASS; retarget #4210 to main once #4204 merges.

Related: [[design-specs-2026-11-14]], [[design-agent-lane]]

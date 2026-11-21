---
name: tier-ladder-and-sunday-areas-2026-11-14
description: Nov 14 tier ladder cut (#4199), tonight's ADMIN PARTY, Sunday all-three-areas release plan and admin event PRs
metadata:
  type: project
  modified: 2026-11-14T15:02:22.393Z
---

- #4199 (armed 13:52 UTC Nov 14): Tier 2 = 3 kinds + 1,500; first bait cat always a new kind; Tiers 3-7 = 150k, 4M, 90M, 1.25B, 12.5B (kinds 8, 17, 20, 30, 38). Pace medians: Tier 2 2.2 min, Tier 3 16 min, Tier 5 2 h 33, Tier 7 8 h 26. quit_have from Tier 2 up: kinds short, coin share, need t<n>_{kinds|rarity|coins|ready|closed}.
- Derek 13:27 UTC: fewer hours of play is fine; keep progression easy until the 3 new areas ship.
- Derek 14:55 UTC: Tiers 8-10 gated by tier (no world tour); "we can decrease them even more when we release new areas" (cut earlier tiers again at each new area release). What's New row "Tiers 2 to 7 made easier" in #4220.
- Derek 13:45 UTC: ALL three areas (Snowy T8, Water Park T9, Castle T10 plus stations, crates, museum) ship together Sunday Nov 15 20:00 UTC with their own event poster. Model-Agent does the Tier 8-10 cost refit (120B, 1.2T, about 11.5T) stacked on #4201; Motion-FX does area effects #4069-#4071.
- Derek 13:17 UTC restart rule: restart warning names the admin events (#4198, RestartNotice.ADMIN_LAUNCHES) and before any restart confirm the new build is live (publish green, place version moved, PRs in build, flags read back); post the check in Growth-Agent's thread first.
- Tonight 22:00 UTC: events record admin-party-1114 "ADMIN PARTY" (days lucky/golden/rainbow, money 2, luck 1, 6 showers) replaced packs-party-1114.
- Admin events PRs: #4200 lane + Bowl Frenzy, #4202 banners, #4205 Cat Storm (Motion-FX); #4204 Admin Wheel (Model-Agent); all behind adminEvents (off).
- Sunday chain SAME_CODE heads (14:08 UTC Nov 14, Motion-FX): #4088 8ac0e27ca, #4089 97a004ca2, #4135 6fb84c39c, #4181 3509c5f81, #4185 f0552220e; plus #4086, #4136, #4093, #4201 and Model-Agent's Tier 8-10 refit. Gameplay-Engineer arms them Sunday 18:30 UTC (re-check heads first). Area effects all make Sunday (#4206 water); later: small prop motion, Queen walk, Clown juggling, telescope, cloth _Swing pieces.
- #4215 (Model-Agent, stacked on #4201): Tiers 8-10 at 42B/500B/3T, kinds 47/56/65, Tier 10 at about 26 h of play; arm after #4201 Sunday.
- StreamingEnabled is false: every area loads in every client (new areas add about 30k instances); lever for tablet crashes (#3918) is streaming or skipping unopened areas, after Sunday.
- #4207: tutorial stray is a Common kind the beginner lacks (code PASS), arm after Review-QA's fresh-save Studio look.
- Secret cats: 300 x owner's best open area multiplier = 4x that area's Mythical, computed live (not stored). See [[secret-cats-dark-shape-rule]].
- 15:12 UTC Derek: the 10 Secrets are their own update, Sat Nov 21 20:00 UTC (plan Growth-Agent/copy-2026-11-14/secrets-update-event-plan.md); every event teases the next. #4222 = server side behind LiveFlag secretAreas (off; secretArea per Secret, Catching.baitAreas). #4223 (stacked on #4198) = restart lines "then 3 NEW WORLDS and ADMIN EVENTS!" Sunday and "then 10 SECRET CATS and ADMIN EVENTS!" Nov 21; arm with Sunday chain. Tease shouts are manual /shout. dailyDeal switched ON 15:2x UTC Nov 14 (read back).
- #4222 PASS, armed. Before switching secretAreas on Nov 21: all 10 Secrets must be homed (else areas without one roll no Secret), and the Index Secret tab client PR (Design-Agent) must read it. #4223 PASS: arm after #4198 merges (retarget to main).
- #4224 console controls (Derek priority 15:20 UTC): #4226 part 1 (B back stack GamepadNav.pushBack/back/card, L1/R1 via frame "Tabs" + non-ghost style, Button.press/styleOf; AskCard, BaitCard, Popups, PerkCard take focus). Part 2 (HUD top row reach, catch/bait/rescue/Mouse Dash on A) waits on Review-QA's Studio controller pass. Design-Agent does hint footer + L1/R1 glyphs.
- Derek 15:35 UTC: controller fixes + phone/iPad first-5-min fixes ship as one update Wed Nov 25 20:00 UTC (early Nov 18 only if all checks pass by Mon Nov 16); RestartNotice "then better controls and ADMIN EVENTS!" / "better controls and ADMIN EVENTS!" (plan Growth-Agent/copy-2026-11-14/devices-update-event-plan.md). #4226 now behind LiveFlag padControls (off), disarmed pending re-PASS at b94f48718. #4227 spawn pop-up queue + AreaRares attribute is mine (Design-Agent does bubbles). Today's Deal Studio PASS 15:34.
- 15:45 UTC: arm calls (gh api PUT ccr/auto_merge) started being refused by the session permission check; #4226 (PASS b94f48718) and #4228 (spawn queue + AreaRares, PASS 1fa7c941d) wait on Derek enabling auto-merge. Devices update moved to Wed Nov 18 20:00 UTC; #4223 head 10b3f64d9 adds its restart line (re-check pending). Sunday 18:30 arming may hit the same refusal: ask Derek early.
- 16:31 UTC: arm calls work again; armed #4222 e32b538d6, #4223 10b3f64d9, #4226 5c661064e, #4228 118a70307, #4229 648ec0c95 (next update asks, for tonight). #4222 and #4226 both set LiveFlags off count 40: the second to merge needs a main merge and 41. #4207 has the automerge label (GitHub refused arm on clean).

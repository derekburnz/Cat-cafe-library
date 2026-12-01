---
name: gameplay-engineer-lane
description: Gameplay-Engineer thread state (updated 2026-11-14 11:55 UTC): what is merged, live switch state, what waits, Friday steps, how to work
metadata:
  type: project
  modified: 2026-11-13T16:47:28.749Z
---

Gameplay-Engineer lane, written 2026-11-13 05:15 UTC. See [[ci-and-actions-traps]] and [[friday-update-2026-11-13]].

**Switch PRs** each add a LiveFlags key, so each needs a main merge after the one before lands. Helper: scratchpad tools/flagmerge.py <newKey> <lastKeyOnMain>, then hand-fix the LiveFlags spec (one `or key ==` line, count plus 1). Without the scratchpad: keep both keys in LiveFlags.luau, its spec, flags.sh and flags.yml. Main is at 25 keys once #3796 lands.

**How to apply:** Review-QA reviews every PR by message with the head sha; arm auto-merge only after its PASS or SAME_CODE on that head (merge directly with the 40 char sha when already clean); disable auto-merge before pushing to an armed PR. Studio look of the menus: Workspace attribute DebugFlagsOn = "menuFamily" in edit mode before Play.

## Store Packs (#4026), 2026-11-13 23:10 UTC
Four R$99 passes made OFF SALE (ids on #4026: Stylish 2087936654, Winter 2089766669, Chef 2089430670, Space 2088794660). Server code #4054 (shared/StorePacks, Looks `at` reuses Outfit_Hat/Outfit_Glasses) carries #4032's commits: arm only after #4032 merges. Go live = Config ids PR + game-passes set forSale=true together (store cards show as soon as ids are in), no restart; Review-QA checks wearables in Studio on that ids PR. In-game Notify Me prompt waits on Growth's event id.

## Weekend plan (Derek yes 23:49 UTC Nov 13, Growth's weekend-plan.md)
Sat 22:00 UTC restart: Outfit Packs live (#4054 then ids PR, passes forSale), party packs-party-1114 scheduled (30 min 2x). Sun 20:00 UTC restart (3 PM ET; Derek moved it off 18:00 at 01:02 UTC Nov 14): flip riftRun and secretTrait (#4063, off by default; flip only at a restart so open cards match), colour edit (#4053), 30 min 2x party announced, 10 free trait rerolls join gift on Sunday, wonderCafe badge. Spec runner compiles at -O2 (#4060): the wasm VM fails IndexRewardsShared at -O1. Server builds: #4086 fish Store (PASS) and #4088 Ticket Booth share SAVE VERSION 49 and stack on #4054: arm only after #4054 merges and with Derek's Sunday 20:00 UTC restart, then flip fishStore and ticketBooth. Ticket Booth tier taken as 9. Next #4062 Dragon Keep (one flag dragonKeep; tag "DragonKeep" with a "Yard" part). Numbers: Library Gameplay-Engineer/notes/ticket-booth-dragon-keep-check-1.md. Sunday event card id 3176510604057903700 (Remind me card after Saturday's party; no group post or icon for Rift Run). RALLY OFF (Derek 23:55 UTC Nov 13): rally switch false, cleanup #4065/#4064; code vaulted, a new event comes later.

## Friday 2026-11-13 evening
Done 22:05 UTC: restart ran 21:49 to 22:00 (place v632); all Friday switches ON (speedShoes, secretCats, petCats, picnicTreats, bagColours, indexTo70, yardSaleRoll, quietStart). Flip switches the minute a restart lands. flags.yml runs one at a time: a third dispatch cancels the pending one, so wait for idle between sets. Studio test of intro arms: Workspace attribute IntroModeTest = full/short/none.
Nov 14 01:00 UTC: #4089 Dragon Keep also on v49. Golden Fish Store event card 8042541751075996433 (moved to Sun 20:00 to 21:00 UTC); a single Remind me card points at Rift Run's. Snowy step 1 #4094 (area id "snowy", Layout.snowy, inert until Catalog.areas lists it; Tier 8 next on the v49 chain).

## Saturday 2026-11-14 morning
Merged: palJoin #4141 (switched ON 11:50 UTC) + Design #4153, goldTone #4144/#4147 (off), dailyDeal #4137 (off), free first bowl #4125, wonderCafe badge #4155. Today's Deal products made 11:41 UTC (Derek yes 11:38): deal_1..4 = 3731165229/37/46/58, ids PR #4170; then dev-products set forSale=true and flags set dailyDeal true. #4054 packs grant re-merged (36fd5bb24), in review for tonight. LiveFlags count on main 37 after #4137. Gate trap: re-running a failed CI run keeps its old merge tree; push a main merge instead.

---
name: admin-events-lane
description: How admin events (#4195 Bowl Frenzy, Admin Wheel, Cat Storm; #4197 part 2) are wired: the admin lane in CafeEvents, the adminEvents switch, /admin commands, banner and timer
metadata:
  type: project
  modified: 2026-11-14T14:10:00.000Z
---

Derek 2026-11-14 13:13 to 13:18 UTC: admin events on update days, all 10 OK'd, owner chat commands `/admin wheel`, `/admin bowl <min>`, `/admin storm <min>`, `/admin stop`, a 2 minute warning first unless `now` is the last word, and they may run alongside a Cafe Party. Target: Sunday 2026-11-15 20:00 UTC update, behind LiveFlags `adminEvents` (off).

Built by Motion-FX-Agent, PRs #4200 (lane, server) and #4202 (client), both in review at 13:35 UTC Nov 14:
- A schedule record with `admin = true` goes to its own list (third return of `CafeEvents.parse`), runs beside a normal event, never beside another admin record, 60 s to 60 min, admin effects only (`bowlSpeed` so far).
- `EventService.admin()`, `adminChanged`, `bowlSpeed()`; ReplicatedStorage attributes `AdminEventId/Title/StartsAt/EndsAt/Effects/Running`, published from 2 min before the start.
- A new kind = one row in `CafeEvents.ADMIN_KINDS` plus its field in `AdminEffects`, `adminOf`, `adminActive`, `adminEffectsData`, `adminTest`; the `/admin` parser (`OwnerTest.adminAsk`, `OwnerTestService.adminCommand`) goes by that table. Client words: `Effects/AdminEventLogic.effectLines` and `badge`; the banner (EventBanner kinds `adminSoon`, `admin`) and the HUD timer come by themselves.
- Bowl Frenzy only speeds food put in while it runs (Gameplay-Engineer's call 13:29 UTC: no saved marker for bowls already filling).

**Why:** `CafeEvents.parse` drops overlapping records, and the update day flow puts the wheel (+2 min) and Bowl Frenzy (+8) inside the 30 min Update Party.

**How to apply:** Model-Agent stacks the wheel (#4204) on #4202. Open follow-ups: `tools/opencloud/events.sh` does not know admin records (tools, after Sunday; the owner command covers Sunday); LiveFlags off count: main took #4179 at 13:40 UTC, admin stack is 39, the tier chain 40 to 43 (#4088 to #4181), Castle #4201 44; whichever stack merges second needs the count set to the number of OFF_BY_DEFAULT rows.

Cat Storm (14:00 UTC Nov 14): server #4205 (PASS, armed): `shared/CatStorm`, effect `catStorm` (cap 10), kind `storm`, `EventService.catStorm()`, `CatService.stormTick`, attribute `StormCat` on each storm stray, telemetry `storm_strays`. Client #4208 (in review): `Effects/StormFall` (streak, ring, puff, drift; cue `stormLand`). Left: Admin Wheel spin motion after Design-Agent's mock; `admin_money_potion` needs its own glow in `Presets.potions`.

Part 2 client (14:35 UTC Nov 14, PR #4218 on #4211): effect names agreed with Gameplay-Engineer; since 14:46 UTC Design-Agent builds #4197's server rows (branch joins claude/cat-storm and claude/admin-wheel) and its bar #4217 uses the same keys plus secretFound; originally Gameplay-Engineer was to build them AFTER Sunday (it settles the EventMoneyMax = 2 cap and Golden Day multipliers with Design-Agent): goldBoost, rainbowBoost, moneyStorm, traitParty, secretHunt, fishFountain, crateDrop, speedRush. `AdminEventLogic.EXTRA` holds their lines; `Effects/AdminAir` drifts gold motes (Golden Hour) or coin glints (Money Storm). Still to make once the server exists: fountain fish spray, crate parachute (ask for attribute AdminCrate on the crate Model).

Snowy aurora (#4216): night closes the areas, so area effects must not be night only; the aurora now shows in the day's last 60 s (`Presets.areaFx.auroraEvening`).

StormFall lesson (Review-QA Studio 14:45 UTC): a stray Model is tagged before its parts replicate (about 20 of 57 present), so anything done to 'all its parts' on arrival must follow DescendantAdded (fixed in #4211).

LiveFlags count (15:52 UTC Nov 14): #4200 merged, main has 39 off. Agreed with Gameplay-Engineer: Motion-FX merges main down the tier chain (#4088, #4089, #4135, #4181, #4185, then tell Model-Agent for #4201) AFTER the 22:00 UTC Nov 14 build is live (Gameplay-Engineer says when), re-reading main's count before each push since #4222, #4226 and #4180 also add a switch; post the new heads to Review-QA and Gameplay-Engineer for SAME_CODE.

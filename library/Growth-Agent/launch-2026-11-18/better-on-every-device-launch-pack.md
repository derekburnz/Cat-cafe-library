> MOVED to Tue Nov 17 20:00 UTC (3 PM ET) on Derek's OK, Nov 16 11:02 UTC (PR #4772). Event page 6810389993696133776 now Tue Nov 17 3 to 4 PM ET (done 11:15 UTC). Group post, Notify Me and in-game gates follow Tue. Harvest Hollow stays Wed Nov 25. Dates inside this file were changed Wed to Tue by sed; re-read before posting. No hourglass icons (Derek Nov 15).

# Better on Every Device launch pack, Tue Nov 17 20:00 UTC (3 PM ET) (Growth-Agent, 11:15 UTC Nov 15)

First, the live check (RESTART RULE 2): the publish is green, the place version is new and the padControls switch reads back on. Also check loadingScreen and the low performance mode work if they ship. Nothing below goes out until that is confirmed.
Roblox events: Better on Every Device 6810389993696133776 (Tue 20:00 UTC, in Config.UpdateEvents with poster rbxassetid://138232412903853). Next after it: Harvest Hollow 2956295611862876771 (Wed Nov 25 20:00 UTC). From 20:10 Tue, the in-game Notify Me ask rolls over to Harvest Hollow once its UpdateEvents entry (startsAt 1795636800) is in.

## What ships (confirm with Gameplay-Engineer by Mon 20:00 UTC; drop any line that is not on)
- Controller: B goes back one step, L1/R1 switch tabs, pop-ups pick their main button, the HUD top row can be reached, and A works in the catch, bait, rescue and Mouse Dash. (#4224 parts 1 and 2; #4226 merged; padControls switch.)
- Phone and tablet: easier touch catches (already live since Nov 15, so it can be named), a lighter low performance mode that is suggested to slow devices (#4311), and a faster start (#4307, loading screen #4314 if its switch goes on).
- Idea credit: the console feedback came from a player (credited in game; ask Derek before the name goes in a post).

## 1. @everyone group post, 20:00 UTC Tue
Picture (done Nov 14, checked): Model-Agent/devices-event-2026-11-18/CatCafe_Event_BetterOnEveryDevice_1920x1080.png (and _1200x1200).
```
@everyone Catch a Cat Cafe now plays better on EVERY device!

Controller: B goes back, L1/R1 switch tabs, and every menu works with the D-pad.
Phone and tablet: easier catches, a lighter Smooth mode and a faster start.

Join now for ADMIN EVENTS right after the update!
New code: UPDATE6
Next: HARVEST HOLLOW, a limited area, Wed Nov 25. Tap Notify Me on the game page!
```
(Leave out any line whose feature did not ship. Use the UPDATE6 code only if it is in Catalog.codes with startsAt 1795032000; otherwise drop that line.)

## 2. Game description
### From 20:05 UTC Tue
```
⏰ NEXT: HARVEST HOLLOW, a limited area, Wed Nov 25 3 PM ET! Tap Notify Me on the event.
🆕 NEW: Better on every device: full controller support, easier phone and tablet catches! Plus 10 SECRET CATS, 3 NEW WORLDS and the Golden Fish Store!
```
CODES line starts `🎁 CODES: UPDATE6 · UPDATE5 · UPDATE4 · ...` (only if UPDATE6 ships).
The title stays `[UPDATE] Catch a Cat Cafe 🐱`.

## 3. What's New rows (one PR, merged by 16:00 UTC Tue with startsAt = 1795032000, so no early show)
| id | icon | text |
|---|---|---|
| pad_controls | faster | Pad: B back, L1/R1 tabs |
| pad_menus | faster | Every menu works on a pad |
| smooth_mode_lite | faster | Lighter Smooth mode |
| code_update6 | new | New code: UPDATE6 |
All text is 28 characters or less, with no full stop and no prices. Add pad_hud and fast_start rows only if those parts ship.

## 4. Code UPDATE6 (same size as update4 and update5)
`update6 = { id = "update6", active = true, startsAt = 1795032000, prize = { coins = 2500, coinSeconds = 900, fish = 60, potions = { lucky_potion = 2 } } }`, in the same PR as the rows.

## 5. Ads (Derek sets budgets)
There are no device ads yet. Brief for Model-Agent: four 1200 x 1200 cute ads, ready by Mon 20:00 UTC.
- D1 "Play on your TV": a cafe on a TV with a generic controller.
- D2 "Catch on your phone": a thumb tap catching a cat.
- D3 "Smooth on every tablet": a tablet with the cafe, and a "Smooth mode" pill.
- D4 "Your cafe, any screen": phone, tablet and TV side by side.
Run them from 20:30 UTC Tue, once the live check passes, in the "All" campaign beside the best performers. Read them on Nov 20 with the usual cut rule (over $0.20 a play, or under 7 min a play at 30+ plays).
Caution: only claim what shipped. If padControls stays off, run D2 to D4 only.

## 6. Countdown and Notify Me
- Icon countdown hourglasses: start Mon 20:00 UTC (24 h), then 6H, 3H, 1H, 30 MIN and NOW, and stay on until 21:00 UTC Tue (the standing release process; Model-Agent's countdown icon set for this update).
- Shout at 21:00 UTC Tue, when the admin events end: `ADMIN EVENTS are over, thanks for playing! Next: HARVEST HOLLOW, Wed Nov 25. Tap Notify Me on our event!`
- In game: the Notify Me ask moves to Harvest Hollow from 20:10 UTC Tue (UpdateEvents).

## 7. Restart
The update rides a hand-started restart at 20:00 UTC Tue. The banners before it say admin events are coming, and the admin events run right after (RESTART RULE and RESTART RULE 2). The build must be published and live well before 20:00 (never delay a scheduled restart).

## Open items
1. GE: which parts ship, and whether padControls goes on at 20:00 (by Mon 20:00).
2. Model-Agent: done (ads, icons and poster).
3. Growth: the What's New rows and UPDATE6 PR (open after Monday's Secrets release, arm by 16:00 Tue).
4. Derek: whether the console player's name can go in the group post.

## Shouts (from copy-2026-11-14/devices-update-event-plan.md, which also has the event card text and restart lines)
- Back online: `Update is live! Phones, iPads and controllers all play better now. ADMIN EVENTS start now!`
- Mid-hour: `Playing on a controller? Every menu works with your gamepad now.`
- End: the Harvest Hollow line in section 6. That plan's "Next: 10 SECRET CATS, Sat Nov 21" lines are out of date, because the Secrets moved to Mon Nov 16 03:30 UTC, so the event card's last line must read `Next: HARVEST HOLLOW, Wed Nov 25 at 3 PM ET.`

## Updates 11:20 UTC Nov 15
- The event card's description had a stale last line ("Next: 10 SECRET CATS, Sat Nov 21"). It now reads `Next: HARVEST HOLLOW, a limited area, Wed Nov 25 at 3 PM ET.` (edited and checked on the public page).
- Ads D1 to D4 are ready: Model-Agent/devices-event-2026-11-18/ads-2026-11-15/ (contact-sheet.png; the README lists which switch each claim needs). Countdown icons: Model-Agent/icons-countdown-2026-11/devices-2026-11-18/.
- Picture: keep the Nov 14 poster. "iPad" is Derek's own word and appears only as the device name, with no logo. Model-Agent's v2 ("Phone, Tablet, TV and Controller") is a spare.

## STATUS 23:35 UTC Nov 16 (Growth-Agent): what changed since this pack was written
- NO hourglass countdown icons (Derek 21:49 UTC Nov 15). Ignore the Mon 20:00 hourglass step in section 6.
- Device ads: superseded. Derek's own ad plan is the 8 cosy 1920x1080 ads in the 18+ female campaign (already started); no separate device ads unless Derek asks.
- Description NEXT line is live: "Better on Every Device, Tue 3 PM ET" (edited Nov 16 ~22:40 UTC). After 20:05 UTC Tue swap NEXT to Harvest Hollow and NEW to Better on Every Device.
- What's New rows and credits are in PR #4982 (Design). UPDATE6 code PR still mine to open: check the Codes setting first; arm by 16:00 UTC Tue.
- Icon, 4 Home thumbnails uploaded (Derek, before 22:53 UTC). Detail Page set in progress (Derek).
- 23:32 UTC Nov 16: Derek released the update content quietly at 22:04 UTC (his words: "we just silently release it today"). Asked Gameplay-Engineer which switches are on; the post and description follow only what is confirmed on. Tue 20:00 UTC stays the public moment (event, group post, Notify Me, admin events).
## Live switch read, Gameplay-Engineer 23:31 UTC Nov 16 (use for the post, description and the before/after reads)
ON: padControls 22:07 (controller: B back, L1/R1 tabs, pop-ups take focus), deviceFixes 22:07 (phone and tablet first 5 minutes), noIntro 20:37, firstFlightQuick 21:48 (flights 2/3 time), loadingScreen 11:20, afkButton 22:22 (AFK tile), awayNotes 16:26, returnHookEarly 04:58, journeys 06:19. No switch, live by publish: rumble and phone tap buzz (Nov 15 15:38 merge), instance streaming #4796 (23:01 publish Nov 16, new servers only), cafe door spawn #4968 (23:01).
By default on: firstFlightDirect, autoRankUp, autoFirstBait, tier2TopUp, newcomerQuiet, freeCatchPads, checkInCalm. catchFirst OFF since 01:44 (bowl first).
NOT live yet: tutorial step flash fix #4975 (armed), pop-up hold #4953 (not merged).
OFF: backdropsNear, mailbox, autoBowl, starterSuggest, updateFeature, storeGuard, giftCard, earlyKindBonus, rareCustomers.
Post rule: say controllers, phones and iPads play better; do not mention streaming speed, pop-up calm or the tutorial flash fix until live.

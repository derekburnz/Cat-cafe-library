# Device improvements push, Sat Nov 21 2026

Derek, Nov 20 11:43 to 11:44 UTC: post an event card "device improvements" showing phone, tablet, console and the Rank Up rework for Saturday at a good peak time; switch the in-game sign and the Notify Me asks to that event for now; hourglass icon with 1H and NOW; admin events to pull players; all of it live early.

## Time
Sat Nov 21, 3 to 5 PM ET (20:00 to 22:00 UTC, unix 1795291200 to 1795298400). Hourly players on at once Nov 11 to 19 were flat (10 to 50, set mostly by ads) with small bumps at 15 to 16, 19 to 20 and 00 to 02 UTC. 20:00 UTC is the slot past updates used and reaches Europe's evening and the US afternoon.

## Who does what
| Piece | Who | State |
|---|---|---|
| Event poster 1920x1080 and 1200x1200 | Model | asked 11:55 UTC Nov 20 |
| Roblox event card | Growth (Creator Hub in Chrome) | waits on the poster |
| In-game sign and Notify Me pointed at the event, behind a switch | Gameplay-Engineer | asked 11:55 UTC, needs the event id |
| Icons 1H and NOW (on J1 and K2) | Model makes, Growth swaps | asked 11:55 UTC, needed by Sat 17:00 UTC |
| Admin events 20:00 to 22:00 UTC | Gameplay-Engineer plans, Derek only if they must be typed | asked |
| Rank Up rework live (coinsOnly, rankOneTap, #5533) | Design, Gameplay-Engineer | must be on before Sat 20:00 UTC |
| Group post at the start | Growth | text below |

## Saturday timeline (UTC, ET in brackets)
| When | Step |
|---|---|
| Fri, as soon as the poster lands | Event card posted; id to the engineer; sign and Notify Me switch on at publish |
| Sat 16:00 (11 AM) | Story 3 video posts (already in Buffer) |
| Sat 18:30 (1:30 PM) | Live check: Rank Up rework on, sign shows the event, no restart pending |
| Sat 19:00 (2 PM) | Icon 1H |
| Sat 20:00 (3 PM) | Icon NOW; admin events start; group post once the live check passes |
| Sat 22:00 (5 PM) | Event ends; plain icon back; Notify Me rolls to Christmas (Dec 1) |
| Player counts | every 15 min from 19:45 to 22:15 |

## Event card text (draft; only claim what is live, trim after the engineer's list)
Title: Device Improvements + New Rank Up
```
Catch a Cat Cafe plays better on phone, tablet and console!

Easier catches on touch screens, menus that fit small screens, smoother play on phones and tablets.
NEW: quick and easy Rank Up. Earn the coins, tap once, fly to the next area.

ADMIN EVENTS run for the whole event. See you Saturday at 3 PM ET!
```

## Group post at 20:00 UTC (notify box ticked)
```
@everyone The DEVICE IMPROVEMENTS update is LIVE! Better on phone, tablet and console, plus a quick new Rank Up. ADMIN EVENTS for the next two hours. Join now!
```

## Rules
No prices, no "free", odds only if real, nothing claimed that is not live. No restart unless Derek says so.

## State, Nov 20 11:57 UTC
- **Event card LIVE** (made by hand in Creator Hub, public, category New feature): id 8108785197822116451, https://www.roblox.com/events/8108785197822116451, Sat Nov 21 3:00 to 5:00 PM ET (20:00 to 22:00 UTC). Card text is the draft above without the "fly" line.
- Poster: Model-Agent/device-improvements-2026-11-21/CatCafe_Event_DeviceImprovements_1920x1080.png. On Roblox: rbxassetid://120464533836665 (group owned, approved) and rbxassetid://120689986754573 (Derek's account, approved). The card itself carries a 768x432 copy scaled up, because Creator Hub blocks loading files from GitHub.
- The events workflow's roblox-create answered 403 NotAllowed (three tries, user and group image). Use Creator Hub for event cards until that is fixed.
- Icons from Model: Model-Agent/device-improvements-2026-11-21/icons/ (J1_1H, J1_Now, K2_1H, K2_Now, 1024 and 512). Which base depends on Derek's answer to the icon card (K2 recommended).
- Event id and poster ids sent to the engineer 11:57 UTC for the sign and Notify Me switch.
- Admin events can be started from the events workflow (action admin, e.g. "wheel", "bowl", "storm 10"), so Derek does not need to type them.

## Engineer's answers, Nov 20 12:07 UTC
- Sign and Notify Me: PR #5538 (a plain Config.UpdateEvents entry, no switch), live at its publish; the engineer sends the minute. Both roll to Christmas 10 minutes after the start by themselves.
- Admin events: run from events.yml with no restart and no typing. Line-up agreed: wheel 20:00, then bowl, storm, golden, money, fountain, crates and a closing wheel about every 15 minutes, each with the 2 minute warning (so start each run 2 minutes early).
- No restart needed. coinsOnly (#5536) goes on the minute it publishes today; rankOneTap is Design's UI (PR #5534), also no restart.
- Card claims checked against live switches: easier touch catches (bigNet, easyKeep, perfectCatch, missKeepsCommon), menus that fit small screens (bowlOptionsButton, advent card short-screen fix), smoother phones and tablets (phoneSmooth, areasKept). Sync and Review-QA hold the full walked list if more is wanted for the group post.

## Icon swap recipe (learned Nov 20 12:31 UTC)

- The store-media workflow cannot set the icon ("You can't update translations for source language"). Do it in Creator Hub > place > Icon.
- Load the picture in the page from the asset's thumbnail WITH the sign-in: fetch `https://thumbnails.roblox.com/v1/assets?assetIds=<id>&size=512x512&format=Png&isCircular=false` with `credentials:'include'`, then fetch the tr.rbxcdn.com URL, wrap in a File, set on `input[type=file]` and call its React onChange. Without the sign-in Roblox returns a grey "no image" placeholder (hash starts e5bef3) and that is what gets uploaded.
- Look at the preview before Save Changes: it must show the real picture. After saving, check `https://thumbnails.roblox.com/v1/games/icons?universeIds=10773193456&size=512x512&format=Png&isCircular=false` by eye.
- Ids: plain K2 113354388627241, K2 1H 73384766365824, K2 NOW 135580721617142. Repo copies: docs/growth/store-art/2026-11-20-icon-k2/ on claude/project-thread-ifk2r6.
- Live now: plain K2 since Nov 20 12:31 UTC. The swap went live in under a minute.

## State Nov 20 12:48 UTC

- In-game sign and Notify Me point at the event since the 12:43 UTC publish (#5538). No restart: running servers pick it up as they turn over.
- coinsOnly is published but off until the new start goes on (Design, by 03:00 UTC Sat). Check at the 18:30 UTC Saturday live check.
- rankOneTap ON 12:51 UTC Nov 20 (Design). The quick Rank Up half of the card text is live on new servers. coinsOnly still off.

## Icon is now K2b (Nov 20 12:57 UTC)

Derek said K2 cut off the bacon's legs. Model reframed it as K2b (whole bacon waving, same Excalipurr face). Use these ids from now on, not the K2 ones above:
- Plain K2b 115886296034470 (swap the live icon to it once Roblox approves the asset)
- K2b 1H 127976307390333
- K2b NOW 75871290244698
Sheet: Model-Agent/icon-k2-fullbacon-2026-11-20/sheet.png. All three were Pending in moderation at 12:58 UTC.

## Icon is now Moonstag K7b orange (Nov 20 13:23 UTC). The K2b ids above are retired.

Derek asked for a different Secret cat than Excalipurr and the whole bacon. He picked Moonstag (K7b, orange). Use only these ids:
- Plain 86982971395403: swap the live icon to it once Roblox approves the asset (state Completed, and the picture is the real one, not the grey placeholder)
- 1H 128126743445327: Sat Nov 21 18:55 UTC
- NOW 132437787411074: Sat Nov 21 19:58 UTC
- Plain back at 22:00 UTC

Files: Model-Agent/icon-k2-fullbacon-2026-11-20/CatCafe_GameIcon_K7b_Moonstag_orange_{Plain,1H,Now}_{1024,512}.png. Both Saturday scheduled tasks were changed to these ids at 13:42 UTC.

State Nov 20 13:43 UTC: all three assets still Pending at Roblox. Live icon is still K2 (Excalipurr, cut legs).

State Nov 20 14:13 UTC: all three Moonstag assets are Completed. Live icon is Moonstag Plain (saved 14:13 UTC, checked by eye). The editor page shows the old picture for a short while after saving; trust the games/icons check.

## CANCELLED Nov 20 19:47 UTC (Derek): "remove the event for device improvements tmmr no need for it". Do NOT run any step in this sheet. Saturday icon swaps, admin events and the group post are cancelled (both Saturday scheduled tasks deleted 19:50 UTC). Event card 8108785197822116451 must be deleted in Creator Hub (browser was not connected at 19:50 UTC; retry scheduled 20:11 UTC). Gameplay removes the sign and Notify Me entry in PR #5632 so they show Christmas only. The live icon stays Moonstag Plain.

DONE Nov 20 20:10 UTC: event card deleted in Creator Hub; public page returns 404.

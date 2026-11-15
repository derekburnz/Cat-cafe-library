# 3 New Worlds launch pack, Sun Nov 15 20:00 UTC (3 PM ET) (Growth-Agent, 09:45 UTC)

Live check first (RESTART RULE 2): publish green, new place version, tier8/tier9/tier10 and station switches read back on. Nothing below goes out until that is confirmed.
Roblox events (all public, checked 09:40 UTC): 3 NEW WORLDS 8139939288161845916 (20:00), Golden Fish Store 8042541751075996433 (22:00), 10 SECRET CATS 8700676156604678758 (Mon 03:30), Better on Every Device 6810389993696133776 (Wed 20:00). The in-game Notify Me ask already rolls to each next event from 10 min after the last (Config.UpdateEvents), so the Secrets ask is live in game from 22:10 UTC with no change.

## 1. @everyone group post, 20:00 UTC (Growth posts under the standing release process)
Picture: Model-Agent/areas-update-poster-2026-11-15/CatCafe_Event_3NewWorlds_1920x1080.png
Text:
```
@everyone 3 NEW WORLDS are open now!

Snowy Mountain (Tier 8): snowy slopes and new cats to find.
Water Park (Tier 9): win prizes at the Ticket Booth.
Medieval Castle (Tier 10): raise a baby dragon at the Dragon Keep.
30 new cats to catch, and Tiers 2 to 7 are easier to reach than ever.

Join now for ADMIN EVENTS: the Admin Wheel, 2x money and cat showers!
New code: UPDATE5
Coming up today: the Golden Fish Store at 5 PM ET, then 10 SECRET CATS at 10:30 PM ET. Tap Notify Me on the game page so you don't miss them!
```

## 2. @everyone, 22:00 UTC, Golden Fish Store (short, release process: every update gets a post)
Picture: Model-Agent/update-posters-2026-11-15/UpdatePoster_GoldenFishStore.png
```
@everyone The GOLDEN FISH STORE is open! Trade your golden fish for new treats and rewards.
Tonight at 10:30 PM ET: 10 SECRET CATS. Tap Notify Me on the game page!
```
(No "free". If the Fish Store switch is not on at 22:00, skip this post and fold its line into the Secrets post.)

## 3. @everyone, Mon 03:30 UTC (Sun 10:30 PM ET), 10 Secret Cats
Picture: Model-Agent/secrets-event-final-2026-11-16/CatCafe_Event_10SecretCats_Final_1920x1080.png (Derek's OK'd layout: three in colour, seven dark shapes)
```
@everyone 10 SECRET CATS are hiding, one in every area! Check the new Secret tab in your Index.
Next: better phone, iPad and controller play, Wed 3 PM ET. Tap Notify Me on the game page!
```

## 4. Game description
### From 20:05 UTC (after the live check)
Change the NEXT and NEW lines and the catch line; keep everything else as live.
```
⏰ NEXT: Golden Fish Store 5 PM ET, 10 SECRET CATS 10:30 PM ET! Tap Notify Me on the event.
🆕 NEW: 3 NEW WORLDS: Snowy Mountain, Water Park and Medieval Castle! Plus Rift Run, Cat Outfit Packs, Secret Cats (idea by mangilay) and petting (idea by Riichanneko)!
```
Catch line: `🥅 Catch 100 cats in 10 areas, from Common to Secret`
### From 22:05 UTC
`⏰ NEXT: 10 SECRET CATS tonight at 10:30 PM ET! Tap Notify Me on the event.` and add `Golden Fish Store` to the front of NEW.
### From Mon 03:35 UTC
`⏰ NEXT: Better on Every Device, Wed 3 PM ET! Tap Notify Me on the event.` and `🆕 NEW: 10 SECRET CATS, one in every area! Plus 3 NEW WORLDS, the Golden Fish Store and Rift Run!`
Title stays `[UPDATE] Catch a Cat Cafe 🐱`.

## 5. What's New board rows (one PR, in the build before the 20:00 restart)
| id | icon | text |
|---|---|---|
| snowy_mountain | new | Snowy Mountain opens (T8) |
| water_park | new | Water Park opens (Tier 9) |
| medieval_castle | new | Medieval Castle opens (T10) |
| new_cats_30 | cat | 30 new cats to catch |
| ticket_booth | new | Ticket Booth prizes |
| dragon_keep | new | Raise a dragon: Dragon Keep |
Golden Fish Store and 10 Secret Cats rows come with their own releases. PR opens from my branch as soon as #4418 merges; GE times its merge into the pre-restart publish.

## 6. Ads (Derek sets budgets; these are the picks, files in Growth-Agent/ads-2026-11-14/New-updates-8-ads.zip)
Swap in from 20:30 UTC once the worlds are confirmed live:
- H02 3 New Worlds (lead), H01 Raise a Dragon, H03 Fuse Cats, H04 Splash.
- Hold H05 Secret Cat and H06 Find the Secret until Mon 03:30 UTC.
- H07 Race the Rift and H08 Dress Up can run now (both live).
Keep the current best performers running beside them; read on Nov 17 with the rest (cut over $0.20 a play or under 7 min a play at 30+ plays).
Caution: the new worlds open at Tiers 8 to 10, so a new player cannot enter them on day one. The ads show them as places to reach, which is honest, but H07 and H08 show things a new player gets at once.

## 7. Notify Me tease for the 10 Secret Cats (03:30 UTC Mon)
- In game: automatic from 22:10 UTC (Config.UpdateEvents entry 8700676156604678758, poster rbxassetid://119053796760824).
- Group post line in posts 1 and 2 above, description NEXT line from 20:05.
- Shout at 21:00 UTC end of the party (replaces the run sheet's last line):
  `ADMIN EVENTS are over, thanks for playing! Tonight at 10:30 PM ET: 10 SECRET CATS. Tap Notify Me on our event!`
- Icon countdown for the Secrets starts 21:00 UTC (6H), per the scheduled swaps.

## Codes
UPDATE5 goes on by the clock at 20:00 UTC (coordinator OK under Derek's standing OK), in the same PR as the What's New rows. From 20:05 the CODES line starts `🎁 CODES: UPDATE5 · UPDATE4 · UPDATE3 · ...`.

## Changes 09:40 UTC
- Fusion Observatory (#4136) is held past 20:00 (GE decides at 16:00, hold expected): no row, and the post no longer names it.
- Ticket Booth and Dragon Keep rows ship only if their switches (ticketBooth, dragonKeep) go on at 20:00; otherwise those rows come out of the PR and the post lines change to the areas only.
- What's New PR merged by 18:30 UTC (GE).

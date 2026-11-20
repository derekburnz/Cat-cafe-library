# Harvest Hollow launch pack, Wed Nov 25 20:00 UTC (3 PM ET) to Sun Dec 6 (Growth-Agent, 11:35 UTC Nov 15)

The ads, Notify Me tease and launch post line are in ads-and-notify-plan.md (same folder). This pack adds the rest so the day runs like Nov 15 and Nov 18.
First, the live check (RESTART RULE 2): the publish is green, the place version is new, and the harvest switch (#4251) reads back on with the Tier 2 portal open. Nothing below goes out until that is confirmed.
Event: Harvest Hollow 2956295611862876771 (Nov 25 20:00 UTC). The area is open from Tier 2 and lasts 12 days. Harvest cats are kept. Gameplay-Engineer confirms by Tue Nov 24 20:00 UTC whether the Feast Pie board ships; drop every pie line if it does not.

## 1. @everyone group posts
### Wed Nov 25 20:00 UTC (launch)
Picture: Model-Agent/harvest-launch-2026-11-25/CatCafe_Post_HarvestHollow_1200x1200.png (new Rescue-style art, Nov 17; old poster harvest-week-2026-11-25/final-2026-11-15/ as fallback). Thumbnail CatCafe_Thumb_HarvestHollow_1920x1080.png and icon CatCafe_Icon_HarvestHollow_512.png in the same folder: swap in at 20:05 UTC Nov 25, back to normal after Dec 6.
```
@everyone HARVEST HOLLOW is open for 12 days!

Pick pumpkins, get lost in the corn maze and catch 8 harvest cats you get to keep.
Help everyone bake the Feast Pie!
Opens from Tier 2.

Join now for ADMIN EVENTS!
New code: UPDATE7
Harvest Hollow closes Sun Dec 6.
```
### Wed Dec 2 20:00 UTC (halfway, short)
```
@everyone Harvest Hollow is open until Sun Dec 6. Have you caught all 8 harvest cats yet?
```
### Sun Dec 6, after it closes
```
@everyone Harvest Hollow is closed. Thanks for playing! Your harvest cats are yours to keep.
Next: <next update and date>. Tap Notify Me on the game page!
```
If nothing is scheduled by then, end with `More updates are on the way. Tap Notify Me on our page!` (release process: every event teases the next one).

## 2. Game description
### From 20:05 UTC Nov 25
```
⏰ NOW: HARVEST HOLLOW, a new area for 12 days (until Dec 6)! Opens from Tier 2.
🆕 NEW: HARVEST HOLLOW: pumpkins, a corn maze and 8 harvest cats! Plus better play on every device, 10 SECRET CATS and 3 NEW WORLDS!
```
CODES line starts `🎁 CODES: UPDATE7 · UPDATE6 · UPDATE5 · ...` (only if UPDATE7 ships).
### From Dec 6 (after it closes)
Remove the NOW line and put back a NEXT line for whatever comes next. Keep Harvest Hollow in the NEW line as "Harvest Hollow (ended)" for one week, then drop it.
The title stays `[UPDATE] Catch a Cat Cafe 🐱`.

## 3. What's New rows (one PR, merged by 16:00 UTC Nov 25, each with startsAt = 1795636800 so none show early)
| id | icon | text |
|---|---|---|
| harvest_hollow | new | Harvest Hollow (from Tier 2) |
| harvest_cats | cat | 8 harvest cats to keep |
| feast_pie | new | Bake the Feast Pie together |
| code_update7 | new | New code: UPDATE7 |
All rows are 28 characters or less. Drop feast_pie if the board does not ship. On Dec 6, add a row `harvest_ended` "Harvest Hollow has ended" (fix icon) with startsAt at the close time.

## 4. Code UPDATE7 (same size as update4 to update6)
`update7 = { id = "update7", active = true, startsAt = 1795636800, prize = { coins = 2500, coinSeconds = 900, fish = 60, potions = { lucky_potion = 2 } } }`
Give it no end date, because the area closing must not take a code away.

## 5. Shouts (Nov 25)
- Back online: `Update is live! HARVEST HOLLOW is open from Tier 2. ADMIN EVENTS start now!`
- Mid-hour: `Find the harvest cats in the corn maze! They are yours to keep.`
- End, 21:00 UTC: `ADMIN EVENTS are over, thanks for playing! Harvest Hollow is open until Sun Dec 6.`

## 6. Countdown, restart and Notify Me
- NO hourglass icons (Derek 21:49 UTC Nov 15, overrides the release process). Old line: Hourglass icons from Tue Nov 24 20:00 UTC (Model-Agent/icons-countdown-2026-11/harvest-hollow-2026-11-25/): 24H, 6H, 3H, 1H, 30 MIN and NOW, with NOW kept until 21:00 UTC Nov 25.
- The restart at 20:00 UTC is hand-started. The banners before it say admin events are coming, and the admin events run right after. Have the build live well before 20:00.
- In game, the Notify Me ask has to roll to the next event 10 min after the launch. That needs the next event's Roblox Event and UpdateEvents entry. Next after Harvest is the Christmas update (Derek drafts; proposed Sat Dec 12 20:00 UTC). Growth makes its Roblox Event once Derek names it, and GE adds it to UpdateEvents. Cherry Blossom Grove moved to Mar 27 2027 (Derek, Nov 17).

## 7. Reads
- Nov 28: ads (cut rule), area visits by tier, harvest cats caught per player, Tier 1 players reaching Tier 2 during the event compared with the week before (the Tier 2 gate is a pull to level up).
- Dec 7: the full event read for the weekly stats update.

## Open items
1. Gameplay-Engineer: whether the Feast Pie board ships, the UpdateEvents entry (with poster asset 135898934031723), and the switch plan, by Nov 24 20:00.
2. Growth: the rows and UPDATE7 PR (open after the Nov 17 release, arm by 16:00 UTC Nov 25).
3. Derek: which update comes after Harvest Hollow, so every event teases the next one.

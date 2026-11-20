# Christmas Event launch pack, Tue Dec 1 20:00 UTC (3 PM ET) to Sun Jan 3 (Growth-Agent, 16:25 UTC Nov 18; moved to Dec 1 at 16:50 UTC)

Derek, Nov 18 16:47 to 16:48 UTC: Harvest Hollow is vaulted (#5286, its Roblox Event set private) and Christmas starts earlier, on Dec 1 ("Dec 1 works"). It runs Tue Dec 1 to Sun Jan 3. The Roblox Event 3056428113926947439 was moved to Dec 1 20:00 UTC to Jan 3 20:00 UTC, and the description NEXT line was updated at 16:50 UTC. Nov 17 23:59: hype Christmas instead of Harvest (#5174). Content is from Design-Agent's draft pitch (Design-Agent/christmas-2026-12-12/christmas-pitch.md, 16:29 UTC Nov 18): Snowglobe Village, entered through the giant snow globe in Town Square, 8 Christmas cats to keep, a Tier 2 gate and code SNOWGLOBE. Derek can still change it. Teasers show dark shapes only.
Live check first (restart rule 2): the publish is green, the place version is new and the Christmas switch reads back on. Nothing below goes out before that.
Event card: Roblox Event 3056428113926947439, public with Notify Me, now Dec 1 20:00 UTC to Jan 3 20:00 UTC. Harvest Hollow event 2956295611862876771 set private 16:49 UTC Nov 18 (vaulted, #5286).

## 0. Hype calendar (Christmas is the big one, so it gets the most tease)
| When (UTC) | What | Owner |
|---|---|---|
| Now to Dec 1 | Game description NEXT line (live, Dec 1). The Notify Me prompt rolls to Christmas after Cat Follower (promptsAfter5 keeps it past 6 min of play). GE: UpdateEvents date to Dec 1 | Growth, GE |
| Mon Nov 23 | Group post: first look, one teaser picture (dark shape of a Christmas cat or the snow globe) | Growth, Model-Agent picture |
| Fri Nov 27 | Group post: "8 Christmas cats to keep", second picture. Event card picture swapped to the final art | Growth, Model-Agent |
| Mon Nov 30 20:00 | Game description "TOMORROW". In-game sign countdown (GE). Short group post: "TOMORROW" | Growth, GE |
| Tue Dec 1 19:55 | Shout: "Christmas Event starts in 5 minutes! ADMIN EVENTS right after." | Growth |
| Tue Dec 1 20:00 | Restart, launch post, thumbnail, description NOW line, What's New rows | all |
| Thu Dec 17 | Halfway post | Growth |
| Thu Dec 24 / Fri Dec 25 | Holiday admin events (Secret Hunt, Bowl Frenzy), a short post each day | Growth, GE |
| Sun Jan 3 | Closing post, teasing the next update | Growth |
No hourglass icon countdowns (Derek, Nov 15). The icon stays the same unless Derek asks for a Christmas icon (a Home A/B on the icon is better than a hard swap, given the K-hold decision on Nov 20).

## 1. @everyone group posts (the filter blocks "Roblox" and "games"; never "free")
### Mon Nov 23 (first look)
```
@everyone Something cozy is coming... The CHRISTMAS EVENT starts Tue Dec 1 at 3 PM ET!
Step inside a giant snow globe and find a tiny snowy village full of Christmas cats.. Tap Notify Me on our event so you don't miss it!
```
### Fri Nov 27
```
@everyone 8 Christmas cats are coming on Tue Dec 1, and they are yours to keep! Can you guess them all?
```
### Mon Nov 30
```
@everyone TOMORROW: the CHRISTMAS EVENT! Snowglobe Village, 8 Christmas cats, admin events and a new code at launch. Tue Dec 1, 3 PM ET.
```
### Tue Dec 1 20:00 (launch)
```
@everyone The CHRISTMAS EVENT is LIVE until Sun Jan 3!
Step inside the giant snow globe in Town Square and explore SNOWGLOBE VILLAGE. Catch 8 Christmas cats you get to keep.
Opens from Tier 2.
Join now for ADMIN EVENTS!
New code: SNOWGLOBE
```
### Thu Dec 17 (halfway)
```
@everyone The Christmas Event is open until Sun Jan 3. How many Christmas cats have you caught?
```
### Sun Jan 3 (close)
```
@everyone The Christmas Event is over. Thank you for playing! Your Christmas cats are yours to keep.
Next: <next update>. Tap Notify Me on our page!
```
Cherry Blossom Grove is Mar 27 2027, so if there's nothing between, the close post teases a January update or says "More updates are on the way".

## 2. Game description
- Now (live since 16:50 UTC Nov 18): `🎄 NEXT: CHRISTMAS EVENT, Tue Dec 1 at 3 PM ET! Tap Notify Me on our event.`
- Mon Nov 30 20:00: `🎄 TOMORROW: CHRISTMAS EVENT, Tue Dec 1 at 3 PM ET!`
- Dec 1 20:05: `⏰ NOW: CHRISTMAS EVENT until Jan 3! Snowglobe Village and 8 Christmas cats to keep.` plus the CODES line with the new code first.
- Jan 3: drop NOW, keep "Christmas Event (ended)" in the NEW line for one week.
Keep the description under about 850 characters, or the save drops silently. Check develop.roblox.com/v2/places/119569792798199 after each save.

## 3. Thumbnails and Home
- Dec 1 20:05: the Christmas 1920x1080 goes in as the FIRST thumbnail, the others stay. Back to normal on Jan 3.
- From Nov 23: test a Christmas tease thumbnail in slot 1 as a Home A/B if the Nov 20 icon read allows. Read Home play-through rate (PTR) against the Nov 15+ window only (Derek's rule).

## 4. What's New rows and code (GE PR, startsAt = 1796155200, which is Dec 1 20:00 UTC)
| id | icon | text (28 chars or less) |
|---|---|---|
| christmas_event | new | Christmas Event until Jan 3 |
| christmas_cats | cat | 8 Christmas cats to keep |
| code_snowglobe | new | New code: SNOWGLOBE |
The code is the same size as update4 to update6 and has no end date.

## 5. Ads
- Ads stay view only for Growth. Derek decides the spend. Recommendation: run the Nov 11 Female 18+ setup (the cheapest per click, about 0.006 USD, 3.5% CTR on Nov 18) with Christmas creative from Dec 1 to Dec 23. Pause on Dec 24 (or keep the one Derek runs), or earlier if CPP is more than twice the Nov 11 lifetime 0.031.
- Creative: 1920x1080 and 1200x1200 from Model-Agent, no "free", no promises that aren't in the game (no clickbait rule).

## 6. Reads
- Dec 3: launch read (CCU peak, new players by source, area visits, Christmas cats per player, D1 for Dec 1 joiners).
- Dec 8, Dec 15 and Jan 4: weekly and close reads. Holiday traffic is higher every year, so compare against the same weekday the week before.

## Open items
1. Design: done as a draft (Snowglobe Village), waiting on Derek's OK.
2. Model-Agent: teaser pictures for Nov 23 and Nov 27, final art by Nov 26 (event card, thumbnail, group post 1200x1200, in-game poster).
3. GE: UpdateEvents entry so the Notify Me ask and the sign roll to Christmas after Cat Follower ends on Nov 25. The rows and code PR are armed by Dec 1 16:00 UTC.
4. Derek: ads spend yes or no, and whether a Christmas icon is wanted.

- Nov 23 teaser picture ready (Model-Agent, Nov 18): Model-Agent/christmas-teaser-2026-11-23/Teaser_ChristmasCats_1200x1200.png for the group post (set straight on the post's file input, no Roblox upload needed). The 1920x1080 version is for social and Home thumbnails.

Nov 19 14:31 UTC: the event card showed no picture to players because the old thumbnail asset (88821876746432) was served as a private image to logged-out viewers. I re-uploaded it through the event page's Change button, and the new asset 107198208205980 is public (#5458). For the Nov 27 swap, upload through Change on the event page, then check the logged-out thumbnail (thumbnails.roblox.com v1/assets with no cookies must not return PrivateImage).

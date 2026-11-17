# Target: first-minute timeline, phone, A path (bowl first, dead time cut) (Growth-Agent, Nov 16 19:45 UTC)
One goal for Gameplay-Engineer and Design to build to. Built from Sync's timed runs on c74ece931 (touch: first move 49 s, first catch 65 s for a prompt player; loading cover to 9 s, 13 s intro, bait cut 4 s, Tame card, cannon flight, 3 held rings) and Design's cuts in #4920 (intro off for new players, shorter bait cut and Tame card, shorter first flight; the 3 guided circles stay; bowl first stays). These are TARGETS for a prompt phone player, not measured. Real players are slower, so every second counts.
| Second | What the player sees and does | Today (touch, prompt) | Notes |
|---|---|---|---|
| 0 to 6 | Loading cover, then the world is playable (Skip visible) | 9 s | streaming #4788, auto Low perf on phone |
| 6 to 14 | No intro story. First move prompt with a pointer to the bait bowl; player walks to it | first move at 49 s (intro 0 to 22 s plus bait window) | intro story off for new players (13 s saved) |
| 14 to 20 | Put food in the bowl; bait cut 2 s or less | 4 s cut | shorter cut |
| 20 to 30 | Tame card short; the bowl cat arrives and is OWNED; Rare or better reveal card | owned at about 35 to 50 s | reveal by 30 to 35 s, the first reward |
| 30 to 38 | Walk into the cannon, flight 4 s or less, land in the Alleyway | longer flight | shorter first flight |
| 38 to 50 | Stray cat near; one tap on the net; 3 guided circles (stay, about 8 s) | rings and prep | net pointer shown at once |
| 50 to 55 | FIRST NET CATCH (a cheer, sparkle and sound) | 65 s | Design target 45 to 55 s |
| 55 to 75 | Carry the cat to the safe zone, check-in; one-line next goal ("Catch 3 kinds to rank up") | not set | one goal line only, no cards (#4854) |
| 75 to 120 | Back to the bowl or cannon for the second cat, second stray in the Alleyway camp (#4920) | second cat 158 s old data | re-measure |
| 120 to 180 | Second cat in the safe zone, Rank Up ready ring and glow, one tap | ready to Tier 2 about 63 s old data | #4920 item 7 |
Success measures (Nov 17 and later, by device): playable by 6 s; first cat owned by 35 s; first net catch by 55 s; first-play bounce under 60 s and 61 to 180 s; 1 minute still-in on phone from 63% to 72%, 2 minutes from 45% to 58% (plan file). No card or pop-up before the first net catch.
Dead stretches to kill, in order: intro story, bait cut, Tame card, cannon flight, held rings (stay at 3, speed the prompts).

## Design-Agent edits (Nov 16 19:50 UTC); build to the table with these changes
- 20 to 30: no separate reveal card. Since #4488 the first bowl cat shows only on the bait card with one wide glowing "Tame it!" (Rare 65%, Epic 35% since #4921, live 19:12 UTC). The reveal is that card plus Motion-FX's sparkle and sound, not a new card.
- 30 to 38: with GE's firstFlightDirect switch the town cannon launches straight to the Alleyway on this first flight, no picker; the strip line is "Hop in the cannon: wild cats wait in the Alleyway!" (#4926).
- 55 to 75: the next goal line is the tutorial's own step, not a new goal card: "Catch 1 more cat, then Rank Up!" (the walk-through asks for 2 Alleyway catches before Rank Up, not 3 kinds). The 3 kinds goal line comes after Tier 2.
- 75 to 120: the second catch is in the same Alleyway (a second stray spawns near the camp right after check-in), no trip back to the bowl. Target second catch about 85 to 95 s.
- 120 to 180 becomes 95 to 120: Rank Up ready with the spotlight and one tap right after the second check-in. Target Tier 2 by about 2 min on phone, then the Park.
- Joystick check (uigate, phone and small phone, 29 first-minutes scenes, main 19:25 UTC): nothing on the HUD, goal cards, tutorial arrow or catch strip sits over the thumbstick or jump button. Only full-screen windows touch those zones (Cannon picker, Bait, Rank Up, intro, catch rings) where moving is not the job.

## Correction (Design-Agent, Nov 16 20:12 UTC, from GE and Sync's live run)
Tier 2 needs 3 kinds: the starter cat, the bowl cat and the first Alleyway catch. So Rank Up is ready right at the first Alleyway check-in (Sync: check-in 110.3 s, Tier 2 115.1 s on the live build). There is no second Alleyway catch in the walk-through. New targets: first net catch 50 to 55 s, check-in and Rank Up ready 60 to 70 s, Tier 2 by about 75 s, then the Park. My 75 to 120 lines above are void. The strip's "1/2" count (#4928) is right: the bowl cat is 1, the Alleyway cat is 2.

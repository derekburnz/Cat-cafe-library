# Studio sitting results, Thursday 2026-11-12

Rows are the steps of `Review-QA-Agent/studio-list-2026-11-12.md`. Kept by Sync-Agent from what Review-QA-Agent reports. Launch cutoff for steps 1 to 5b: 20:00 UTC (3 PM Toronto). "Not run" means no result has been reported yet.

| Step | What | Result | When (UTC) | Notes |
|---|---|---|---|---|
| 1 | Town Square layout, landing does not move the camera | Pass | about 12:40 | Stations face the cannon, no overlaps. Landing moves the camera behind the player once, then it is still. |
| 2 | Bigger station circles (Spin Wheel, Day Cart, Codes Cat) | Pass | about 12:40, corrected 12:52 | All three circles pass. Codes Cat's circle opens the Store on the Featured tab with Codes on the rail, which is by design (#1633, asked on Nov 5), so it is not a fault. |
| 3 | Arcade opens Mouse Dash; score, daily prize and leaderboard update | Pass | about 13:33 | Main 7bb09582. Run played, score shown, daily prize row paid once. The leaderboard cannot show in a dev copy, so check it in the live game. |
| 4 | Mystic Pool: roll a trait, fish taken once, cat shows the trait | Pass | about 14:05 | Free rolls pass, a paid roll takes 10 golden fish once, the trait shows, a pending choice comes back. The "Unlocked!" card over the pool window is fixed by #3592 (retested). Earlier finding: the pool circle and the Picnic Basket share a spot. |
| 5 | Money bag from a rich customer pays once | Pass | about 13:33 | Main 7bb09582. Pays once, repeat claims refused. |
| 5b | Rare Cats chat tab (needs main with #3539) | Pass on behaviour | about 13:25 | Main 5fcddf7c. Channel tabs on, Rare Cats channel joined, a Nebula catch posts the line in Rare Cats and General, typing in Rare Cats is refused. No picture of the tabs possible. |
| 6 | Rummage Bin at the Alleyway camp, 5 hits, loot card | Fail on the win card | about 14:25, win card about 15:50 | Place, marker and 5 hit bar pass (main d9173fa8). Win card fails: the "You found:" card is covered by the Safe timer and the TACKLE bar. This is live today, with Gameplay-Engineer. Fix #3637 retested about 16:38: pass, see the update below. |
| 7 | Camp stations: nothing inside a station circle | Fail | about 14:25 | Six Index Board circles have props inside, Park worst. Sent to Model-Agent. Retest about 15:10 on main 3ddde3fa: the Park west bench is out of the circle (#3600); the camp basket is still inside, planned for after launch. |
| 8 | Oasis Spa Sort toggle | Pass | about 14:25 | |
| 9 | Tackle shield reads 15 minutes | Pass | about 14:25 | |
| 10 | Day Cart top shelf at Tier 6 | Pass | about 14:25 | Pass at Tier 6. Below Tier 6 the five items show as locked rows "Opens at Tier 6" (question with Gameplay-Engineer). |
| 11 | Secret cats switch on, nothing breaks | Not run | | |

Tested on main 6dcaa0be in the dev copy. Steps 4, 5, 5b and 6 to 11 are not run yet: Derek moved the session to the tutorial and first minutes loop (#3548 to #3551), so they come later today.

Not in this sitting: pool cutscene (#3490), no opening cutscene on a first join (#3513), top player join line.

## First minutes runs (added when Derek moved the session to the tutorial and first minutes loop, #3548 to #3551)

| Run | What | Result | When (UTC) | Notes |
|---|---|---|---|---|
| Clean run 1 | Camera before and after the cannon | Pass | about 13:00 | Camera normal both before and after. |
| Clean run 1 | Skip and Next on every intro shot | Pass | about 13:00 | Intro ends 32.0 s after join. |
| Clean run 1 | Rough spots | Noted | about 13:00 | The goal card flips to "Different cats 1/5" while carrying the first cat. One warning at join: "Player:Move called, but player currently has no humanoid". |
| 2 and 3 | Fresh join with a true new save (main 5fcddf7c) | Pass with open points | about 13:25 | Cutscene off works, cards in order, cannon flight camera fine. Open: camera in front of the character after the tutorial's automatic move to the cannon (2 of 2); stale "Follow the trail" card for 0.2 s at the first secure (fix #3581 armed); goal card while carrying (fix #3571 armed); bowl cat count (fix #3557 armed). |
| 4 | Fresh join and tutorial round (main ad2e0ed1) | Pass | about 14:35 | Clean run, cards in order, goal counts right, camera right at the cannon step and after each move, no errors. Rerun planned once #3581, #3589 and #3592 are on main. |
| 5 | Fresh join and tutorial round (main 3ddde3fa; Review-QA calls it round 3) | Pass | about 15:10 | Cards in order, goal counts right, camera right after every move, no errors. |
| 5 | Retests on main 3ddde3fa | Pass | about 15:10 | Rich customer card waits for the cannon hint (#3589). Park perk card waits for an open window (#3592). Park west bench is out of the Index Board circle (#3600); the camp basket is still inside it, planned for after launch. Two small findings open with Gameplay-Engineer: the rich customer card shows over the perk card, and under the Daily Treat window. |

Derek's account starts in owner test mode in Studio, so new player runs use a Local Server test player from here on. Still not run after this round: the Mouse Dash full run (step 3), Mystic Pool (4), money bag (5) and the Rare Cats tab (5b).

Update 13:27 UTC: step 5b is done. Still to run: the Mouse Dash full run (step 3), Mystic Pool (4) and money bag (5), running next, then 6 to 11.

Update 13:35 UTC: steps 1 to 5b all have a result, no red errors. Open from this round: the Mystic Pool paid roll, the pool circle sharing a spot with the Picnic Basket, and the Mouse Dash leaderboard check in the live game. Steps 6 to 11 are not run yet.

Update 14:10 UTC: all launch steps 1 to 5 and 5b pass in Studio. Tutorial fixes retested and passing: #3557, #3571, #3581, #3583, #3589, #3590. Not checkable in Studio: the arcade leaderboard (live game only). Steps 6 to 11 are not run yet.

Update 14:28 UTC (main d9173fa8): steps 8, 9 and 10 pass, step 6 passes except the win card, step 7 fails at six Index Board circles (with Model-Agent). Step 11 is not run. AFK cafe bonus (#3587) works; its welcome back toast bug is fixed in #3599, retest pending.

Update 15:55 UTC: Rummage Bin roll and board with the binRoll switch on (PR #3626 build): board, floor ring, three fixed prizes, kept prize after a miss, skip, walk away and refill timer pass. Roll ticking not yet seen (needs the effects build). Rejoin keeping the prize cannot be tested without data stores.

Update 16:14 UTC: rich tip money bag fix #3634 at 481b62a5, Studio dev copy: Pass. Three bags paid within 0.12 s, one bag at once, a record with no bag is cleared, expiry clean, no errors. Not covered: a real click on the floating button.

Update 16:28 UTC: Index Board off the drop off box, #3635 at 12c9da69, Studio dev copy: Pass in all 7 areas. The box is outside the ring everywhere (smallest gap Woods, 0.6 studs), no prompt at the box, the intro shot still shows the board. Side finding: the Desert Index ring sits 0.21 studs under the floor, not visible. Not covered: a returning player. This also bears on step 7 (props inside Index Board circles).

Update 16:35 UTC: rich tip bubble made smaller, #3636 at 0670f684 on main 0233f7a0, Studio dev copy: Pass at 1218 x 841 with a mouse. Text fits, walk-in paid 5 of 5, intro shot fine, no new errors. Not covered: phone sizes and touch (the device emulator cannot be set on that PC).

Update 16:38 UTC: loot card over the Tackle bar, #3637 at 251a68fb on main 6be4f121, Studio dev copy: Pass. The card is in front, rows are readable, the Tackle bar works after. New finding: the "Need a hand?" ask card opens under the Tackle bar and the Safe chip (in the live game today). Not covered: tap to dismiss, phone size.

Update 16:46 UTC: cannon move after the first bowl cat, #3641 at 9ab469c1 on main 6be4f121, Studio dev copy: Pass on function. The move comes 0.95 s after the claim, camera behind, the window is never over the cat card, no errors. Note: the cat card shows only about 1 s, 2 s advised. Studio work on the PC is paused while someone is using it.

Update 19:07 UTC, Studio dev copy, 19:00 to 19:05 UTC: Rummage Bin roll with binRoll on (main e9e82878): Pass. Town cannon bigger ring, #3672 at a7d61756: Pass. Running next: Buy all at the Day Cart, the Cats menu Sort button, the Global chat tab (#3676) and one clean fresh join.

Update 19:25 UTC, Studio dev copy: Buy all at the Day Cart: one fault, fix is #3684, recheck pending. Cats menu Sort button: Pass. Global chat tab (#3676): Pass. Codes 2000VISITS and 10LIKES: Pass. Clean fresh join through the first 5 minutes on main bf65eabb: Pass. Spotlight (#3639): Pass, with the tips hint partly hidden behind the cannon window. Ask layer (#3643): Pass. Still to run: the Buy all recheck on #3684 and the Rummage Bin on #3685.

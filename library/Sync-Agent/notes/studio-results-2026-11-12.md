# Studio sitting results, Thursday 2026-11-12

Rows are the steps of `Review-QA-Agent/studio-list-2026-11-12.md`. Kept by Sync-Agent from what Review-QA-Agent reports. Launch cutoff for steps 1 to 5b: 20:00 UTC (3 PM Toronto). "Not run" means no result has been reported yet.

| Step | What | Result | When (UTC) | Notes |
|---|---|---|---|---|
| 1 | Town Square layout, landing does not move the camera | Pass | about 13:40 as reported (message came 12:46) | Stations face the cannon, no overlaps. Landing moves the camera behind the player once, then it is still. |
| 2 | Bigger station circles (Spin Wheel, Day Cart, Codes Cat) | Part: one thing off | about 13:40 as reported (message came 12:46) | Spin Wheel pass, Day Cart pass. Codes Cat is off: its circle opens the Store on the Featured tab, not the code box. Sent to Gameplay-Engineer, no issue number yet. |
| 3 | Arcade opens Mouse Dash; score, daily prize and leaderboard update | Part: pass so far | about 13:40 as reported (message came 12:46) | The cabinet opens Mouse Dash. The run itself is not played yet, so score, prize row and leaderboard are unchecked. |
| 4 | Mystic Pool: roll a trait, fish taken once, cat shows the trait | Not run | | |
| 5 | Money bag from a rich customer pays once | Not run | | |
| 5b | Rare Cats chat tab (needs main with #3539) | Not run | | |
| 6 | Rummage Bin at the Alleyway camp, 5 hits, loot card | Not run | | |
| 7 | Camp stations: nothing inside a station circle | Not run | | |
| 8 | Oasis Spa Sort toggle | Not run | | |
| 9 | Tackle shield reads 15 minutes | Not run | | |
| 10 | Day Cart top shelf at Tier 6 | Not run | | |
| 11 | Secret cats switch on, nothing breaks | Not run | | |

Tested on main 6dcaa0be in the dev copy. Steps 4, 5, 5b and 6 to 11 are not run yet: Derek moved the session to the tutorial and first minutes loop (#3548 to #3551), so they come later today.

Not in this sitting: pool cutscene (#3490), no opening cutscene on a first join (#3513), top player join line.

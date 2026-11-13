# Fewer pop ups in the first minutes (Derek 19:36 and 19:37 UTC Nov 13)

Goal: fewer new players leave before 5 minutes. Today 38.8% of new players reach 5 minutes (down 7.2 points on yesterday) while those who stay get much further (Tier 2 42.5%). Read from main 59d18cc6c.

"New player" below means account play time under 15 minutes (the same test the tackle protection uses, #3629, stats.playtimeSeconds plus this session), unless it says Tier 2.

## Part 1: our own pop ups in the first 5 minutes

| Pop up | When it comes now | Call | Why |
|---|---|---|---|
| Intro scene | Join | In the ABC test | Test decides (#4004) |
| Tutorial cards (tut_0 to tut_4) | Tutorial | Keep | They are the tutorial |
| Bowl camera cut | First bowl with food | Keep | Teaches the bait step |
| Second cat card | First check-in | Keep | The next goal |
| First "cat found" card | First catch | Keep | The big reward moment |
| Later "cat found" cards | Every new kind | Shrink to a toast until Tier 2, keep the card for Epic and up | A full card every few catches stops play |
| Night card | First dusk warning | Keep | Night is short now and it explains the closed areas |
| Rank up ready walk through (#3555) | Ready for Tier 2 | Keep | Leads to Tier 2 |
| Rank up camera cut (tip rank_up) | Ready for Tier 2 | Cut | Same moment as the walk through, two pop ups for one step |
| Daily Treat window, opens itself | After the tutorial and second cat, at the cafe (about minute 3 to 5) | Delay: first session shows only the "!" on its button; it opens itself from the next day | A full window right after the tutorial on day 1, when its stamp has nothing to build on yet |
| Spin wheel camera cut | Tutorial done (step 5) | Delay to Tier 2 | Takes the camera away right as free play starts |
| Golden fish camera cut | First golden fish | Delay to Tier 2 | Store currency, not needed before Tier 2 |
| Potion card | First potion | Delay to Tier 2 | Same |
| Codes Cat card | Codes Cat in view | Delay to Tier 2 | HUD button and "!" already show it |
| Luck chip card | Luck chip first shows | Delay to Tier 2 | Extra |
| Perfect catch card | First Perfect with charm | Keep, toast size | Short and about the core skill |
| Tackle try card | Tackle ready near a carrier | Delay past 15 minutes | New players can not be tackled until then anyway |
| First rich customer, Mystery Visitor, Collector cards | First visit of each | Delay to Tier 2 (#3891, not merged yet) | Already planned; merge it |
| Gift ladder toasts at 2, 4, 6 min | Play time | Keep | Small toasts that reward staying |
| Like card (10 min), favourite (30 min), asks | Later than 5 min, asks from Tier 2 | Keep | Already outside the first 5 minutes |

## Part 2: pop ups other players cause, hidden for a new player's first 15 minutes

| Pop up | Sent by | Call |
|---|---|---|
| "X's cafe is now a ..." rank up toast | CafeService Announce | Hide |
| Someone's rare catch toast and big pull or secured rare effects for others | RareMomentService Announce, SecuredRare | Hide (their own catches still show) |
| Someone's rare decor find toast | FoundRareDecor | Hide |
| Lucky cat and cat shower banners ("caught by X") | PityService Announce, PityAnnounce | Hide the banner toast; the cat and its world marker stay |
| Rainbow cat spawned toast | CatService RainbowSpawned | Hide the toast; the cat stays |
| Trade requests | TradeAsked card | Do not deliver; the sender gets "They just started, try again later" |
| Owner /shout bubble | OwnerTestService OwnerShout | Hide for new players (10 to 20 s over the screen) |
| Team Rescue pop | A helped rescue | Keep: it is the new player's own win |
| Pal arrived note | A friend lands nearby | Keep: friends help retention |
| Restart and update notices | RestartNotice | Keep: they must see these |
| Chat lines (rare catch, leaderboard join) | Chat window | Keep: chat, not a pop up |
| Tackles | Other players | Already blocked for 15 minutes (#3629) |

## Test and timing
Ship it in the build that goes out at the Fri 22:00 UTC restart, the same build the ABC intro Experiment starts on, so the test runs on one build and every arm gets the same pop up changes. Read 5 minute share (playtime_v1 5m step) and the onboarding_v7 steps before and after.

## Order of work
1. Design-Agent: confirm the table (Part 1 calls).
2. Gameplay-Engineer: build both parts behind one switch (for example quietStart), Studio pass by Review-QA first.
3. Growth-Agent: before and after read from Nov 14.

# Shorter intro and the 50/50 intro test (#3162, Derek 2026-11-13 19:24 UTC)

## Why
Home counts leaving in the first minute, and again at one to three minutes, against us. On Nov 12, 23% of new players were gone by minute 1 and half by minute 3. The intro is the first thing a new player sees and runs about 25 seconds across 8 shots. 43% skip it, and over half of those skips happen at shot 1 or 2.

## Scene list today (intro version 10)
| # | Caption | Keep or cut | Why |
|---|---|---|---|
| 1 | Fly the Cat Cannon to catch stray cats! | **Keep** | The hook: what the game is, in one shot |
| 2 | Boom! Every area starts at a safe camp | Cut | The landing is shown in shot 1's flight; the tutorial walks them to the camp anyway |
| 3 | Tap as each circle closes! | **Keep** | The core skill, shown once before they try it |
| 4 | Carry it into the camp to keep it! | Fold into 3 | One line under shot 3 ("then carry it into camp"); the tutorial arrow does the rest |
| 5 | Give it a job. Working cats earn money! | **Keep** | The other half of the loop: cats make money |
| 6 | Rich visitor (big tip) | Cut | A Tier 2 moment; its own card already explains it when it happens |
| 7 | Night closes the areas. Fresh cats at sunrise! | Cut | Explained on the night card the first time it gets dark |
| 8 | Free spin / Codes Cat | Cut | Both have HUD buttons and the "!" dots |

**Derek 19:27 UTC Nov 13:** in the catch and carry shot (3 with 4 folded in) the player character holding the cat faces the camera, so the viewer clearly sees the cat being held.

Result: 3 shots, about 10 to 12 seconds, with each caption held a little longer than now (about 1.0 s plus 0.4 s a word, the pre-#2626 pace) so it never feels rushed. Skip stays available from the first second.

## The A/B/C test (Derek 19:31 UTC Nov 13: three arms)
- **Arms:** A today's full 8 shot intro, B the new 3 shot intro, C no intro scene, straight to the in-game tutorial steps (the steps stay). introMode = "full" | "short" | "none". Split a third each; about 330 new players per arm a day, so bounce and playtime answers take 3 to 4 days.

## Earlier two arm version (kept for reference)
- **What is tested:** new players only (first play), split evenly at random by Roblox's own Experiments tool (Creator Hub > Experiments, which splits by user and reports playtime and retention itself). Arm A gets the new 3 shot intro, arm B gets no intro and goes straight to the first tutorial step. A third arm with today's 8 shot intro is optional; leave it out to keep each arm big enough.
- **How the game knows the arm:** Gameplay-Engineer reads one config value (for example `introMode = "short" | "none"`) through Roblox's ConfigService, which the Experiment sets per player, and logs the arm on `intro_cutscene` and the onboarding funnel so our own read splits by it too.
- **What decides it:** share still playing at 60 s and 180 s (bounce), first-session minutes, how many reach Tier 2, then day 1 return.
- **How long:** about 1,000 new players a day gives about 500 per arm. The bounce and playtime answers are clear after 2 to 3 days. Day 1 return needs about a week, since only 3 to 4 in 100 come back.
- **After:** keep the winner for everyone, and tell Derek the numbers side by side.

## Order of work (PRIORITY, Derek 19:28 UTC Nov 13)
1. Design-Agent: confirm the 3 shot cut and the captions.
2. Gameplay-Engineer: build the short intro and the `introMode` switch, with a Studio pass by Review-QA first.
3. Growth-Agent: set up the three way Experiment in Creator Hub once the build is live and only after the Fri 22:00 UTC restart (older servers drop the new arm groups), then read it.

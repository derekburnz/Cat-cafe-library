# Do players skip the tutorial scenes?

Growth, Nov 20 2026. Custom events from Creator Hub, Nov 18 to 20 UTC (Nov 20 partial). Every new save gets the short 3 shot intro (version 11).

## Answer
Yes, worth removing. More than a third skip the intro and almost nobody is held by it.

Correction, Nov 20 12:10 UTC: an earlier version said the wait in front of the intro loses more players than the scene. The funnel does not back that. It shows only 3.5% (Nov 18) and 6.1% (Nov 19) lost between loaded and the first move, so the quit_scene count below overstates quits before the intro. The skip rate is the reason to remove it. Design's new start (issue #5533) drops the intro (switch noIntro) and the Bait window.

## Intro
| | New saves | Saw a first shot | Skipped on first play | Share |
|---|---|---|---|---|
| All | 1,708 | 1,440 | 533 | 37% |
| Phone | | 748 | 316 | 42% |
| Tablet | | 396 | 124 | 31% |
| Computer | | 204 | 80 | 39% |
| Console | | 92 | 13 | 14% |

- Skippers watch about 4.4 s before skipping (phone 4.7, tablet 4.2, computer 4.1, console 3.7; averages, the dashboard has no medians). Half skip during shot 1 (268 of 533), then shot 3 (117), shot 5 (95), shot 4 (54).
- 16% of new saves never see a first shot. The still wait before the intro is 11.9 s on phones, 8.0 on tablets and consoles, 6.2 on computers. In quit_scene, 487 players left at intro_start (loaded, no shot yet) against about 47 during the shots.

## Other scenes
- First bait cutscene: 1,259 skipped, 347 watched, 158 had none. 78% of those who got it skipped.
- Tip scenes (tip_shown): 511 skipped of 1,860, 27%. Most shown: park_first 957, reveal_park 904, companion_unlock 365, station_cut_3 347.

## What I cannot say
Whether skippers stay longer than watchers. These events are totals, not per player. The only earlier test (Nov 13, 74 players) had playtime 20.8 min with no intro, 14.8 with the short one and 5.3 with the full one, too few to trust but pointing the same way.

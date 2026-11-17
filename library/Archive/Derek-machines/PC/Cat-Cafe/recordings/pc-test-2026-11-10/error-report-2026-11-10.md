# Creator Hub Error report, live game, last 24 hours (TASK 34), 2026-11-10 ~17:20 UTC

Read only (Creator Hub > Analytics > Error report, Last 1 day, half hours, all place versions). Nothing changed.
For Research-Agent. Previous report: Nov 9 11:15 UTC (before versions 486-492).
Screenshots: `../images/error-report-2026-11-10-1-overview.jpg` (total and chart), `-2-top.jpg`, `-3-rows.jpg`, `-4-rows-lower.jpg`, `-5-sound-asset-expanded.jpg`.

**Total: 117 errors and warnings in 24 h, down 62.4%** from the period before. 41 distinct messages. The chart peaks at about 11 per half hour around 07:00 local (12:00 UTC), mostly server warnings.

## Old errors (Nov 9 report) vs now
| Old error | Old count | Now (24 h) |
|---|---|---|
| Two HUD script errors | 51 each | **Gone** (not in the 41) |
| PBR texture "Failed to load object" | 27 | **Gone** |
| RescueBegin rate limit | 20 | 2 (V469) |
| Animation load ("sanitized ID") | 18 | 2 (V446) |
| Mesh load | 15 | **Gone** |
| Sound load | 10 | 19 permission errors (NEW cause, see below) + 1 each DnsResolve, HTTP 502, NetFail, ConnectFail (network) |
| 15 s script timeout | 1 | 10 one-offs, **all on V482** (none on 483-492; fix #2950 shipped 12:38 UTC), plus 1 on V475 |

## New or notable
| Count | Type | First seen | Message | Note |
|---|---|---|---|---|
| 33 | Server warning | V477 | `[EventService] record 1 ignored: makeover-1109: already over` | Log noise from the finished makeover event; harmless but the top line |
| 19 | Client error | V482 | `Failed to load sound: Requester does not have permission for Asset.` (`rbxassetid://104681497739384`) | **Real bug, filed #3061**: the `sheetLate` sound sheet (Spa splash/chime, Museum bell, held-ring tick) was never shared with the game; needs asset-permissions `grant` |
| 6 | Server warning | V475 | `[Net] rate limit drops: DropCat x1` | Players spamming Drop |
| 5 / 4 / 3 / 3 | Server warning | V461-V475 | rate limit drops: Tackle, ClaimAchievement, InviteCard, BuyCornerShopAll | Expected guard |
| 3 + 3 | Server error/warning | V396 | `MemoryStoreService: InternalError ... HashMap.Get, pity` and `[PityService] could not read the Mythical timer` | Roblox-side, handled (keeps last timer) |
| 2 | Server warning | V475 | `[CatService] autopress_flag set ... over 95% Perfect in the last 50 circles` | Anti-autoclicker flag fired twice |
| 2 | Server warning | V461 | `DataStore request was added to queue` | Low |
| 1 | Server error | V482 | `DataStoreService: InternalServerError ... GetAsync` | Roblox-side |
| 1 | Client warning | V461 | `RunService: UnbindFromRenderStep removed different functions with same reference name` | Low |
| 1 | Client error | V409 | `Error in loading DateTimeLocaleConfig file of th-th` | Roblox engine |
| 1 each | Server warning | V472-V482 | rate limit drops: LaunchCannon, ClaimQuest, FeedCat, UsePotion, RankUp+RescueHelp x9, SwingNet, CatchPress, BuyCrateBundle | Expected guard |

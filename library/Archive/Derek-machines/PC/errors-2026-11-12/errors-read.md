# Error and crash log read: Catch a Cat Cafe

- Read time: 2026-11-12, about 02:57 to 02:59 UTC
- Source: Creator Hub, Monitoring: Error report, Crashes, Performance & Stability (place 119569792798199)
- View only. Nothing changed or dismissed; the only clicks were the date range filter.
- Times in the tables are as shown on the page (this PC's Eastern time).
- The Error report list shows count, severity, client or server, first seen time, first seen version and message. It does not show users affected or last seen. Roblox already replaces player names and ids with `<Player>` and `<PlayerId>`.

## Error report, last 1 day

Total errors and warnings: 843 (up 373.6%). 109 distinct messages. One spike of about 420 in a half hour around 10:30 to 11:00 PM on Nov 10, almost all server side.

| # | Count | Severity | Side | First seen | Version | Message |
|---|---|---|---|---|---|---|
| 1 | 396 | Error | Server | Nov 10, 10:49 PM | V498 | AnalyticsService: You have sent too many events. |
| 2 | 70 | Error | Client | Nov 8, 8:14 PM | V409 | Failed to load object. PBR textures may not be visible in game. |
| 3 | 56 | Error | Client | Nov 9, 2:49 AM | V446 | MeshContentProvider failed to process asset because 'could not fetch' |
| 4 | 26 | Error | Server | Nov 11, 10:43 AM | V501 | AnalyticsService: Event field CustomField02 is invalid. Because the field contains one of these characters: , " ' |
| 5 | 20 | Warning | Server | Nov 9, 6:09 PM | V475 | [Net] rate limit drops for user `<PlayerId>`: BuyCornerShopAll x1 |
| 6 | 19 | Warning | Server | Nov 9, 6:01 AM | V461 | [Net] rate limit drops for user `<PlayerId>`: ClaimAchievement x1 |
| 7 | 18 | Warning | Server | Nov 8, 3:12 PM | V403 | [OwnerTest] /event from `<PlayerId>` in a live server: dropped |
| 8 | 16 | Warning | Server | Nov 9, 6:08 PM | V474 | [Net] rate limit drops for user `<PlayerId>`: InviteCard x1 |
| 9 | 14 | Warning | Server | Nov 9, 5:59 AM | V461 | [Net] rate limit drops for user `<PlayerId>`: Tackle x1 |
| 10 | 13 | Error | Client | Nov 9, 2:49 AM | V446 | HSRDataContentProvider failed to process asset because 'could not fetch' |
| 11 | 10 | Error | Client | Nov 8, 9:24 PM | V409 | Error in loading DateTimeLocaleConfig file of th-th (Unable to load rbxasset://configs/DateTimeLocaleConfigs/th-th.json) |
| 12 | 9 | Warning | Server | Nov 10, 7:28 AM | V482 | [Net] rate limit drops for user `<PlayerId>`: LaunchCannon x1 |
| 13 | 9 | Warning | Server | Nov 9, 7:43 PM | V475 | [CatService] autopress_flag set for `<PlayerId>`: over 95% Perfect in the last 50 circles |
| 14 | 8 | Error | Client | Nov 8, 8:16 PM | V409 | Failed to load sound: NetFail |
| 15 | 7 | Error | Client | Nov 9, 2:49 AM | V446 | Failed to load animation with sanitized ID. Animation failed to load |
| 16 | 7 | Warning | Server | Nov 10, 2:18 PM | V494 | [Net] rate limit drops for user `<PlayerId>`: RankUp x1 |
| 17 | 6 | Warning | Server | Nov 9, 6:14 PM | V475 | [Net] rate limit drops for user `<PlayerId>`: FeedCat x1 |
| 18 | 6 | Warning | Server | Nov 9, 9:30 PM | V479 | [Net] rate limit drops for user `<PlayerId>`: ClaimQuest x1 |
| 19 | 5 | Warning | Client | Nov 10, 7:56 PM | V497 | Infinite yield possible on WaitForChild |
| 20 | 5 | Error | Server | Nov 8, 2:25 PM | V396 | MemoryStoreService: InternalError: Internal Error. API: HashMap.Get, Data Structure: pity. |

Also on the first page (ranks 21 to 25): DateTimeLocaleConfig id-id (5, client), "DataStore request was added to queue. If request queue fills, further requests will be dropped" (5, server warning, first seen Nov 9 V461), "Failed to load sound: HTTP 502" (5, client), "[VoidHub] No script for this game. Join the Discord..." (4, client warning, first seen Nov 11 V498: this text comes from an exploit tool running on a player's client, not from the game), "Failed to load sound: Timedout" (4, client).

## Error report, last 7 days

Total errors and warnings: 46,048. 176 distinct messages. Nearly all of it is one client error on Nov 7 (about 45k that day); every other day is close to zero on the chart.

| # | Count | Severity | Side | First seen | Version | Message |
|---|---|---|---|---|---|---|
| 1 | 41,813 | Error | Client | Nov 7, 3:41 PM | V296 | Maximum event re-entrancy depth exceeded for Object.AbsoluteContentSizeChanged when calling fitPerks on line 365 in Players.`<Player>`.PlayerScripts.Client.UI.Screens.CatCollection |
| 2 | 2,838 | Error | Client | Nov 7, 2:06 PM | V277 | Same message, fitPerks on line 364 in ...Client.UI.Screens.CatCollection |
| 3 | 396 | Error | Server | Nov 10, 10:49 PM | V498 | AnalyticsService: You have sent too many events. |
| 4 | 97 | Error | Client | Nov 8, 8:14 PM | V409 | Failed to load object. PBR textures may not be visible in game. |
| 5 | 74 | Error | Client | Nov 9, 2:49 AM | V446 | MeshContentProvider failed to process asset because 'could not fetch' |
| 6 | 51 | Error | Client | Nov 8, 6:14 PM | V408 | Players.`<Player>`.PlayerScripts.Client.UI.Screens.HUD:4298: attempt to index nil with 'Position' |
| 7 | 51 | Error | Client | Nov 8, 6:14 PM | V408 | Same HUD:4298 message, listed as a second row with the same count |
| 8 | 51 | Error | Client | Nov 8, 6:14 PM | V408 | Players.`<Player>`.PlayerScripts.Client.UI.Screens.HUD:4147: attempt to index nil with 'GetChildren' |
| 9 | 41 | Warning | Server | Nov 9, 8:04 PM | V477 | [EventService] record 1 ignored: makeover-1109: already over |
| 10 | 33 | Warning | Server | Nov 9, 6:09 PM | V475 | [Net] rate limit drops for user `<PlayerId>`: BuyCornerShopAll x1 |
| 11 | 30 | Warning | Server | Nov 9, 6:01 AM | V461 | [Net] rate limit drops for user `<PlayerId>`: ClaimAchievement x1 |
| 12 | 27 | Error | Client | Nov 9, 2:49 AM | V446 | Failed to load animation with sanitized ID. Animation failed to load |
| 13 | 26 | Error | Server | Nov 11, 10:43 AM | V501 | AnalyticsService: Event field CustomField02 is invalid. Because the field contains one of these characters: , " ' |
| 14 | 25 | Warning | Server | Nov 8, 3:12 PM | V403 | [OwnerTest] /event from `<PlayerId>` in a live server: dropped |
| 15 | 23 | Warning | Server | Nov 9, 5:59 AM | V461 | [Net] rate limit drops for user `<PlayerId>`: Tackle x1 |
| 16 | 22 | Warning | Server | Nov 7, 12:47 PM | V277 | [Net] rate limit hit: user `<PlayerId>` on RescueBegin |
| 17 | 22 | Warning | Server | Nov 9, 6:08 PM | V474 | [Net] rate limit drops for user `<PlayerId>`: InviteCard x1 |
| 18 | 20 | Error | Client | Nov 9, 11:16 PM | V482 | Failed to load sound: Requester does not have permission for Asset. |
| 19 | 16 | Error | Client | Nov 9, 2:49 AM | V446 | HSRDataContentProvider failed to process asset because 'could not fetch' |
| 20 | 15 | Error | Client | Nov 8, 9:24 PM | V409 | Error in loading DateTimeLocaleConfig file of th-th |

Also on the first page (ranks 21 to 25): "[Net] rate limit hit: user `<PlayerId>` on EquipBest" (15, first seen Oct 27 V9), "[Net] rate limit drops ... DropCat x1" (14), "... LaunchCannon x1" (13), "[CatService] autopress_flag set ..." (12), "Failed to load sound: NetFail" (12).

The fitPerks and HUD:4298 / HUD:4147 errors are in the 7 day list but not in the 1 day top 25, so they have not been firing in the last day at any volume.

## Crashes page (server crashes)

| Range | Server crashes | Server out-of-memory snapshots |
|---|---|---|
| Last 1 day | No data for selected period | None (0 rows) |
| Last 7 days | No data for selected period | None (0 rows) |

## Client crashes (Performance & Stability page)

| Range | Client crash rate | Client crash count | Unexpected out of memory exits (average per interval) | Client memory usage | Client memory usage % |
|---|---|---|---|---|---|
| Last 1 day | 1.17% (up 55.8%) | 1 (up 200%) | 0 | 2.13 GB | 27.30% |
| Last 7 days | 0.43% | 4 | 1 (daily average) | 0.84 GB | 12.58% |

By platform, last 7 days: the page gives these only as chart lines, not numbers, so these are approximate reads. Computer peaked near 5% on Nov 10, tablet near 4.7% on Nov 11, phone near 1%, total near 1.5%. Console showed no visible crash line. The out of memory chart shows about 2 per day on Nov 11 and Nov 12 in total, with phone and tablet at about 1 each. Roblox marks these points as noisy because of the low sample size.

Live at the time of the read: 8 players in 2 servers (computer 1, phone 3, tablet 2, console 2). Peak concurrent players, last 1 day half-hourly average: 16. Session time: 16.6 min (1 day), 8.5 min (7 days).

## Screenshots (same folder)

Browser window captures, not full-page.

- 01-error-report-last-1-day.png
- 02-error-report-last-7-days-chart.png, 03-error-report-last-7-days-table.png
- 04-crashes-last-1-day.png, 05-crashes-last-7-days.png
- 06-performance-last-1-day.png, 07-performance-last-7-days-client-crashes.png

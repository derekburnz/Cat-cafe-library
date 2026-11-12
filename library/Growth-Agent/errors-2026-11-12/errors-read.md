# Creator Hub error and crash read, 2026-11-12 02:57 to 02:59 UTC (view only, Derek's desktop PC)

Screenshots and the raw tables are on the PC: `C:\Users\Derek\Downloads\catch a cat cafe\errors-2026-11-12\`. Times are Eastern as the page shows. The list gives count, severity, side, first seen and version; no users affected.

## Last 1 day: 843 errors, 109 distinct
| # | Count | Side | First seen | What |
|---|---:|---|---|---|
| 1 | 396 | Server | Nov 10 10:49 PM, V498 | AnalyticsService: You have sent too many events (one burst of about 420 in half an hour) |
| 2 | 70 | Client | Nov 8, V409 | Failed to load object. PBR textures may not be visible |
| 3 | 56 | Client | Nov 9, V446 | MeshContentProvider could not fetch |
| 4 | 26 | Server | Nov 11 10:43 AM, V501 | AnalyticsService: Event field CustomField02 is invalid (contains , " or ') |
| 5 | 20 | Server warn | V475 | [Net] rate limit drops: BuyCornerShopAll |
| 6 | 19 | Server warn | V461 | [Net] rate limit drops: ClaimAchievement |
| 7 | 18 | Server warn | V403 | [OwnerTest] /event from a player in a live server: dropped |
| 8 | 16 | Server warn | V474 | [Net] rate limit drops: InviteCard |
| 9 | 14 | Server warn | V461 | [Net] rate limit drops: Tackle |
| 10 | 13 | Client | V446 | HSRDataContentProvider could not fetch |
| 11 | 10 | Client | V409 | DateTimeLocaleConfig th-th could not load |
| 12 | 9 | Server warn | V482 | [Net] rate limit drops: LaunchCannon |
| 13 | 9 | Server warn | V475 | [CatService] autopress_flag set: over 95% Perfect in the last 50 circles |
| 14 | 8 | Client | V409 | Failed to load sound: NetFail |
| 15 | 7 | Client | V446 | Failed to load animation with sanitized ID |
| 16 | 7 | Server warn | V494 | [Net] rate limit drops: RankUp |
| 17 | 6 | Server warn | V475 | [Net] rate limit drops: FeedCat |
| 18 | 6 | Server warn | V479 | [Net] rate limit drops: ClaimQuest |
| 19 | 5 | Client warn | Nov 10 7:56 PM, V497 | Infinite yield possible on WaitForChild |
| 20 | 5 | Server | V396 | MemoryStoreService InternalError, HashMap.Get, data structure pity |
Also: DateTimeLocaleConfig id-id (5), "DataStore request was added to queue... further requests will be dropped" (5, server, V461), sound HTTP 502 (5), an exploit tool's own message on a player's client (4, not game code), sound timed out (4).

## Last 7 days: 46,048 errors, 176 distinct, almost all on Nov 7
1. 41,813 client, V296: Maximum event re-entrancy depth exceeded, fitPerks line 365, UI.Screens.CatCollection
2. 2,838 client, V277: same, line 364
3. 396 server: AnalyticsService too many events
4. 97 client: PBR textures failed to load
5. 74 client: MeshContentProvider could not fetch
6. 51 + 51 client, V408: HUD:4298 attempt to index nil with 'Position'
7. 51 client, V408: HUD:4147 attempt to index nil with 'GetChildren'
8. 41 server warn, V477: [EventService] record 1 ignored: makeover-1109: already over
9. 20 client, V482: Failed to load sound: Requester does not have permission for Asset
The fitPerks and HUD errors are not in the 1 day list, so they look fixed.

## Crashes
- Server crashes: no data for 1 day or 7 days. No server out-of-memory snapshots.
- Client, last 1 day: crash rate 1.17%, 1 crash, 0 out-of-memory exits, client memory 2.13 GB.
- Client, last 7 days: crash rate 0.43%, 4 crashes, about 1 out-of-memory exit a day.
- By device (read off the chart, low sample): computer near 5% on Nov 10, tablet near 4.7% on Nov 11, phone near 1%.

## Worth a fix
1. AnalyticsService "too many events" burst (396, V498): events were dropped, so some stats for that window are short.
2. CustomField02 invalid (26, new on V501): some custom event sends a value with a comma or quote and Roblox drops it. Find which event and clean the value.
3. Sound asset without permission (20 in 7 days, V482).
4. DataStore queue warning (5).
5. Rate limit drops on BuyCornerShopAll, ClaimAchievement, InviteCard: check for buttons that fire twice.

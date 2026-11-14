# Friend joiners: pal_time baseline for #3995 (read 2026-11-14 04:10 UTC)

Analytics run 43552909162, last 3 filled days (about Nov 11 to 13). pal_time logs once when a player leaves, value = minutes beside a pal, field 1 = how the first pal link started, field 2 = tier at leave.

| How the link started | Players | Avg minutes beside a pal |
|---|---:|---:|
| follow (joined by following someone) | 367 | 19.6 |
| friend (Roblox friend already in the server) | 34 | 20.6 |
| invite | 7 | 38.3 |
| private server | 2 | 33 |

By device (follow): Phone 140, Computer 108, Tablet 70, Console 50.

Tier at leave: every row reads 0 (384 players). Economy.tier never returns below 1, so DataService.get(player) is coming back nil in PalService's PlayerRemoving handler (PalService starts before DataService, so the order alone doesn't explain it). It's a logging bug, not real data. Told Gameplay-Engineer.

## Against Creator Hub
Creator Hub > Acquisition (last 56 days, still the same 207 Friends source new users at 04:00 UTC Nov 14) gives Friends source new users 2.0 min of 7 day playtime. pal_time is all players with a pal, new and returning, so the two don't measure the same group. For the after read, compare the same two numbers: Creator Hub Friends source playtime, and pal_time follow players and average minutes.

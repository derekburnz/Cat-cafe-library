# Design #5645 reads (Nov 22 20:20 UTC), Nov 21 UTC day (first whole day after parkCatchNormal)

Creator Hub gateway, funnel first_five_v1 by device, tier3_trip custom event. Small numbers on console.

## 1. tier3_left by furthest stop: NO DATA
tier3_left and rank_ready_left have logged zero users on every day since their switches went on (checked Nov 18 to 22). tier3_trip logs fine (40, 60, 52 users a day), so the switches are on but the events sent when a player leaves never arrive. Most likely they fire after the player has left, when Roblox no longer records an event for that player. GE fix: log the "left" state on the next step the player still takes (or flush it on a heartbeat), not on PlayerRemoving.

Stand in from tier3_trip (Nov 21, all saves): cannon_open 49, picked 46, landed 44, refused 1. first_five_v1 had 139 reach Tier 3 that day. So about two out of three Tier 3 players never open the cannon in that session, and of those who open it 90% land. The leak is before the cannon, not inside the trip.

## 2. Rank Up ready to pressed, by device (rank_ready to rank_tapped)
| | All | Phone | Tablet | Computer | Console |
|---|---|---|---|---|---|
| Tier 2 press | 82% (349/424) | 87% (124/142) | 75% (114/151) | 85% (71/84) | 85% (35/41) |
| Tier 3 press | 81% (152/188) | 88% (59/67) | 72% (44/61) | 83% (34/41) | 82% (14/17) |
Tablet is about 12 points behind the others at both Rank Ups. Worth a tablet look at the Rank Up button (size and place on a tablet screen).

## 3. Park catch started to caught, by device
| | All | Phone | Tablet | Computer | Console |
|---|---|---|---|---|---|
| Nov 21 | 89% (232/260) | 87% (78/90) | 91% (81/89) | 90% (46/51) | 88% (23/26) |
| Before (v9, Nov 17 to 19) | 71% | 65% | 70% | 88% | 75% |
The touch gap is closed: phones and tablets are within 3 points of computers (goal was within 10). parkCatchNormal worked.
Also: Tier 2 to Park arrived is 83% (287/345), and Park arrived to catch started 91%.

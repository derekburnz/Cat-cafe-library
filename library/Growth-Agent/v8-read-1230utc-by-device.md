# onboarding_v8 read by device, 12:30 UTC Nov 17 (the "12:00 read")
Source: Creator Hub Funnels > onboarding_v8, By user, Last 7 days, data last updated Nov 17 5:00 AM (shown time; same refresh as the 10:30 read plus a little). Platform filter via URL param filter_Platform=Phone|Computer|Tablet.
This is the BEFORE baseline for rankUpRightAway, which went ON in every server at 12:22 UTC Nov 17 (GE, flags run 44082473747). Before/after split: 12:22 UTC.

All devices: 1,578 joined. first_checkin 1,125 -> rank_up_ready_shown 842 = 25.16% churn.
park_arrived 687 -> park_catch 485 = 29.40% churn. park_catch -> tier_3 40.21%.

| Step 14 to 15 (first_checkin to rank_up_ready_shown) | users at 14 | at 15 | churn |
|---|---|---|---|
| Phone | 491 | 357 | 27.29% |
| Tablet | 293 | 217 | 25.94% |
| Computer | 190 | 149 | 21.58% |
| All | 1,125 | 842 | 25.16% |

Park catch (park_arrived to park_catch): Phone 35.94%, Tablet 29.28%, Computer 14.17%. Tier 2 to Tier 3 (park_catch to tier_3): Phone 41.67%, Tablet 51.56%, Computer 22.94%.
Phones and tablets lose far more in the Park than PC: #5034 should look at touch first.

Tier 6 to 7 (after ladder #5056 live 06:27 UTC Nov 17): NOT readable yet. Funnel data stops at the 5 AM refresh, so the after window has almost no users. 7-day view (mostly before): desert_catch 38 -> tier_7 23 (39.5% churn). Re-read Nov 18.

D1 retention (Retention page, Last 56 days, hover values): Nov 12 6.54%, Nov 13 4.70%, Nov 14 2.74% (latest filled day). Nov 15 and Nov 16 D1 not filled yet. Genre band 50th to 90th about 8.2% to 16.5%.
#3951 rule (build only if D1 under 6%): every filled day since Nov 13 is under 6%, so BUILD.

Target for rankUpRightAway: step 14 to 15 churn under 10%. First after read: Nov 18 noon UTC (needs a refresh that covers 12:22 UTC Nov 17 onward); filter the date range to Nov 17 to 18.

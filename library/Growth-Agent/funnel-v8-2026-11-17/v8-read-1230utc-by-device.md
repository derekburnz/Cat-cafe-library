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

CAVEAT (Sync-Agent 12:40 UTC, Studio on main 2b3cb5f): taming the first bait cat logged every alley step (in_cannon to first_checkin) in one second, without a cannon trip or a catch. If live does the same, steps 8 to 14 are inflated for bowl-first players and the 14 to 15 "leak" may include players who never did the alley. GE is confirming. Real data still shows small losses at each of steps 8 to 14 (1,180 to 1,125), so not every player skips them. Re-check before judging rankUpRightAway.
CONFIRMED on live (analytics run 44049999925, step_time avg seconds Nov 16): tut_bowl_arrived 44.1, first_cannon 44.4, entered_alley 44.6, first_catch 47.6, first_checkin 50.6, rank_up_ready 102.2, tier_2 132.6. Alley steps are logged at the bowl tame. Real leak = bowl tame (about 50 s) to rank up window shown (about 102 s). Told GE and Design 12:50 UTC.

NEW BASELINE for rankUpRightAway (GE 12:55 UTC; PR #5082 changes steps 9 to 14 from its publish minute): use step 7 bowl_cat_tamed to step 15 rank_up_ready_shown.
All: 1,240 to 842 = 32.1% lost. Phone: 550 to 357 = 35.1%. Tablet: 326 to 217 = 33.4%. PC: step 7 not read (step 14 to 15 was 21.6%); read it on Nov 18.

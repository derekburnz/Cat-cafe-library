# onboarding_v9, joined to tier_2 (read Nov 18 23:45 UTC)
Creator Hub data last updated Nov 18 5:00 PM Toronto (22:00 UTC). It refreshes about hourly. "Last 1 hour" and "Last 1 day" are the finest windows.
- Window A, "Last 1 day" (about Nov 17 21:00 to Nov 18 21:00 UTC, mostly before the 17:00 landSafe and tutorial fixes): 2,301 joined, 1,074 tier_2 (46.7%).
- Window B, "Last 1 hour" (about 21:00 to 22:00 UTC, after the 17:00 fixes, before the 23:07 switches): 210 joined, 67 tier_2 (31.9%). Late steps read low here because people who joined late in the hour hadn't had time to reach them, so trust B's early steps more than its late ones.
- After 23:07: not in the data yet. The 00:00 to 01:00 UTC hour can be read after about 01:05 UTC.

| Step (kept from previous) | A last day | B last hour |
|---|---|---|
| loaded | 97.2% | 94.8% |
| intro_done | 98.9% | 96.4% |
| first_move -> bowl_hint_seen | **92.4%** | **84.9%** |
| bowl_opened | **93.0%** | 97.5% |
| bowl_cat_tamed | 95.7% | 96.6% |
| starter_cats_2 -> in_cannon | **94.5%** | **89.5%** |
| stray_marked -> near_stray | **89.4%** | **85.4%** |
| catch_prompt_shown | 95.4% | 97.1% |
| catch_started | **94.5%** | 96.1% |
| rank_up_ready | 95.4% | 91.5% |
| rank_up_cue_seen -> rank_up_ready_shown | 95.6% | **79.1%** (86 to 68) |
| rank_up_pressed | 96.4% | 98.5% |
| tier_2 | 97.3% | 100% |

Five biggest drops in A: near_stray 89.4%, bowl_hint_seen 92.4%, bowl_opened 93.0%, in_cannon 94.5%, catch_started 94.5%.
Five biggest in B: rank_up_ready_shown 79.1%, bowl_hint_seen 84.9%, near_stray 85.4%, in_cannon 89.5%, rank_up_ready 91.5%.
The two steps bad in both windows are first_move to bowl_hint_seen (8 to 15% lost) and stray_marked to near_stray (11 to 15% lost). bowl_opened got better after 17:00 (93.0% to 97.5%). rank_up_ready_shown fell to 79% in the last hour: it may be a timing effect from the window, but it's worth checking against what shipped around 17:00 to 21:00.

## Post-switch read (after the 23:07 UTC Nov 18 switches): not done, data lag and browser offline
- 01:10 UTC Nov 19: the Creator Hub funnel said "last updated Nov 18, 6:00 PM" Toronto (23:00 UTC), so the first full hour after the switches wasn't in yet.
- 02:12 and 03:13 UTC: no Chrome browser connected (Derek's PC is likely asleep), so the funnel couldn't be read.
- Stopped retrying as planned. Next step: take this read in the 13:30 UTC tomorrowBoard check, or the next time the browser is up, using Last1Day and splitting stray_marked, in_cannon, alley_picked and alley_arrived at the #5355 publish minute.

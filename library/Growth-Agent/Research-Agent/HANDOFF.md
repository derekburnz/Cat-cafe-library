# Research-Agent handoff (2026-11-11 17:20 UTC)

Read `Research Agent.md` first (rules, role, standing notes at the top). This file is the short state.

## Standing orders from Derek2
- Any "stats" ask gets the standard 2 page recap: dashboard PNG plus funnels PNG, with ▲▼ point changes on every tile, funnel step and ad number. Never a text-only answer.
- Baseline to compare against: `dashboard/dashboard-2026-11-11-1300.png` and `funnels-2026-11-11-1300.png` (set 13:07 UTC Nov 11, replaces the Nov 10 14:15 pages). Ad baseline: the 13:45 Ads Manager read in `dashboard/data-2026-11-11-1410.json`.
- Latest pages: `dashboard-2026-11-11-1410.png`, `funnels-2026-11-11-1400.png`. Build: copy `dashboard/` to a folder outside /mnt/project-files, edit a data JSON, `node render.js data-<stamp>.json` and `node render-funnels.js funnels-<stamp>.json` (see `dashboard/README.md`). The post attachment limit of the thread is 24, so link the PNG paths.
- Style: no emojis, no em or en dashes, no Oxford commas, lead with the answer, phone friendly. Questions for Derek go through the coordinator as one short line. Never block. Throttle GitHub (batch calls, space out pushes, slow runner queue).
- Under about 100 players, say numbers are direction only. No player names or ids in repo files.

## Numbers at 14:00 UTC Nov 11
Visits 1,161, 60 favorites, votes 11 up / 3 down (3rd dislike landed 12:10 to 12:42 UTC), 7 to 12 playing. Nov 10 funnels (186 new players, v492 plus trail and station changes): first catch 80% (62% before), 5 min 47% (35%), 10 min 32% (19%), Tier 2 32% (20%), bait resolved 77% (65%). Biggest leak: second cat (139 served a customer, 105 caught a second cat). Ads (13:45 read): Plays test 1.8% CTR (13.71 credit, 66k impr), Engagement test 2.0% (7.89 credit, 16.7k impr), old Launch Test $0.269 per play. Best ads: Secret Cat 2.1%, Carry 2 Cats 2.1% (Engagement), +6,075/s 2.9% on few impressions. Derek holds ad changes until day 2 to 3. Roblox shows no voter, vote time, age, device or country for likes.

## Data sources
- `analytics.yml` (inputs days, funnel): Open Cloud analytics; Roblox fills a UTC day about a day late, today is left out. Rows live in `games/cat-cafe/tools/opencloud/analytics.sh` (fieldEvents "event|fields|metric|label"). Big logs: save to a file and parse with python.
- `bug-reports.yml` (day as YYYYMMDD, count): typed feedback, masked. Typed feedback so far Nov 11: 2 ideas (luck perk for Night/Day Market; "add a upgrade speed").
- Public snapshot: `games.roblox.com/v1/games?universeIds=10773193456` and `/v1/games/votes`.
- Ads Manager per-ad numbers only via screenshots (Laptop-Tester PC session; screenshots on the PC under Research-Agent\ads\2026-11-11, unpushed on Derek's wish). Creator Hub benchmarks and error report also need the PC session.

## Open research and next reads
- Nov 12 about 10:45 UTC: Nov 11 fills. Split funnels at 00:13 UTC (publish 497, loading screen off); second-cat trail shown over first customers (#3238); night first-customer split; tutorial step hold for #3162; station opens by device (row merged in #3263); store_v1; #3098 panel refresh once #3101 events are in a publish (step_ready, step_stall, quit_snapshot, health_check, quick_return, quit_cafe, quit_scene, first_scene); nightCatch window 18:37 to 22:53 UTC Nov 10 ("_nc" suffix); tablet read (#3024); rescue_refill (#3095); drop_refused.
- Nov 14 and Nov 17 ad reads (scheduled tasks trig_01EhcFNyDWbDvko1hGUhg8uJ and trig_01HBFuC8sTWCKCfo1XpuXDii): cut line 1.5% CTR at day 4, keep line 2.5% at day 7. Per-ad plays lag up to 48 h.
- PR #3312 (session_feedback rows in analytics.sh, reviewed PASS) is waiting on the UI gate failure "desktop TipJar tap 134 x 34, needs 36" from main (#3290); auto-merge is on. Label note for a later PR: the first row says "(up, down, skipped)" but answers are love, ok, no, skipped.
- #3308 (3 and 4 minute marks, new funnel first_hour_v3; PR #3310 in review): when published, add 2, 3, 4, 5 minute steps to both pages; Nov 10 v2 stays the baseline for 2 and 5 min.
- Session feedback card (#3290, love/ok/no/skipped): after the next publish, read answers by device, session length, furthest step, cats owned and screen.
- #3098 and #2391 are my claimed issues; #2391 needs its follow-ups written up. What's new board (#2718): refresh `shared/WhatsNew.luau` every 20 to 50 merged PRs.
- Thumbnail swap about 15:25 UTC Nov 10: split store-page conversion before and after (#2917).

## Update 17:25 UTC
TipJar UI gate fixed on main. Merged main into PR #3312 (update branch, CI re-running). Auto-merge is on, so it lands when green. If it is red again, check the gate output and comment once; the change itself is six analytics.sh rows only.

## Update 23:55 UTC Nov 11 (Growth-Agent)
- NEW BASELINE (Derek, 23:52 UTC Nov 11): `dashboard/dashboard-2026-11-11-2350.png` and `dashboard/funnels-2026-11-11-2350.png` (JSON copies in `dashboard/baseline/`). Replaces the 13:00 pages. Live numbers at 23:47 UTC: visits 1,670, favorites 87, votes 14 up / 3 down, 10 playing. Funnels on it are still the Nov 10 read; ads still the 13:45 Ads Manager read.
- The funnels page now carries three new blocks, empty until their first day fills: 3 and 4 minute marks (first_hour_v3, #3308), Cat Arcade funnel arcade_v1 (#3378, live 22:43 UTC Nov 11 with the leaderboard reset; first full day Nov 12, read Nov 13) and the first five minutes panel (#3098). Fill them from the Nov 12 read on.
- games.roblox.com is blocked from the cloud container's shell; read the public snapshot with WebFetch instead.
- analytics.sh rows added today: #3379 (arcade_run, upgrade_bought) and #3386 (arcade_v1 labels and by-device table, arcade_quit, arcade_blocked, arcade_board_top, title_set, tackle_shield, stray_call).

## Update 00:20 UTC Nov 12 (Growth-Agent)
- STANDING ORDER (Derek, 00:10 UTC Nov 12): every stats update carries a six-item benchmark breakdown in the Creator Hub order: average playtime, day 1 retention, day 7 retention, payer conversion rate, average revenue per paying user, qualified play-through rate. Each tile shows our value, its percentile, the change since the last read and the genre 50th and 90th. His example (another game's page) is `dashboard/reference/benchmarks-six-items-example-2026-11-12.png`; never use its numbers as ours.
- `dashboard/template.html` now takes six `benchmarks` entries with optional `change` (start with ▲ or ▼), `sub`, `pct`, and `p50`/`p90` as null when the genre lines are not read. Unit "R$" is supported. Optional `benchmarkTitle`.
- Baseline is now `dashboard/dashboard-2026-11-12-0015.png` (same numbers as the 23:50 page plus the six tiles) with `funnels-2026-11-11-2350.png`.
- Values come only from this game's Creator Hub > Analytics > Benchmarks page (a screenshot from Derek or a PC session). Day 7 has no real value before about Nov 17.
- TO SET UP LATER (Derek, 00:19 UTC Nov 12): Creator Hub "Cohort analysis" (tabs New user retention and New user funnel; his screenshot shows All users, 336 users with plays; `dashboard/reference/cohort-analysis-new-user-funnel-2026-11-12.png`). Add a cohort block to the stats pages once Claude in Chrome reads of Creator Hub are set up: retention by cohort and the new user funnel (impressions to plays). It was not the benchmarks page he was looking for; that screenshot is still owed.
- 00:25 UTC Nov 12: Derek's Creator Hub Overview screenshot (`dashboard/reference/creator-hub-overview-7day-2026-11-12-0020.png`), 7-day moving averages: D1 retention 3.31% (down 80.1%), new users 18, average playtime 17.3 min (down 27.9%), DAU 12, daily revenue 2. D1 chart to Nov 9: Total about 3%, Other about 33%, Sponsored Ads about 2%. Baseline dashboard page is now `dashboard-2026-11-12-0025.png`. The "Most recent benchmarks" six-tile block was not on the part of Overview he sent; D7, payer conversion, revenue per payer and qualified play-through are still unread.

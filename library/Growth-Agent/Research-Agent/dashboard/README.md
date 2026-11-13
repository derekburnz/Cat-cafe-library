# Stats dashboard (reusable)

Derek's "update on stats" format, asked 2026-11-09. One PNG with:
- headline
- live tiles
- genre benchmarks against the 50th and 90th percentiles
- onboarding and first-hour funnels, with the biggest drop marked automatically
- ads totals and click rate by creative
- where players come from
- doing well and needs work
- what to improve and how

## Make a new one
1. Copy the latest `data-<date>-<time>.json` to a new stamp and update the numbers.
   - Use `null` for a benchmark not read yet, and `null` acquisition until the Creator Hub chart arrives.
   - Acquisition format: `{"Home Recommendation": n, "Friends": n, ...}`.
   - Benchmark entries take `"ours"` and `"pct"`.
2. Run `node render.js data-<stamp>.json`. It writes `dashboard-<stamp>.png`. Run it from a copy outside `/mnt/project-files`, then copy the PNG back.
   - It needs Playwright with Chromium (preinstalled in cloud sessions).
3. Post the PNG in the thread and add the numbers to `../ads-log.md`.

## Where the numbers come from
- Public API: visits, playing, favorites, likes.
- Analytics workflow or Creator Hub: funnels, benchmarks, acquisition, errors.
- Ads Manager: spend, impressions, CTR, clicks, plays. Get these from Derek's screenshot or a Remote Control read.

## Funnels in detail (Derek 11-09)
A second PNG goes out with every stats update: each funnel step by step, before against after, with good, bad and what to do per funnel.
1. Copy the latest `funnels-<stamp>.json` and update it. Each step is `[name, before, after]`; use `null` for a step a funnel version doesn't have. Set `"before": null` for a funnel with no earlier version.
2. Run `node render-funnels.js funnels-<stamp>.json` from a copy outside `/mnt/project-files`, then copy the PNG back.
3. The biggest drop is the step that loses the most players in the newest column.

## Ad tests (from 11-10)
`ads.tests` is a list with one card per running campaign: `name`, `setup`, `day4`, `day7`, optional `tiles` and `note`, and `creatives` rows `[name, ctr, clicks, plays, verdict, "on"|"off"]`. Use `null` for ctr until the first read. The bars mark the 1.5% day-4 cut in red and the 2.5% day-7 keep line in green. `ads.campaign` and `ads.creatives` hold the paused CCC Launch Test baseline.

## Baseline (Derek2 2026-11-10 14:29)
`baseline/` holds the 14:15 pair (dashboard and funnels, data to the end of Nov 9 UTC: 85 onboarding_v6 players, 80 first_hour_v2). Every later stats update compares against it, with ▲▼ change markers measured from the baseline. Watch above all: first_circle_hit on phone (27 of 35, 77%), second_cat (41 of 52 after the first customer), first_bait_resolved over first_bait (22 of 34), 5 min survival (35%), Tier 2 (20%). The circle stop (#2922, v482), the bait cutscene (#2957/#2958, v483) and the 18+ ad tests all land after it.

## v7 and playtime funnels (from Nov 13, 2026)
`python3 -I v7-funnels.py <parse.py output> funnels-<stamp>.json [older v7 funnels json]`, fill headline, asOf, window,
sampleNote, good and todo by hand, then `node render-funnels.js funnels-<stamp>.json` (copy render-funnels.js and
funnels.html to a scratch folder first if you do not want fdata.js rewritten here). analytics.yml leaves today out, so
the first onboarding_v7 and playtime_v1 day (Nov 13 UTC, from the 02:42 restart) shows in the run on Nov 14.
Tested on a renamed v6 run on Nov 13 05:10 UTC; the real header format matches.

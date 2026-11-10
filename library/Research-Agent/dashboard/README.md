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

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

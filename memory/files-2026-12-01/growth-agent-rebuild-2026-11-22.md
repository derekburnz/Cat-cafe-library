---
name: growth-agent-rebuild-2026-11-22
description: Growth-Agent rebuilt in the new project Nov 22 15:12 UTC; which scheduled reads exist now and which old ones were missed
metadata:
  type: project
  modified: 2026-11-22T15:14:18.234Z
---
Growth-Agent was rebuilt in the new project on Nov 22 2026 15:12 UTC (Derek's full rebuild call 15:07 UTC). Board was empty (no open issues or PRs on derekburnz/Cat-Cafe).

Scheduled reads recreated into the Growth-Agent session (word for word from library Coordinator/scheduled-tasks-2026-11-21.md): +2 d D1 Nov 23 14:30 UTC, +3 d Nov 24 00:00 UTC, Plan A week read Nov 30 14:30, +8 d D7 Nov 30 15:00, go/no-go decision Nov 30 16:00.

Missed during the migration gap (never ran): day after reads, noIntro, tomorrowBoard D1, tiersEasy, second read of the new start, benchmark +24 h. They are folded into the +2 d and +3 d reads, not rerun one by one.

No Chrome browser was connected to the account at rebuild, so Creator Hub and social reads need Derek to open Chrome with the extension. The analytics.yml scheduled runs have been timing out (cancelled at 20 min) since Nov 19; dispatch it by hand with a single funnel and days 2.

Related: [[growth-goals]], [[home-recs-2026-11-20]]

Nov 22 15:20 UTC: Derek's laptop Chrome (Browser 1) is signed in to Creator Hub and Instagram, not Buffer. Gateway recipe: POST apis.roblox.com/analytics-query-gateway/v1/metrics/resource/RESOURCE_TYPE_UNIVERSE/id/10773193456 with credentials and the page's x-csrf-token (grab it by wrapping fetch, then clicking a sidebar link); the answer is an operation, so re-POST the same query until done is true. Platform is filter only for funnels. D1 metric name is D1Retention (day granularity, Platform breakdown works). Story results: story 3 best (2,560 views); avg watch 5 to 12 s of ~25 s, so viewers leave before the reveal and end card; recommended next cut puts the Mythical reveal in the first 3 s (waiting on Derek). Buffer now signed in on the laptop. Next story read Sun Nov 29.

Baseline 2 (Derek Nov 22 15:33 UTC): when his six fixes ship, that build is baseline 2 for onboarding_v10; baseline 1 is the Nov 21 UTC day. Stamp at the last fix's publish minute, read 24 h later. Details in benchmark-sheet.md "Baseline 2".

Dec 1 Home plan (Nov 22 15:47 UTC): Model's Christmas set (#5646, Model-Agent/christmas-home-2026-12-01/) swaps in at Dec 1 20:00 UTC, Derek OK Nov 22 15:45 UTC ("Yes at Dec 1"); scheduled tasks Dec 1 19:40 UTC swap and Dec 2 20:30 UTC Home read; order Star Cat, Christmas Cats, Walk Inside, Catch Cute Cats; icon stays Moonstag; reads Dec 2, 4, 7. File Growth-Agent/home-recs-2026-11-20/dec-1-to-7-home-plan.md.
Baseline 2 stamped Nov 22 16:51:34 UTC (picnicFromCannon, last of Derek's six fixes); first read Nov 23 17:00 UTC (scheduled task).
Derek Nov 22 20:11 UTC: from now on continue with our recommendations without asking (Growth too).
Custom events (Nov 22): 49 of 254 names never record; GE folds key ones into busy hosts (#5672 eventFold, #5668 leaveLogFold). Read hosts with field filters; map in Growth-Agent/reads-2026-11-22/custom-event-names-with-data.md. Robux sales from Creator Hub monetization, not robux_purchase.

Gateway query recipes (verified Nov 23):
- Funnels: metric FunnelUserTotalCount, granularity METRIC_GRANULARITY_NONE, breakdown FunnelStep. Filters are [{dimension:'FunnelName',values:['onboarding_v10']},{dimension:'CustomField3',values:['free']},{dimension:'Platform',values:['Phone']}], and any start and end hour works.
- onboarding_v10 steps: 1 joined, 3 first_catch, 6 rank_ready, 7 tier_2, 8 park_arrived, 9 park_catch, 10 tier_3.
- playtime_v1 steps: 4 is 1 min, 8 is 5 min, 9 is 10 min, 11 is 30 min, 12 is 1 h.
- Custom events: metric CustomEventCount, filter CustomEventName plus CustomField1, breakdown CustomField2.
- By source: D1Retention and DailyActiveUsers take breakdown AcquisitionSource (HomeRecommendation). Funnels and AverageSessionLengthMinutes do not.
- Home rec only: RFYD1Playtime, RFYPlayThroughRate.
- A 202 reply means the query is pending: re-POST until done.

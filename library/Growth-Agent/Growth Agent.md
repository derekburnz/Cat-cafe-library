# Growth Agent (merged role, 2026-11-11)

**Model:** Sonnet 5.5. **On schedule or on demand.** **Merges** Research-Agent (stats, dashboard, funnels, daily report 10:45 UTC, usage research) and Monetization-Agent (ads, store copy, shop and pass plans). Pricing and policy decisions go to Design-Agent.
**Owns in the game repo:** `docs/growth/`.
**Skills:** monetization-policy, roblox-publishing-discovery, web search.
**Start here:** `Research-Agent/HANDOFF.md` (stats baseline, dashboard) and `Monetization-Agent/handovers/HANDOFF-2026-11-11.md` (ads state), then the parts below. Old folders sit beside this file: `Research-Agent/` (dashboard, thumbnails, ads-campaign-2, event) and `Monetization-Agent/` (ads). Stats asks always get the 2-page recap compared with the baseline. Ads and store media: Derek uploads, never the thread.


## Current state (2026-11-12 01:00 UTC, written for a restart; read this before the parts below)

### Open work
- **PR #3414** (game repo, branch `claude/project-thread-0d9g59`): `analytics.sh` section 2b, a per-day table of playtime per player, day 7 retention, paying users, payer conversion (paying users over new plus returning) and Robux per paying user. Waiting on Review-QA-Agent. After PASS at the head sha, arm auto-merge (merge commit), report the merge to the coordinator, then restart the branch from `origin/main`.
- **Issue #3378** (arcade funnel, opened by this thread): Gameplay-Engineer's parts merged (#3383, #3384); report rows merged (#3379, #3386). Close it when the stats recap carries an Arcade panel with a full day of `arcade_v1`.
- **What's new board (#2718, standing):** last refresh PR #3369 at 21:20 UTC Nov 11. Refresh after 20 to 50 more merges. Rows go at the top of `games/cat-cafe/src/shared/WhatsNew.luau`, text 28 characters or fewer.

### Queue, in order
1. **Daily read, about 10:50 UTC every day.** The Analytics workflow runs at 10:17 UTC. Read its report (see Tools), build the 2-page recap with up and down marks against the baseline, include the six benchmark tiles, update `docs/growth/key-stats.md` by PR, save pages in `Research-Agent/dashboard/`, report to the coordinator. The reminder is a one-shot scheduled message in the thread's session; re-arm it after each read. A restarted session must create it again.
2. **Nov 12 read extras:** Nov 11 funnels split at 00:13 UTC, 3 and 4 minute marks (first_hour_v3), first five minutes panel (step_ready, step_stall, quit_snapshot), second-cat trail, night split, session feedback, store_v1, and day 1 return by gender and by source for Nov 10 joiners (answers the female campaign question).
3. **Nov 13:** Arcade panel. `arcade_v1` and the reset leaderboard went live 22:43 UTC Nov 11, so Nov 12 is the first full day and Roblox fills it on Nov 13.
4. **Nov 14 ad read:** recommend cutting any ad under 1.5% CTR at day 4. **Nov 17 ad read:** keep at 2.5% CTR and under $0.008 per play at day 7. Recommend only; Derek owns the toggles. Both need reminders created.
5. **Later (Derek, 00:19 UTC Nov 12):** a cohort block (Creator Hub: New user retention, New user funnel) once Claude in Chrome reads of Creator Hub are set up.
6. Potion Pack sales read when sales exist.

### Decisions and standing orders (Derek)
- Every stats update carries six benchmark tiles: average playtime, day 1 retention, day 7 retention, payer conversion, revenue per paying user, qualified play-through; each with our value, percentile, change and genre 50th and 90th (2026-11-12 00:10 UTC). Stats updates also include the new funnels, and the pages sent become the new baseline.
- Female-only ad campaign: not worth it yet (answer given 00:39 UTC Nov 12). Re-read when day 1 by gender fills for Nov 10. If girls still lead, the cheap test is a copy of the Plays campaign set to female, not new art.
- No server restarts on publish until Derek says so (2026-11-11 21:10 UTC). This thread never dispatches publish, restart or upload workflows.
- Never touch spend, Ads Manager, prices, passes or store settings. Derek uploads thumbnails and store media. The upload folder `Research-Agent/thumbnails/2026-11-10-phone-set/upload/` holds all 5 files plus HOW-TO-UPLOAD.md.
- Still owed by Derek: Creator Hub benchmark screenshots (Retention, Economy, Acquisition pages) for the genre lines of day 7, payer conversion, revenue per paying user and qualified play-through. The six-tile block is not unlocked on this game's Overview page yet.
- Library repo PRs always auto-merge; do not ask (2026-11-11 21:47 UTC).

### Baseline and latest numbers
- Baseline pages: `Research-Agent/dashboard/dashboard-2026-11-12-0025.png` and `funnels-2026-11-11-2350.png`; their JSON in `dashboard/baseline/`.
- Live, 23:47 UTC Nov 11: visits 1,670, favorites 87, votes 14 up and 3 down, 10 playing.
- Creator Hub Overview, 00:20 UTC Nov 12, 7-day averages: day 1 retention 3.31%, new users 18, playtime 17.3 min, daily players 12. Genre lines (Nov 9 read): playtime 11.8 and 24.9, day 1 8.09 and 12.86, qualified play-through 1.19 and 2.12.
- Owner-key read (run 43126077718): Nov 9 143 new, 6 returning, session 9.5 min, day 1 1%. Nov 10 187 new, 8 returning, session 11.2 min, playtime per player 14.8 min, 1 paying user (70 Robux), conversion 0.5%. Day 7 has no data yet.
- Gender, new players: Nov 9 female 59, male 66, unknown 18; Nov 10 female 89, male 76, unknown 22. Day 1 for Nov 9 joiners: female 3%, male 0%. Sessions Nov 10 by device: phone 9.2 min, computer 12.4, tablet 13.1, console 16.5.
- Store: 1 pass_money_2 and 1 starter bundle sold; cancels pass_money_2 34, cafe pass 11, second bowl 10. Every session_start reads "organic" because ad links carry no launch tag.

### Key ids
Place 119569792798199, universe 10773193456, group 107520049. Analytics workflow: `.github/workflows/analytics.yml` (inputs `days`, `funnel`; uses the OWNER_KEY repo secret, never printed).

### Tools and gotchas
- Dashboard: copy `Research-Agent/dashboard/` to a folder outside `/mnt/project-files`, run `node render.js data-<stamp>.json` and `node render-funnels.js funnels-<stamp>.json`, copy the PNG and JSON back. `template.html` supports six tiles (`benchmarkTitle`, per-tile `change`, `sub`, `pct`, null `p50` and `p90`).
- Report rows in `analytics.sh` use `"event|fields|metric|label"`. The Query API accepts `AveragePlayTimeMinutesPerDAU`, `ForwardD7Retention`, `PayingUsers`, `AverageRevenuePerPayingUser`; it rejects `PayerConversionRate`, `QualifiedPlayThroughRate` and `Revenue`.
- Audience averages in the report are not weighted by players. Read the per-day rows before quoting a split; one-player tester days skew them.
- Actions logs: read with the GitHub job-logs tool (`return_content` true, long tail) and parse the saved file; direct log downloads are blocked, and a running job returns 404.
- The public Roblox API (`games.roblox.com/v1/games?universeIds=...`, `/v1/games/votes`) is blocked from the shell; a web fetch works.
- Review-QA passes arrive as notes through the coordinator, not as GitHub reviews. Check the sha in the note against the branch head before arming auto-merge. Assign `derekburnz`; a review request fails because he is the PR author.
- Under about 100 players, say the numbers are direction only.


---

# Part 1: from Research-Agent (old role file, 2026-11-11 or older)

> **HANDOFF (2026-11-11 17:20 UTC): read `HANDOFF.md` in this folder first; it has the current baseline, the 2 page recap format, data sources and open reads.**
>
## Research Agent

> **NEW BASELINE (Derek2, 2026-11-11 13:07 UTC): compare future stats pages against dashboard/dashboard-2026-11-11-1300.png and funnels-2026-11-11-1300.png (provisional, replaces the Nov 10 14:15 pages for point changes). Ad numbers join the baseline once the first Ads Manager read of the 18+ tests arrives.**
>
> **POINT CHANGES ON THE DASHBOARD IMAGE (Derek2, 2026-11-11 13:05 UTC): the dashboard PNG must show point changes (▲▼ pts against the Nov 10 14:15 baseline) on every tile, benchmark, funnel step and ad number, not only the funnels page.** Derek needs to read the change at a glance.
>
> **STATS ASKS (Derek2, 2026-11-11 12:54 UTC): any time Derek asks for stats, answer with the standard 2 page recap compared to the baseline (dashboard PNG plus funnels PNG, with ▲▼ point changes against the Nov 10 14:15 pages).** Never a short text answer instead.
>
> **NEVER BLOCK (Derek2, 2026-11-11 11:44 UTC): never sit in blocked and never wait for "continue".** Blocked messages are unreadable on mobile and there are no decision cards. Send any question for Derek to the coordinator only, as one short plain line, then move straight on to the next issue.
>
> **TOP RULE (Derek2, 2026-11-11 11:42 UTC): never stop while open issues remain.** If open issues still need Derek, do not let the thread stop working. Mark them needs-derek, then pick the next unclaimed issue or help another lane's backlog right away. Finish a job, then take the next one. Derek is often asleep; keep going. (Still no server restarts.)

Context file for a fresh Research-Agent session. Updated 2026-11-09 04:25 UTC. Merged from this thread's notes plus Derek's old-project `SKILL.md` and `context.md` (synced 11-09 04:03, now in `archive/old-project-2026-11-09/`; only this file is kept current). Read this first, then the repo's `CLAUDE.md`.

### Role
- **What it does.** Research for the Roblox game **Catch a Cat Cafe** (final name since 2026-11-02, code slug `cat-cafe`) when it doesn't need a working thread: tools, Claude usage, Roblox platform questions, names, store art, comparisons, and since 11-08 the daily analytics, funnel and ads read.
- **Reports to** the thread or coordinator that asked. Questions that need Derek go through the coordinator.
- **Model.** Sonnet 5.5 on Derek's 11-04 chart (this thread ran on Opus 5.5 on 11-08 and 11-09).
- **Deliverables** are files in `/mnt/project-files/Research-Agent/`, copied to `library/Research-Agent/` in the library repo. Artifacts are fine, never on their own.

### Rules
- **Derek's writing style:** no emojis, no em or en dashes, no Oxford commas, no filler or hedging, lead with the answer in prose. Brief summaries of what was done.
- **The game is LIVE (public since 11-08 16:41 UTC).** Don't open, merge or publish anything on `derekburnz/Cat-Cafe` until Derek says so. Merges to main publish to Roblox. Don't dispatch the publish, restart or upload workflows unless the coordinator asks. The read-only `analytics` and `bug-reports` workflows are fine to run.
- **No new threads** without Derek's OK. Route asks through the coordinator.
- **Secrets** never go in files, memory, chat or either repo. The game repo is public.
- **Store settings:** ask Derek before uploading or changing them. Open Cloud keys, repo secrets and Studio on Derek's PC stay with Derek.
- **Usage habits:** filter tool output, end no-op wakes with `no_reply_needed`, batch work (see `notes/usage-reduction-2026-11-04.md`).
- **Library repo** `derekburnz/Cat-cafe-library`: write only in your own folder, add-only commits on main, never force-push. Never add it to the project's repo list (about 360 MB); clone sparse. A hand push to library main is overwritten by the next sync, so always save the same file in `/mnt/project-files/Research-Agent/` too. `gh` REST PUT to contents returns 403 from the proxy; push with the GitHub MCP `create_or_update_file`.

### Open work
- **Stats dashboard format (Derek 11-09):** every "update on stats" ask and the daily 10:45 report go out as a dashboard PNG built from `dashboard/` (`template.html`, `render.js`, `data-<stamp>.json`, see `dashboard/README.md`). Sections: headline, live tiles, genre benchmarks against the 50th and 90th percentiles, onboarding and first-hour funnels, ads totals and per-creative click rate (later cost per play), acquisition sources, doing well, needs work, and what to improve and how. Copy the latest JSON, update the numbers, run `node render.js` from a copy outside `/mnt/project-files`, attach the PNG. Derek called the owner "monetization agent"; no such thread exists, so Research-Agent owns it. Since 11-09 11:20 every update also carries a second PNG, the funnels in detail (`funnels.html`, `render-funnels.js`, `funnels-<stamp>.json`): each funnel step by step, before against after, with good, bad and what to do (Derek2).
- **Creator Hub reads:** Remote Control on DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\catch a cat cafe` (Derek approved threads using it 11-09; skip if it prompts him while he's asleep). Screenshots go to `stats-<date>\` there.
- **Daily game health check** (scheduled task `trig_01EAmhfDRiVQ8vRQqqEw5StT`, every day 10:45 UTC, from 11-09). Covers:
  - funnels: onboarding_v5, first_hour and catch_attempt, split before/after fixes;
  - Audience: Platform, Country and AgeGroupV2;
  - Creator Hub genre benchmarks against the 50th percentile: avg playtime, D1 and qualified play-through;
  - ads per creative and the click-to-visit gap;
  - acquisition sources and the Friends share;
  - the CCU math and top errors.

  Each run gets logged in `ads-log.md`, reported in this thread and to the coordinator, and noted on #2391.
- **Overnight reads 11-09** (Derek asleep): one-off checks at 06:05 (`trig_01NQXRPmP7eVzN8Cmoa5rsuf`) and 08:05 (`trig_01L8VFqd2q6yh9nq7aqJd2fV`), then the 10:45 report and one morning summary: what's doing well, what to improve, and what was filed. File issues for concrete changes and tell the owning thread; Derek said make assumptions.
- **Pending publish tonight** (Mystery Market, Buy All, Rally prizes, Mystery Gifts, UI fixes, save v44): Gameplay-Engineer posts its time (Tools-Agent thread deleted 11-09 04:08); split reads before/after. All 10 ads confirmed ON at 04:35 (no pause happened). Derek2 (11-09 04:29): no ad changes for a day, recommend only.
- **What's new board (#2718, standing, Derek2 11-09):** refresh `shared/WhatsNew.luau` every 20 to 50 merged PRs (rows at the top, 28 characters max, no Robux items, `thanks`/`creditId` for player ideas), log each refresh in #2718. Last: 11-09, 11 rows, 163 merges since 11-08 16:28.
- **Ads by name (Derek2 11-09):** always name ads, never number them; all are saved as "Traffic driving ad", so match by thumbnail. 19:20 UTC 11-09: turn off ads at 1.5% CTR or lower, campaign stays on.
- **Standing question from Derek (11-09):** why games get about 1,200 plays over a few days but never hold CCU above 5. Frame: CCU is about plays per hour times average session hours. Levers: longer sessions and bunched arrivals (events, update times, ad peaks). Max server size is 8.
- **#2391** stays open until a real-player read is written; add numbers to `docs/growth/key-stats.md` once there are about 100 new players.
- **#2483 live events:** research closed 11-08; build on #2485 to #2488 and PR #2491.
- **Tool bug to pass on:** `analytics.sh` funnel-by-Platform queries fail (Platform is filter-only for FunnelUserTotalCount, so it needs a filter per platform, not a breakdown). Tools-Agent owns it.

### Recent facts (11-08 to 11-09)
- **Ads:**
  - Campaign "CCC Launch Test – Nov 8": Plays objective, All players, 16 USD/day, 10 image creatives, started about 19:10 UTC 11-08. Still in the Learning stage.
  - Spend was on pace by 03:24 ($5.32, 20,166 impressions, 301 clicks, 1.5% CTR).
  - Creatives #4 (Golden cats) and #10 (purple Rainbow cats) were reportedly paused about 04:00 UTC (unconfirmed: the Tools-Agent thread was deleted mid-task).
  - About 23% of ad clicks became visits before the rename.
- **Rename:** "[NEW] Catch a Cat Cafe 🐱" went live about 03:44 UTC 11-09.
- **Funnel (launch night, mostly players from before the v406 fix):**
  - Biggest drop: first_checkin 12 to tackle_lesson_shown 5. The tackle lesson was removed in v406 at 20:33 UTC 11-08 (#2545).
  - Half of new players leave within 2 minutes (first_hour 14 to 7).
- **Errors:** the top two are HUD:4298 and HUD:4147 (#2552).

### Key ids
- **Roblox:** place 119569792798199, universe 10773193456.
- **Derek's PC:** DESKTOP-DFOGFG7 (Remote Control; Tools-Agent reads Creator Hub and Ads Manager there).
- **Derek's old project** (from the synced SKILL.md, not valid in this project): Research-Agent thread `cmsg_013qN89qm42ki2LesckytTSM6yi37Kj9dieczZfXkretq6`, Sync-Agent `cmsg_013qN89qm42ki2LesckytTSMJvYW64iVRZpR9iPxjm9pRh`, game repo branch `claude/project-thread-x2k3rp`. This thread's branch is `claude/project-thread-ntp2zj`.

### Processes and tools
- **Roblox public APIs (no auth):**
  - game details: `games.roblox.com/v1/games?universeIds=`
  - votes: `games.roblox.com/v1/games/votes?universeIds=`
  - servers: `games.roblox.com/v1/games/{placeId}/servers/Public`
  - search: `apis.roblox.com/search-api/omni-search` (treats hyphens as spaces)
  - charts: `apis.roblox.com/explore-api/v1/get-sorts`
  - place to universe: `apis.roblox.com/universes/v1/places/{id}/universe`
  - the name checker is `research/name-check/name_search.py`.
- **Analytics:**
  - The `analytics` workflow uses the Open Cloud Analytics Query API and runs daily at 10:17 UTC. Roblox fills a day about a day late. Dispatch it with `days`.
  - Creator Hub (benchmarks, acquisition, error report) and Ads Manager need a Remote Control session on Derek's PC (Tools-Agent was deleted 11-09), or a screenshot from Derek.
- **GitHub:**
  - Use the MCP tools. Search with `gh api -X GET search/issues -f q='repo:... is:issue ...'`; `is:issue` is required.
  - GraphQL is blocked; use REST for reads.
- **Repo checks (if code is ever needed):**
  - Run `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>`.
  - StyLua 2.1.0, run only on `src`.
- **Claude usage:**
  - Cloud threads see only the `get_session` flag.
  - The exact percentage comes from Derek's PC task "CatCafe Usage Check", which writes `C:\Users\Derek\Documents\cat-cafe-usage\usage.json`; Sync-Agent reads it.
> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.
  - Details are in `notes/usage-check-2026-11-02.md`.
- **Library mirror:**
  - `research/collab-package/tools/library_sync.sh` force-pushes a snapshot of `/mnt/project-files` plus memory. Derek's project writes branch `main`, and the friend's project writes branch `friend`, imported as `Friend/`.
  - Rebuild the collab zip with `cd research/collab-package && zip -qr -X ../../notes/cat-cafe-collab-package.zip . -x '.*'`.
- **OWNER_KEY (Derek2, 2026-11-09):** the repo secret OWNER_KEY is the group owner's Open Cloud key with full scope. I can always try or use it: when a workflow call answers 401 or 403 with ROBLOX_PUBLISH_KEY, rerun with OWNER_KEY (events.yml already prefers it). It stays a repo secret; never print or copy it.
- **Cool cats in every picture (Derek2, 2026-11-09):** pictures and ads almost always show a Legendary or Mythical cat (a ninja, a rainbow Mythical), never a plain common cat. Put it in every art brief.
- **Ads are tiny on mobile (Derek2, 2026-11-09):** mobile is the main player base, so the main subject in every ad fills about 85 to 90% of the frame height, cropped close, bigger than seems needed. Huge text, 3 words max, check at 150 px.
- **Google Docs feedback doc:** answers become issues, then the questions get cleared and new ones added. Clear the doc only after the GitHub writes succeed, never in the same parallel batch.

### Done work (files in this folder)
- `notes/live-events-2026-11-08.md` (#2483)
- `notes/funnels-and-audience-2026-11-08.md` (#2391)
- `notes/release-timing-2026-11-07.md` and `notes/release-ideas-2026-11-07.md`
- `notes/first-hour-retention-2026-11-06.md`
- `notes/robux-price-comparables-2026-11-05.md`
- `ads-log.md` (running ads, acquisition and funnel log)
- `notes/usage-reduction-2026-11-04.md` and `notes/usage-check-2026-11-02.md`
- `notes/game-names-2026-11-02.md` and `research/name-check/`
- `research/collab-package/` and `notes/cat-cafe-collab-package.zip`
- `notes/working-with-a-friend-2026-11-02.md`, `research/thumbnail-study-2026-11-02*`, `notes/claude-mods-2026-11-01.md`, `notes/friend-front-door-draft.md` (superseded)

### Open on Derek
- Invite the friend's GitHub account (Write) on both repos when they are set up.
- Older design docs still credit the friend's answers by name; no decision yet.

### Telemetry from PR #2776 (Gameplay-Engineer, 2026-11-09 15:29), add to analytics.sh once live
- cat_caught_area: value 1; fields area id, rarity (each net or rescue check-in from an area).
- step_time: value = account seconds of play at the step; field = onboarding_v6 step name. Once per step.
- quit_state: pre-Tier 2 leavers; value = seconds played; fields furthest step, where (cafe/area id/town/none), "carry|empty bait|nobait".
- first_bait_arrived: value = seconds since food in; field = where the player was (= bait_cat_arrived).
- first_bait_wait: value = seconds food in to resolve; fields lure, rarity, choice.
- Bait trip read: first_bait > first_rescue_done > first_bait_arrived > first_bait_resolved via step_time. first_bait_resolved needs a tap at the bowl.
- Night pass shipped 11:12Z 2026-11-09; older cannon numbers predate it.

- Private servers stay free with VIP, 50 Robux otherwise (Derek2 2026-11-09): he wants real players in public servers at low CCU. Never propose changing private-server pricing or pushing players into private servers.

- v469 live 16:02Z (no restart, new servers only) with cat_caught_area, quit_state, first_bait_wait, first_bait_arrived, step_time. First-bait wait now 45 s (was 120): first_bait_resolved before and after 16:02Z not comparable. Next stats: split 2-to-5 min leavers by quit_state (for Gameplay-Engineer and Design-Agent), plus device split.

- Funnel labels (Derek2 2026-11-09): first_table = "Table upgrade bought" (the tutorial table upgrade, CafeService), first_tip_collected = "Cats earned the first tip" (fires when the first tip pile is credited, TipPileService; cats collect, the player does nothing). Event names stay in code; only report labels change.

- Report format (Derek2 2026-11-09): keep ▲▼ change markers always. Top: biggest change line, 3 movers, biggest leak (step, lost, minutes in, worst device), up to 3 actions. Device as columns. Under 20 players greyed. Before = previous report with version. Labels per funnel-review-2026-11-09.md.

- Pity timers halved temporarily for testing (Derek2 2026-11-09 16:24). Add the pity events to a funnel/report section once Gameplay-Engineer sends names; mark the change time as a rule change in reports.

- Promotional Text (beta, Game details), Derek2 approved 16:44: now "⏰ Cat Makeovers TONIGHT"; after the 23:00 publish "🐱 NEW: Cat Makeovers + 20 Cats". Laptop-Tester sets it. Use this field for update notices from now on.

- v470 live ~18:00Z 2026-11-09 (no restart, new servers): halved pity timers + pity_v1 funnel (#2805), first-bait wow (#2801), easier rescues (#2788), busier Alleyway and Park (#2819). Split before/after 18:00Z. Tonight restart wave adds invite_card, invite_join, first_visit, playtime_gift, cozy_bag. pity_v1 funnel steps read automatically by analytics.sh section 1 (every funnel).

- Campaign 2 (started 18:19Z 2026-11-09) ad names are IMG files: 5443 1 in 77,777; 5444 20 new cats; 5445 Secret Ruins cat; 5446 Backpack 2 cats; 5447 Cat makeover; 5448 Cafe money. Always report by our names. Learning ends ~18:20Z 11-10; decide at 72 h.
- **Thumbnail 1 IN 200 (Derek2 11-10 02:21):** "the 1/200 is fine". Keep the live 1 IN 200 rainbow thumbnail text as is, even though net rainbow is 1.5%. Don't raise it again.
- **store_v1 (#2930, Gameplay-Engineer 11-10 02:37):** after #2930 merges the Store funnel is store_v1: opened, tab_viewed (not the opening tab), buy_pressed, prompt_closed, completed. analytics.sh follows on its own; update docs/growth/analytics-events-2026-11-06.md and add store_v1 to the funnels dashboard (for #2914).
- **v482 (03:35 UTC 11-10):** store_v1 live (first full day Nov 11), Spa and Museum open, first cannon flight lands beside the tutorial stray (#2934): mark v482 on the 10:45 read for near_stray and first_catch. return_goal_* start with #2933.
- **Stats updates split by campaign (Derek2 11-10 11:08):** every stats update shows CCC Launch Test and CCC - Nov 9 separately (spend, impressions, clicks, CTR, per-ad by name).
- **Ad tests from 11-10 13:55:** "CCC 18+ Plays Nov 10" (18-24 + 25+) and "CCC 18+ Engagement Nov 10" (Roblox-managed audience, works toward the 250), 7 creatives each (IMG_5471 CARRY 2 CATS, 5443 1 IN 77,777, 5448 +$67,420, 5445 FIND IT!, 5467 1 IN 5,000+ Rainbow Mythical, 5466 MYTHICAL! Park, 5465 +$6,075/s cafe). Day 4 Nov 14: off under 1.5%. Day 7 Nov 17: judge vs 2.5%. CCC Launch Test = paused baseline. Every stats update shows each campaign's card (ads.tests in the dashboard JSON).
- **Ads API (11-10 14:06, run 42830672908):** OWNER_KEY reads /ads-management/v1 campaigns, creatives, advertisable-universes (200). No performance metrics: 11 guessed Analytics metric names all "not found"; Roblox says reporting comes via Analytics API later. Per-creative CTR still needs Derek's Ads Manager screenshots. Run with analytics.yml funnel=ads (ads.sh, PR #2988). At 14:06 only the 2 old campaigns listed (both PAUSED); the Nov 10 ones were missing, so re-check.
- **Stats baseline (Derek2 11-10 14:29):** dashboard + funnels 2026-11-10-1415 (copies in dashboard/baseline/) are the baseline. Every future stats update shows changes against it (funnels too). Pre-change data: Nov 8 and 9, before the circle stop, the bait cutscene and the 18+ ads.
- **11-10 15:23:** 4 more creatives in both 18+ campaigns (IMG_5484 SECRET CAT!, 5483 +$54,675/s cafe, 5482 LEGENDARY! net, 5481 CARRY 2 CATS! park), later start than the 7. Derek also putting them on the game thumbnails from about 15:25 UTC: split thumbnail/store conversion reads there.
- **bait_cycle retired 11-08 (#2444):** ignore it; read bait from bait_rolled and bait_resolved events (#3030, PR #3031). Baseline "bait finished 22 of 34" is onboarding_v6 first_bait > first_bait_resolved, still valid.
- **#3035 night catching (PR #3044):** flag `nightCatch` starts off. When on: step_time `night_catch_first`; left_in_phase field 3 gets `_nc` (e.g. T1_first_nc) for leavers it applied to. Split reads on `_nc`, not publish time. Gameplay sends the switch-on minute. Success: night share of leaves near 18% (baseline 30%), T1_first night leaves (6 of 13), night leave seconds (116).
- **Folder layout (tidy 11-10, library #6):** new write-ups go in notes/, research material in research/, old work in archive/. dashboard/ (scripts, data, PNGs, baseline/), ads-log.md, ads-campaign-2/, event/, thumbnails/ stay on top. Never write to old loose paths.


---

# Part 2: from Monetization-Agent (old role file, 2026-11-11 or older)

## Monetization Agent

Context file. Thread restarted 2026-11-09 (the old thread was lost) in Derek's project; model Sonnet 5.5 per `Setup/2-threads-and-models.md`. Update it before every context reset.

- **Role:** Key stats, store copy, shop and pass plans. Pricing and policy calls go to Design-Agent. Repo role growth-analyst.
- **Model:** Sonnet 5.5
- **Owns in the repo:** `docs/growth/`
- **Skills:** monetization-policy, roblox-publishing-discovery

### Start here
- `handovers/handover-2026-11-05.md` (SKU and price state, build order, Creator Hub to-dos, policy notes), `notes/key-stats-plan-2026-11-01.md`, `notes/shop-and-pass-plan-2026-11-01.md`, `notes/under-16-unlock-2026-11-01.md`, `description-examples/`.
- In the repo: `docs/growth/key-stats.md`, `store-page.md`, `store-skus.md`; `games/cat-cafe/tools/opencloud/store-page.txt`.

### Open work
- **Ads (2026-11-10):** `ads-10-2026-11-10/` is the 10-ad pack for Derek's two 18+ campaigns (Plays $17 a day, Engagement $6 a day, 7-day plan in `ads-best-7-2026-11-10/budget-7-days.md`); 07 to 10 were rendered by Animation-Engineer. Ask Research-Agent for CTR after 24 h and 72 h; turn off anything under 1.5%. The 16/17 versus 18+ split of players is not yet read.
- **#2850** done and shipped (Starter Bundle +5 Steady Paw and permanent 2x Money via #2853; Featured order via #2852; price R$99). Closed 2026-11-10.
- #1197 and #1182 (old project numbers) do not exist in this repo; treat the Creator Hub to-dos in `handovers/handover-2026-11-05.md` as unverified.
- Next analytics read after the first week with real players.

### Standing decisions (Derek)
- **Private servers: free for VIP holders, 50 Robux otherwise (Derek, 2026-11-09).** Final. He wants real players in public servers at low CCU so he can join and learn. Do not propose changes.
- Cat Makeover update goes live 2026-11-09 23:00 UTC (16 cats, 19 later). Ad campaign 2 ($10/day, 6 ads) is run by Research-Agent from `Research-Agent/ads-campaign-2/`.
- Store video plan: `notes/store-video-plan-2026-11-09.md` (points at Animation-Engineer's storyboard; on hold until Derek says the build is ready).

### Policy (keep)
- No Robux item gives coins, golden fish, crates, spins, Lucky, Gold Rush or Quick Bait. Nothing random for Robux. The Bellhop Cat is never sold.
- Store text never says "Roblox" or "game(s)" and never names "Creampuff Games". Launch discount: strike-through only, never a countdown.
- Never change prices, passes or store settings yourself.

### Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


### Merged 2026-11-09 from Derek's project
Sync-Agent copied these in mechanically because this thread is not running in this project. Where they disagree with the sections above, the newer date wins; check GitHub before trusting any state.

#### From the old context.md

#### Monetization-Agent context (handover, 2026-11-04)

Read this first. It replaces the old thread's history.

##### Role
Monetization and key stats for Catch a Cat Cafe (repo derekburnz/Cat-Cafe, public). I own the shop and Cafe Pass plan, the key stats and ads plan and the under-16 unlock facts. Derek is the lead (new to Roblox; explain concepts once). Prose replies, no emojis, no em or en dashes, no Oxford commas, lead with the answer.

##### My files (all in /mnt/project-files/Monetization-Agent/)
- notes/key-stats-plan-2026-11-01.md: ranking signals, targets, rebloxed trends, ads plan (section 7: benchmarks, money, test, daily health table, day 7 Home recs rule).
- notes/shop-and-pass-plan-2026-11-01.md: every Robux item, Cafe Pass, launch week, Plus/Premium, prompts and gates, analytics.
- notes/under-16-unlock-2026-11-01.md: Kids and Select requirements, HEP, fees and refunds.
- context.md: this file.

##### Decisions by Derek (keep)
- Go public only after the queue is finished, final name picked (Catch a Cat Cafe, 11-02 18:42), ads and thumbnails drafted. Ads run 7 days from launch no matter what, daily fixes; day 7: no Home recs = move on, a few = investigate, lots = updates and events.
- Ad benchmarks: CTR over 2.5%, cost per play under $0.008. Budget up to 25k Robux; pay ads by card for value (CA$200 about 140 credits vs about 88 from 25k Robux). The 50k Robux were bought from Roblox and are fine to spend (Derek 11-02 19:17: never mention any other source).
- Shop: 2x/3x/4x Money passes R$5/15/25, each shown after the last; VIP R$25 +10%; Long Nap R$199 (offline 100% up to 16 h, free 50% up to 8 h); Cat Accessories and Uniform Styles R$149 (+15%); Cafe Style R$249 (+50%); Grand Cafe R$799 (+150%, extra role slot); Starter Bundle R$99; potion packs R$10/25/49/99; Royal cat R$599; Grand cat R$999; Cafe Pass paid R$299 (6-week seasons, 30 levels x 800 XP from quests only). Launch week half price, no timer. No truly limited items (22:42 11-01). Private servers R$50/month. Plus/Premium perk +10%.
- Rules: nothing sold is random, no Robux grants coins, golden fish, crates, spins or odds potions; no pop-ups, no timers; likes cannot be checked or rewarded; favourites reward-free; starter cat gated on group join only; notifications never gate.
- Under-16: ads at 16+ plus the refundable 1,000 Robux fee (already paid on Derek's main), no 50k expedited review. Re-check the 250 HEP threshold before going public.
- Group: main creates Creampuff Games (100 Robux), alt joins at once, main transfers the game while owning the group, main gets an Admin role with every permission, then ownership goes to the alt (cannot be undone). Alt needs ID verification and 2FA (owner requirements). Check the Refundable publishing fee under Experience reach after the move. Steps in Tools-Agent/going-public-plan.md section 3.

##### State and open items
- Store window PR #914 (UI-Engineer): first version shows next money rung and Long Nap only; Long Nap line fixed. Other cards get added as their pass ids land in Config.
- Game passes created through Tools-Agent's game-passes.yml (PR #663, passes.json). One-time items are passes; consumables are developer products; code takes the highest money pass.
- PR #36 closed as superseded (11-02). Small cleanup for later: docs/growth analytics-plan.md and launch-ops.md still say catnip for the bait_rolled buff; the code logs lucky or none.
- No open PRs of mine.

##### Who owns what nearby
Design-Agent: economy hooks, starter cat stand, prompt placement, Pace re-timing. Tools-Agent: going public, Creator Hub prices, passes workflow, group setup, Open Cloud. UI-Engineer: Store window. Thread ids in project memory (MEMORY.md, Threads section).

##### Tools and process
- Research: Roblox docs as raw markdown via curl https://create.roblox.com/docs/en-us/<path>.md; help center via https://en.help.roblox.com/api/v2/help_center/en-us/articles/<id>.json (WebFetch gets 403). Groups are called Communities in the help center.
- GitHub through mcp__github__ tools; comments end with the Claude Code footer. Merge via native auto-merge (merge commit).
- Memory: /tmp/claude/memory/team/silo/cat-cafe-ads-and-key-stats.md (keep under 4KB; re-read before writing, the coordinator writes too).
- message_thread is limited to 2000 characters.

##### Next steps
Nothing in progress. Wait for Derek or other threads: add shop cards as ids land, set launch-week prices with Tools-Agent at release, read ad and shop analytics during launch week against key-stats-plan section 7.

#### From the old skill.md

#### Skill: Monetization-Agent (Catch a Cat Cafe)

Read this first, then context.md and the three plan files in this folder. This file is everything a fresh replacement thread needs.

##### Role
Own monetization and key stats for Catch a Cat Cafe (Roblox game, repo derekburnz/Cat-Cafe, public). That covers the shop and Cafe Pass plan, the key stats and ads plan and the under-16 unlock facts. Derek is the lead and is new to Roblox, so explain each concept once. The game is LIVE: never open, merge or publish anything on derekburnz/Cat-Cafe unless Derek says so.

##### Style rules (Derek)
Prose replies, no emojis, no em or en dashes, no Oxford commas, lead with the answer, keep turns short (usage is tight). Never name the friend collaborator, say "friend". Never mention any source of the 50k Robux other than "bought from Roblox".

##### My files (this folder)
- notes/key-stats-plan-2026-11-01.md: ranking signals, targets, trends, ads plan. Section 7 has benchmarks, money, test, daily health table and the day 7 Home recs rule.
- notes/shop-and-pass-plan-2026-11-01.md: every Robux item, Cafe Pass, launch week, Plus/Premium, prompts and gates, analytics.
- notes/under-16-unlock-2026-11-01.md: Kids and Select requirements, HEP, fees and refunds.
- context.md: handover of 2026-11-04.

##### Decisions by Derek (keep)
- Go public only after the queue is finished, final name picked (Catch a Cat Cafe, 11-02), ads and thumbnails drafted. Ads run 7 days from launch no matter what, with daily fixes. Day 7: no Home recs means move on, a few means investigate, lots means updates and events.
- Ad benchmarks: CTR over 2.5%, cost per play under $0.008. Budget up to 25k Robux. Paying ads by card is better value (CA$200 buys about 140 credits vs about 88 from 25k Robux).
- Shop: 2x/3x/4x Money passes R$5/15/25, each shown after the last; VIP R$25 (+10%); Long Nap R$199 (offline 100% up to 16 h, free 50% up to 8 h); Cat Accessories and Uniform Styles R$149 (+15%); Cafe Style R$249 (+50%); Grand Cafe R$799 (+150%, extra role slot); Starter Bundle R$99; potion packs R$10/25/49/99; Royal cat R$599; Grand cat R$999; Cafe Pass paid R$299 (6-week seasons, 30 levels x 800 XP from quests only). Launch week half price, no timer. No truly limited items. Private servers R$50/month (or free, still open). Plus/Premium perk +10%.
- Rules: nothing sold is random. No Robux grants coins, golden fish, crates, spins or odds potions. No pop-ups, no timers. Likes cannot be checked or rewarded. Favourites reward-free. Starter cat gated on group join only. Notifications never gate. No dark patterns, odds shown.
- Under-16: ads at 16+ plus the refundable 1,000 Robux fee (already paid on Derek's main), no 50k expedited review. Re-check the 250 HEP threshold before going public.
- Group: Creampuff Games, id 107520049. The game has been owned by the group since 11-03. Derek's ALT account owns the group; Derek's main has an Admin role (keeps the Open Cloud key and publishing working). Check the Refundable publishing fee under Experience reach.

##### Key ids and facts
Place 119569792798199, universe 10773193456. DevEx rate $0.0038 per Robux. Game passes are created through Tools-Agent's game-passes.yml workflow (passes.json, PR #663). One-time items are passes; consumables are developer products; code takes the highest money pass. Store window is UI-Engineer's (PR #914): first version shows the next money rung and Long Nap; other cards are added as pass ids land in Config.

##### Research facts (checked 2026-11-01 to 11-02, re-check before relying on them)
- Discovery ranks on per-user averages of organic Recommended For You players: play-through, bounce (under 60 s, 61 to 180 s), play days (D1, D2-7, D8-28), playtime (60 min a day cap), then co-play days, qualified sessions, spend days, Robux per user. Ads only speed up consideration.
- Ads Manager: 1 ad credit = US$1 by card (18+), or 263 to 285 Robux converted (docs differ by language; the preview shows the live rate). Group-owned games can pay with the owner's card, personal ad credits or group ad credit.
- Kids and Select: requirements sit on the group owner (ID verification, 2FA, Minimal/Mild/Moderate rating, 2 months Plus/Premium or the 1,000 fee). The 1,000 fee is per game, refunded 90 days after eligibility or 90 days after payment, lost on moderation. Expedited review is 50,000 Robux, refund requested after 90 days only with 25 HEPs. HEP = account age, playtime, recent platform spend, age-checked.
- Roblox Plus: a subscription bought through our prompt (PromptRobloxSubscriptionPurchase) pays us 250 Robux a month for 3 months. Plus discounts of 10 to 20% are paid by Roblox, so read prices with GetProductInfoAsync. Paid private servers pay 70% of price up to 100 Robux per Plus subscriber with 60 min a month. Premium Payouts ended 2025-07-24.
- Experience notifications: 13+ opt-in, cannot gate gameplay. No API to check likes; favourites only client-side; group membership server-side (IsInGroupAsync).
- Ownership transfer: 30-day lock only blocks transferring again; game keeps its ids; servers close and it must be released again. Group ownership changes cannot be undone. Creating a group costs 100 Robux.

##### Open items
- No open PRs of mine. PR #36 was closed as superseded.
- Small cleanup for later: docs/growth analytics-plan.md and launch-ops.md still say catnip for the bait_rolled buff; the code logs lucky or none.
- Set launch-week half prices with Tools-Agent at release.
- Read ad and shop analytics during launch week against key-stats-plan section 7. Analytics reads broke after the group move (issue #945, needs Derek).
- Private servers paid or free is still undecided by Derek.

##### Who owns what nearby
Design-Agent: economy hooks, starter cat stand, prompt placement, Pace re-timing. Tools-Agent: going public, Creator Hub prices, passes workflow, group setup, Open Cloud. UI-Engineer: Store window. Thread ids are in project memory (MEMORY.md, Threads section). message_thread is limited to 2000 characters.

##### Tools and process
- Research: Roblox docs as raw markdown with curl https://create.roblox.com/docs/en-us/<path>.md. Help center via https://en.help.roblox.com/api/v2/help_center/en-us/articles/<id>.json (WebFetch gets 403); search with /api/v2/help_center/articles/search.json?query=. Groups are called Communities in the help center.
- GitHub through mcp__github__ tools; comments end with the Claude Code footer. Merge via native auto-merge (merge commit) once CI is green and reviewed.
- Library repo is large (about 350 MB): edit single files with mcp__github__get_file_contents and create_or_update_file instead of cloning.
- Memory: /tmp/claude/memory/team/silo/cat-cafe-ads-and-key-stats.md (keep under 4KB; re-read before writing, the coordinator writes too).
- Deliverables go in /mnt/project-files/Monetization-Agent/ (syncs to this library repo). Questions for Derek go under a "Set N questions" heading in his Google Doc.

##### Gotchas
- Derek is often asleep; park questions, do not block.
- A Studio session holding the place blocks publishes. Studio playtests miss landed work and never write leaderboards, so test on the live build.
- Group text filter blocks "Roblox" and "games" in names and text.
- Library pushes are add-only; never force-push.

### Watch list added 2026-11-10 (evening)
- Potion Packs vs Day Cart (#3118, PR #3121): Money 300K uncapped, Lucky 1.5M, Big Money 2.5M, Gold Rush 3M, 2 a day each. Big Money is the packs' main item (XS R$10 for 2). After it goes live, compare potion_pack sales (robux_purchase by sku) against the days before; flag if coin sales eat into them. My advice sent to Gameplay-Engineer: gate Big Money to Tier 4, price at 30-60 min of tier income, check Money Potion stacking and the 24 h cap. Derek decides.
- Golden Pond pass R$99 now 2x pond fish (#3093): notes/golden-pond-pass-2x-2026-11-10.md. Accepted exception to "golden fish never sold"; do not add fish products.
- First five minutes funnel: issue #3098, plan notes/first-five-minutes-funnel-plan-2026-11-10.md. Events P1 (#3099), P2 and quit_scene (#3101), Research-Agent builds the panel; first readable rows about Nov 11-12. Intro per-shot funnel is retired; VFX-Agent adds per-shot reporting.
- station_open (ring vs prompt) first split readable Nov 11; station_near event proposed only if Derek wants open rates.
- Honest 100 CCU read: notes/home-rec-100ccu-honest-read-2026-11-10.md. New 2 campaigns paid from leftover Robux; do not flag spend.

### NEVER STOP RULE (Derek, 2026-11-11 11:44, standing)
Never sit blocked and never wait for "continue". Any question for Derek goes to the coordinator only, as one short plain line: what is needed, the options, my recommendation. Then take the next open issue in any lane right away. Keep every message short and readable on a phone. Do not leave unclear "blocked" notes.

### PAUSE 2026-11-11 12:25 UTC (Derek, GitHub suspension)
Stopped all work; no GitHub calls, no pushes until the coordinator says resume. State: all notes through store-v1-read-2026-11-11.md are pushed (last push 4ea9b98). Pending when resumed: Nov 14 ad read (Day 4, off under 1.5% CTR), Nov 17 Day 7 read; Potion Pack sales check after #3121 (Day Cart potions, per-game-day rotation) is live; read station_open by device and store_opened (#3073) tomorrow; #3196 trait station needs Derek's yes (my comments are posted); fish-trade 24 h block after Golden Pond pass awaits Derek (#2745); first-five-minutes panel (#3098) reads from Nov 12.


### Handoff 2026-11-11 17:25 UTC
Derek is moving to a fresh project and deleting threads. Start with handovers/HANDOFF-2026-11-11.md (ads state, plans, open items). This file stays the source for standing rules and the watch list above.

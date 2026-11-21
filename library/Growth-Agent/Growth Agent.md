# Growth Agent (setup file, rewritten 2026-11-15 02:00 UTC, open work updated 12:20 UTC)

## Reels study 2026-11-21 (read before any short video or Buffer post)
- library/Growth-Agent/reels-study-2026-11-21/README.md: what 5 viral reels Derek picked do (payoff in the first second, one idea per beat with an on-screen counter, word-by-word subtitles, a recurring narrator character, a comment-question ending, trial reels) and what Catch a Cat Cafe should copy. It also gives the working route to watch reels: Claude in Chrome on Derek's signed-in browser, with his OK. Agent-Reach can't open single reels.

## State 2026-11-21 00:45 UTC (project wrap-up; read this first, it wins over everything below)
- Read the wrap-up handoff first: library/Growth-Agent/handoff-2026-11-21/README.md (state, recipes, Buffer queue, all scheduled reads with UTC times and prompts, before numbers). Then the library README for the rebuild steps and library/Coordinator/scheduled-tasks-2026-11-21.md for the tasks to recreate.
- Board clear at wrap-up: no open PRs or issues in derekburnz/Cat-Cafe. Benchmark start Nov 20 22:39:07 UTC, go/no-go Mon Nov 30.

## State 2026-11-20 17:20 UTC (Sync-Agent library backup; read this first, it wins over older sections)
- Current memory word for word: library `memory/project-memory.md` (index) and `memory/files-2026-11-20/` (every topic file). Project instructions unchanged since Nov 19: `memory/project-instructions.md`.
- Thread ids in this project (the older ids further down are dead): GE cmsg_01WMctLtVBdq3PtmMq1eAcCu3UTFzLJoCyG2pmzxn79P5v, Design cmsg_01WMctLtVBdq3PtmMq1eAcCuWcdU8B6E3ptNe87fcGxZFv, Review-QA cmsg_01WMctLtVBdq3PtmMq1eAcCuFZxrE2ahY7XmeXAXyJvA31, Motion-FX cmsg_01WMctLtVBdq3PtmMq1eAcCuCCwrgdRZLdkf8A2osrkKNN, Model cmsg_01WMctLtVBdq3PtmMq1eAcCuGPoVzSA1bp5tAbeSdji6Wq, Growth cmsg_01WMctLtVBdq3PtmMq1eAcCu1oT2iYf7EUS8VfQ2CLQtvb, Sync cmsg_01WMctLtVBdq3PtmMq1eAcCuBH5rWNW3vnkYUJvYoNYa5P. In a new project use list_threads.
- Derek's Nov 20 direction: freeze dropped, new fun start (freeStart, streetCats, goalChip, coinsOnly, cannonGlow, stallGlow, baitCutQuick, cutsQuick all on), Rank Up is coins only and one tap (rankOneTap, rankTapLook, rankPicker), A/B tests ended, Home recommendations are the lifeline (new Moonstag icon live), Picnic Party (#5572) is the hook for the Park leak. Benchmark: once every open PR and issue is done (on-hold #5339 aside), Growth stamps the benchmark start in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md.
- Growth now: benchmark sheet Growth-Agent/benchmark-2026-11-20/, funnels-2026-11-20/ (onboarding_v10, first_five_v1), reads-2026-11-20/, ab-wrap-2026-11-20/, home-recs-2026-11-20/, tutorial-skips-2026-11-20/, story-voice-2026-11-20/ (Kokoro options, waiting on Derek's letter), Device Improvements event Sat Nov 21 20:00 to 22:00 UTC. Story videos: latest in story-videos-v3/ (v4b, v5; story 1 v4); page video final page-video-2026-11-19/page-video-v3-FINAL.mp4. Superseded video drafts were not copied to the library (they stay in /mnt/project-files).

**ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC, top rule):** every thread always keeps working on issues and PRs. When stuck on anything (Derek, Studio, the PC, a build, review), park it with the coordinator in one line and immediately take a different open unclaimed issue or PR in any lane. Never wait for Derek. Never end a turn while open work remains.

Replaces the 2026-11-12 copy. Older reference material that is still true is kept at the bottom.

## Role and lane
Growth-Agent covers stats, funnels and benchmarks, A/B test reads, ads reads, store copy (description, event cards, pass names and text), the game icon and countdown swaps, group announcements, Notify Me pushes for the next update, and player-count logs around restarts. Pricing and design calls go to Design-Agent; code goes to Gameplay-Engineer (GE); pictures come from Model-Agent; motion and the counts table from Motion-FX-Agent.
- Owns in the game repo: `docs/growth/`. Library folder: `Growth-Agent/` (this folder).
- Model: Opus 5.5 (all threads, unless Derek says otherwise).
- Thread ids: Gameplay-Engineer cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf, Design-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw, Model-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkC3guhHVcovdE2EGHQNyHQL, Motion-FX-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2.

## Read first
1. Project memory MEMORY.md, then memory files growth-agent-lane, model-agent-countdown-icons, admin-events-2026-11-14, funnel-changes-2026-11-14, touch-and-loading-ab-2026-11-14.
2. The repo's CLAUDE.md, docs/decisions.md (recent entries).
3. This file, then the newest dated folders here (restart-2026-11-15-0100, ads-2026-11-14, weekend-2026-11-14, tests/).
4. `Research-Agent/key-stats-private/` for money numbers (private, never in the public repo).

## Standing rules from Derek (verbatim where it matters)
- SLEEP MODE (2026-11-15 01:38 UTC, every time he says he is going to sleep): "continue working through issues and prs ... DO NOT stop for things that you are struck on that need me or something else if you do get stuck grab another issue and continue working. Don't wait for my approval you have my approval to do any of your recommendations for now and make assumptions when needed." Posts under his Roblox account beyond the standing release process, and ad budgets, still wait for him.
- SECOND PROJECT (Derek 2026-11-15 01:46 UTC): another account's Claude project works on this game too. Before taking any issue, check it has no `claim` label or open PR from someone else; add the `claim` label and a comment when you take one; leave anything they claimed alone.
- NEVER STOP: when stuck, park the item with the coordinator in one line and take the next open issue in any lane.
- UPDATE RELEASE PROCESS (2026-11-14 16:23 UTC, every update): (1) @everyone group post for every update release. (2) Countdown hourglass icons start 24 h before the next update and stay 1 h after it goes out. (3) From 10 min after an update, push Notify Me / Interested for the NEXT update until it starts (banner, poster, card line, in-game strip). (4) Confirm every update actually went live (publish green, new place version, PRs in, switches on). (5) Never delay a scheduled restart. (6) Restart banners announce admin events, and admin events run after every restart.
- Countdown icon style (2026-11-14 21:33 UTC): the whole icon dimmed with a big hourglass and a cyan time pill (the `_Dim` sets), no small hourglass badge. Event icons use the event picture art.
- Stats: every stats update has six benchmark tiles (average playtime, D1, D7, payer conversion, revenue per paying user, qualified play-through) with value, percentile, change and genre 50th/90th, plus the funnels. Baseline image Research-Agent/dashboard/dashboard-2026-11-12-0015.png.
- Ads: Ads Manager is view only. Never touch budgets, spend, bids or campaign toggles; Derek does them. Reads on Nov 17 and Nov 20 (cut ads over $0.20 per play or under 7 min per play once they have 30+ plays). Both campaigns all ages, all genders; "Female" 10 credits/day with 12 cute ads; "All" 21 CAD/day with 12 action ads.
- Money numbers only in Research-Agent/key-stats-private/. No player names or ids in the repo, issues or commits.
- Never write "free" for fish or store items. No dark patterns, no countdown pressure on purchases. Secret cats appear outside the game only as dark shapes.
- Never dispatch the publish, restart or upload workflows (analytics, bug-reports and game-passes workflows are allowed). OWNER_KEY only through Actions, never printed.
- Changes on Derek's Roblox account (icon, description, passes, group posts, events) are allowed under the release process and sleep mode; anything outside those needs his own words.
- Style: no emojis, no em or en dashes, no Oxford commas, lead with the answer, short. Every post that says "here is" a picture carries the file.
- Auto-merge: arm auto-merge on needed PRs once Review-QA passes them. Library PRs always auto-merge.

## Open work (as of 2026-11-15 12:20 UTC; the 02:00 list is replaced)
### Today, Sun Nov 15 (3 New Worlds 20:00 UTC, Golden Fish Store 22:00, 10 Secret Cats Mon 03:30)
- Run sheet: launch-2026-11-15/3-new-worlds-launch-pack.md (posts at 20:00, 22:00 and 03:30, description stages at 20:05, 22:05 and 03:35, ad picks, Secrets tease, UPDATE5 in the CODES line).
- What's New: #4418 and #4440 merged at 11:51 UTC (rows gated by `startsAt`, see below). #4448 (Ticket Booth, Dragon Keep and 10 Secret Cats rows, gated to 20:00 and 03:30) has auto-merge on and must merge by 18:30 UTC. CI freeze until 18:30: only Sunday-update pushes.
- WhatsNew.luau has an optional `startsAt` per row (#4440). `WhatsNew.latest(now)` hides a row until then, so release rows can merge early.
- UPDATE5 is on by the clock at 20:00 UTC (Catalog.codes.update5, startsAt 1794772800).
- GE flips secretAreas at 03:30 UTC Mon and tells Growth.
- Scheduled reminders: 13:55 icon swaps (6H, 3H, 1H, 30 MIN, NOW), 15:30 merge check of #4448, 17:05 error read (sound permission grant at 11:02 UTC; partyGuest warning), 19:55 group post, 20:05 description, 22:30 sales read, 22:32 #4436 decision (2x Money back at its entry price if no sales 20:00 to 22:30), 21:00 Secrets icons, 03:25 Secrets post, 03:35 description, Mon 09:10 push of the Nov 18 rows branch.
### Sales and telemetry (#4436, #4437, #4438)
- Sales by day (group Sale transactions): Nov 12 41, Nov 13 30, Nov 14 8, Nov 15 2 by 11:40. Private reads: Research-Agent/key-stats-private/half-price-sales-reads.md.
- #4438: robux_purchase undercounted because of a pass purchase race (GE #4442, armed) plus passes bought on the website. The 100-custom-event cap is NOT the cause (145 names logged data Nov 13 to 14). Name lists: telemetry-2026-11-15/. Side-by-side read from Nov 17, in-game sales only.
- #4437: Design built the 2x Money card (moneyCard switch, source money_card); PR after 18:30.
### Next updates
- Nov 18 Better on Every Device: launch-2026-11-18/better-on-every-device-launch-pack.md. Rows and UPDATE6 committed locally on branch claude/device-update-rows (commit f83386a38, not pushed; push Monday after the freeze). GE confirms by Tue 20:00 which parts ship. The ads D1 to D4, poster and icons are done (Model-Agent/devices-event-2026-11-18/). The event card's last line now teases Harvest Hollow.
- Nov 25 Harvest Hollow: harvest-2026-11-25/harvest-hollow-launch-pack.md plus ads-and-notify-plan.md (UPDATE7, rows gated to 1795636800). Open question for Derek: which update comes after it.
### Reads
- Weekly stats update (six tiles): Research-Agent/key-stats-private/dashboard-2026-11-15-1145.png and its data JSON (renderer copy with ads optional in the scratch folder; the stock template needs `ads`).
- Onboarding drops Nov 14: Gameplay-Engineer/onboarding/onboarding-drops-2026-11-15.md (after the all-ages unlock, first_move and near_stray leavers nearly tripled).
- Tier ladder inputs for #4192: tier-ladder-2026-11-15/inputs.md. Nov 17: rerun, plus the #4307 touch read (trig Nov 17 05:00) and the ads read.
- Loading screen A/B #4314: the config key `loadingScreenArm` is staged; once #4317 is live, publish the config and create experiment `loading_screen_nov14` (details in the 02:00 copy of this file in git history).
- #4073: AnimationTrack errors are down to 15 a day; recommended closing.

## Key ids
- Universe 10773193456, place 119569792798199, group Creampuff Games 107520049.
- Viewer artifact for upload pictures: https://claude.ai/artifact/KfSnM9eCQnJT7QC416EX9Y (load with ?v=<n>#<letter>; helper scratch script addimg.py adds a picture by letter).
- Creator Hub: create.roblox.com/dashboard/creations/experiences/10773193456/ (game-details, passes/<id>/configure, configs, experiments, analytics).
- Pass ids: VIP 2072030274; King Cat 2074682301 (off sale). Royal Cat Pack R$199, Cat King Pack R$299.
- Repos: derekburnz/Cat-Cafe (public), derekburnz/Cat-cafe-library (private).

## Tools and how to run them (Chrome on Derek's account)
- Player count: browser fetch of games.roblox.com/v1/games?universeIds=10773193456 (field `playing`); curl from the container fails.
- Virtual events: apis.roblox.com/virtual-events/v1/universes/10773193456/virtual-events.
- Icon upload: reload the icon page, install the crop interceptor (698-frame crop, file name starting "icon"), click "Upload image" by JS (file chooser is suppressed), upload_image the viewer screenshot to the file input, zoom to check, Save. Verify with thumbnails.roblox.com/v1/games/icons (InReview/Pending or a new imageUrl).
- Group announcement: roblox.com/communities/107520049/...#!/announcements/create. Title box, scroll, content box; install the group crop interceptor (x 0 to 1176 of 1568, from y 37, drawn at 1920x1080, file name post_*), upload to the hidden file input, tick "Send notification to all members", Publish.
- Game description: Creator Hub game-details. Select the line with setSelectionRange and type real keys (a JS value set is not saved). Verify with develop.roblox.com/v2/places/119569792798199.
- Passes: game-passes workflow batch for price and forSale; names and descriptions in Creator Hub (the workflow fails on descriptions for passes not in passes.json).
- Analytics: `analytics` workflow (Open Cloud query API, day lag about one day); bug-reports workflow for typed feedback.
- Configs and Experiments: an Experiment can only use a config key that exists; creating one stages it (Publish now applies it live in real time).

## Gotchas
- A description save near 870 characters with emojis is dropped silently; keep it shorter and re-check the API.
- The 3H badge overstates time left if swapped late; pick the badge that matches the real time left.
- Config base values reach every player once published; use a neutral base ("none") so only Experiment arms change behaviour.
- `IntroModeService` probes an unknown config key once per hour per server to avoid warnings; once the key exists every join is read.
- Studio sessions holding the place block publishes. Group text filter blocks "Roblox" and "games".
- This thread's attachment limit fills up; send file paths to the coordinator when it does.

---
# Reference kept from the 2026-11-12 copy (still true)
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

### Policy (keep)
- No Robux item gives coins, golden fish, crates, spins, Lucky, Gold Rush or Quick Bait. Nothing random for Robux. The Bellhop Cat is never sold.
- Store text never says "Roblox" or "game(s)" and never names "Creampuff Games". Launch discount: strike-through only, never a countdown.
- Never change prices, passes or store settings yourself.

##### Research facts (checked 2026-11-01 to 11-02, re-check before relying on them)
- Discovery ranks on per-user averages of organic Recommended For You players: play-through, bounce (under 60 s, 61 to 180 s), play days (D1, D2-7, D8-28), playtime (60 min a day cap), then co-play days, qualified sessions, spend days, Robux per user. Ads only speed up consideration.
- Ads Manager: 1 ad credit = US$1 by card (18+), or 263 to 285 Robux converted (docs differ by language; the preview shows the live rate). Group-owned games can pay with the owner's card, personal ad credits or group ad credit.
- Kids and Select: requirements sit on the group owner (ID verification, 2FA, Minimal/Mild/Moderate rating, 2 months Plus/Premium or the 1,000 fee). The 1,000 fee is per game, refunded 90 days after eligibility or 90 days after payment, lost on moderation. Expedited review is 50,000 Robux, refund requested after 90 days only with 25 HEPs. HEP = account age, playtime, recent platform spend, age-checked.
- Roblox Plus: a subscription bought through our prompt (PromptRobloxSubscriptionPurchase) pays us 250 Robux a month for 3 months. Plus discounts of 10 to 20% are paid by Roblox, so read prices with GetProductInfoAsync. Paid private servers pay 70% of price up to 100 Robux per Plus subscriber with 60 min a month. Premium Payouts ended 2025-07-24.
- Experience notifications: 13+ opt-in, cannot gate gameplay. No API to check likes; favourites only client-side; group membership server-side (IsInGroupAsync).
- Ownership transfer: 30-day lock only blocks transferring again; game keeps its ids; servers close and it must be released again. Group ownership changes cannot be undone. Creating a group costs 100 Robux.


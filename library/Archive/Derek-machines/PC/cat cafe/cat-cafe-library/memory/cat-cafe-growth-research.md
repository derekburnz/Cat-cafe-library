---
name: cat-cafe-growth-research
description: Where the Cat Cafe market research, analytics plan and monetization plan live, plus the key 2026 Roblox numbers and policy facts they rest on
metadata:
  type: project
---

Written 2026-10-25 by the growth-analyst thread. Docs in the repo under docs/growth/ (the old /mnt/project-files/cat-cafe/ mirror is gone): comps.md (comparable games, 40 sources with dates), analytics-plan.md (funnels, economy, custom events aligned to data-model.md section 16), monetization.md (soft-launch passes, lure food modelled as a paid random item).

Key facts (source dates in comps.md):
- Roblox Q2 2026: 123M DAU, 27M monthly payers, age-checked users 35% under 13 / 38% 13-17 / 27% 18+; algorithm uses a 28-day window since Apr 2026.
- GameAnalytics 2026 (titles over 1M MAU): median D1 10.3%, D7 1.6%, D30 0.5%; median session 9.8 min; 3.8% paid; ARPPU $0.70.
- Pass prices (Statroblox, Oct 2026): median R$180, most common R$99, Simulation genre R$150, ~7 passes per game.
- Steal An Egg (released 2026-07-25): 9.4B visits, 1.3M CCU, ~$74.7M est. revenue; pulled 2026-08-24, then Roblox banned reward-driven media feeds for Kids/Select (2026-08-25).
- Paid random items clarified 2026-05-26: odds per outcome summing to 100%, live luck odds, "Details" label, PolicyService gating. FTC complaint about manipulative design filed 2026-05-20.
- No polished cat cafe game exists on Roblox; theme comps are roleplay hangouts under 100 CCU. Best cat comps: Care For Cats (28M visits, 9k peak, Nov 2025 release), Kitten Game (621M visits, 6k CCU).

Update 2026-10-26: growth docs live in the repo derekburnz/purr-pot under docs/growth/ (PR #33 aligned them with design v0.3; shared-folder copies mirror it). Design v0.3 replaced no-stealing with carry bumps (Derek approved). Name check: "Cat Cafe" is used by 7+ Roblox titles (incl. Adopt Me's Cat Cafe venue, a near-identical "Run a Cat Cafe") and a Steam game; recommend a distinctive name plus "Cat Cafe" as descriptor (e.g. "Cat Cafe: Cat Cafe"), pending Gavin's round 2 answer. Soft-launch passes now Long Nap, VIP Decor Set, Cat Accessories, Uniform Styles (Second Cat Room dropped: no cat room cap).

Recommendations adopted in docs: PvE catching, no stealing/trading/paid random items in v1; soft launch with 4 passes (Long Nap, Second Cat Room, VIP Decor Set, Cat Accessories), free private servers, no cash product (cash would make lure food a paid random item; option B in monetization.md section 7).

**Why:** future threads (store page, launch plan, weekly metrics) should build on these docs instead of re-researching.
**How to apply:** read comps.md section 8 for the iterate-vs-pivot rules and analytics-plan.md section 9 for targets. Re-verify any number older than a month. Related: [[roblox-dev-plan]].

Cat cafe name comps, Roblox API 2026-10-27 15:40 UTC (Derek asked; sheet /mnt/project-files/Tools-Agent/cat-cafe-comps/): 100k+ visits: My Hello Kitty Cafe 522M (licensed), Meow Cafe Game 18.9M (0 playing), Cat Cafe Tycoon 647k (0 playing), Own a Catboy Cafe 375k (released 2026-10-03, 1,961 playing), Cat Cafe Kitty House 196k (17 playing). Under 100k: Own a Cat Cafe! 72k, Work at a Cat Cafe 28k, My Cat Cafe 6k. Their thumbnails share one big close-up character with big eyes, saturated colours and event banners; our store art brief follows that. Search used apis.roblox.com/search-api/omni-search plus games.roblox.com/v1/games (no auth).

---
name: home-thumbs-2026-11-16
description: Home page thumbnail set A to E and the cat and net icon made Nov 16 for Growth's brief; Derek OK'd; folder, rules and how to rebuild
metadata:
  type: project
  modified: 2026-11-16T15:31:49.564Z
---

Model-Agent made the Home page set on 2026-11-16 from Growth's brief (`Growth-Agent/home-recs-2026-11-16/briefs/1-...md`). Derek OK'd all five thumbnails and the new icon the same day (relayed by Growth and the coordinator 15:22 UTC). Growth uploads; plan was live Tue Nov 17 20:00 UTC with Better on Every Device, held to Nov 24.

Folder `/mnt/project-files/Model-Agent/home-thumbs-2026-11-16/`: A CatchIt (MYTHICAL!, Balloon Cat), B CatsWork v2 ("$1,000,000" with no plus: only the balance is a verified number), C Collect ("100+ CATS!", the game had 126), D Cannon (BOOM!, Comet), E Back Pack control, `CatCafe_GameIcon_CatAndNet_512/1024`, `contact_sheet_150px.png`, `icon_test_sheet.png`, `CatCafe_VideoPoster_Caught_1920x1080.png` (poster frame for the gameplay video, upload quota frees Dec 9).

**Why:** Home play rate was 0.37% against a genre median of 2.15%; update-themed thumbnails lost to the one that showed a cute thing a kid understands.

**How to apply:**
- Rules for any later Home thumbnail: one big hero, one number or rarity word, three words or fewer, no title, real in-game cats only, nothing that matters in the bottom 15%, every number must be a true game number, check at 150 px. No secret cats or dragon as Home thumbnails.
- Rebuild: `src/home16.py`, `icon16.py`, `poster16.py` with `FA_EV` and `EV_FONTS` pointed at `Model-Agent/store-and-ads/update-2026-11-12` (and its `fonts`), `ads.py` from `store-and-ads/ads-women-2026-11-12/src`, cut-outs in `src/cut/` (made by `src/cut.py`, paths patched to the local clone).
- A thread holds at most 24 attached files: when full, give paths and ask the coordinator to post the pictures.
- Related: [[model-agent-state]], [[icons-and-ads-2026-11-15]].

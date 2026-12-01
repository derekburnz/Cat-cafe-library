---
name: model-agent-lane
description: Model-Agent open work, pictures waiting for Derek, ids, thread ids and gotchas as of 2026-11-12 13:15 UTC
metadata:
  type: project
---

Model-Agent thread (Derek's project). Role file and how-to: /mnt/project-files/Model-Agent/Model Agent.md. PRs: login derekburnz, branches claude/<topic>, Review-QA-Agent reviews the head, then Model-Agent arms auto-merge (MERGE). Pictures for Derek go in /mnt/project-files/Model-Agent/for-derek-2026-11-11/ with the path sent to the coordinator (this thread is at its attachment limit).

Derek 2026-11-12 09:04 UTC: "you had my global ok". Picture OKs settle at my recommended yes, do not hold builds or merges; he can still ask for changes. Not covered: public posts under his Roblox account, ad campaigns, restarts, store page uploads. When the lane is empty, look through open issues and ask the coordinator; never sit idle.

Merge freeze on main 21:00 to 22:10 UTC 2026-11-12 (launch restart 22:00 UTC): no auto-merge landing then.

Secret cat ghost uses Transparency 0.5 via rbx_export.GHOST. Icon ids: Model-Agent/store-and-ads/icon-ids-2026-11-12.md.

Merged by 13:00 UTC: #3525, #3527, #3534, #3541. Armed 13:01 UTC after Derek's "shoes look good" and "same with icon/banner": #3546 Speed Shoes (#3538), #3569 Friday art in docs/growth/store-art/2026-11-13-update/. Scheduled check 20:30 UTC disarms anything still open before the freeze.

Friday 2026-11-13 22:00 UTC update (#3523): Speed Shoes (500, sale 375; worn = child Models _Left and _Right), 3 golden crates, Secret cats on. Art in store-and-ads/friday-2026-11-13/. Game icon = CatCafe_Icon_J_TraitRoll (Derek picked 1).

Menu redo (Derek 12:46 and 13:00 UTC, #3553, #3558): 32 phone-size mocks, today beside new, in Model-Agent/station-menus-3558/ (kit.py, batch1 to batch5.py, batchN/ frames, cut/ station pictures) and arcade-menu-3553/. Today's pictures come from tools/cloudcheck uigate.mjs --profile smallphone --scene <Scene> (about 30 s each). Store rework and Sale badge (#3572, order #3562): store-rework-3572/ (store.py); only unsold items are halved and tagged, list in #3572 comments. Menus update event picture: store-and-ads/station-menus-update/ (repo PR once Derek says yes, by 15:00 UTC Friday). Gameplay-Engineer builds from the frames; all sheets are with the coordinator for Derek's OK. Derek 13:10 UTC "go with recommended for all": batches 1 to 5 and the Store are OK to build. Later: codes redo (codes2.py), world boards (boards.py), settled at build as drawn. Event picture PR #3579 armed; use it only once the restyle is live and matches. Library copy through 13:15 UTC (PR #20).

Other: ad files in Model-Agent/store-and-ads/. Library flow: push to claude/project-thread-1rkbux, PR, merge.

Derek's decisions: Secret cats show in ads, thumbnails and store pictures only as a dark shape with a question mark, never the real look (2026-11-12 12:12 UTC); Saturday 2026-11-14 contents on #3523 and its picture draft are a yes; Mystic Pool keeps the built look; show models with a cat for scale; ads show the game and cats, few odds, only true claims.

Thread ids: Gameplay-Engineer cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf; Review-QA-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5; Design-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw; Motion-FX-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2; Growth-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk3utQiHH2TzPj7jiwhsYeNb.

Gotchas: after build_all.py revert CatCafe_Palette*.png, ShinySparkle, sheet_*.png and put the CatCafe_Sign_VipPlate row back before the Trader row in manifest.json and gates.md; two art PRs both change the gates.md count line; keep `s.put` order in camps.py; worldscan needs PARTS_ONLY; top-down pictures rotate 180; cats `toes` is a 4-tuple; the Library re-encodes PNGs (compare pixels, not md5); cloud threads cannot reach roblox.com, Growth-Agent reads moderation state.

Related: [[derek-preferences]], [[cat-cafe-current-state]]

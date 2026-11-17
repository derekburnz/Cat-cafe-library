---
name: cat-cafe-audio-sheets
description: Cat Cafe sound sheets (several sounds in one Roblox upload via PlaybackRegion) and the 2026-11-01 release batch of 15 cues, its hooks and who owes what
metadata:
  type: project
---

2026-11-01, Derek's 22:59 rule (everything queued ships before release) brought 15 new cues with only 6 audio uploads left, so they share two sound sheets (PR #634): assets/cat-cafe/audio/sheets/CatCafe_Sheet_World.ogg (mono, 3D: bellhopBell, rainbowNear, campSplash, campBasket, campRattle) and CatCafe_Sheet_Moments.ogg (stereo, flat: jingleEpic, jingleLegendary, jingleMythical, jingleRainbow, jingleLuckyDay, rallyCheer, uiReelTick, uiReelStop, uiTradeTick, uiTradeDone). Parts are gated alone under sheet-parts/<kind>/; synth.py SHEETS builds both and prints regions. Cue rows: `sheet = "sheetWorld"`, `region = { start, stop }`; the sheet's own row (sheetWorld, sheetMoments) holds the id and is preloaded. Audio sets PlaybackRegionsEnabled and PlaybackRegion, plus a timed Stop backstop. A changed part costs one re-upload of its sheet. upload.py maps CatCafe_Sheet_X to cue sheetX. Ids: sheetWorld 117195695201052, sheetMoments 137051883099106 (#637).

Hooks: rarity stings at catch, rescue, tame and on your own SecuredRare (one guard, 4 s, bigger wins); rainbow strays (Variant "rainbow") twinkle rainbowNear; Clock attribute LuckyDay plays the chime 3.4 s later. Audio plays the reel, trade and rally cues itself since #888 (nothing played them before); Animation fires Audio/Beats.luau `Beats.hit(beat, at)` (bellRing etc.).

2026-11-02, F89 rare decor (Model-Agent relay, PR #650 merged 00:40): a third sheet CatCafe_Sheet_Decor.ogg (mono, 3D), sheetDecor 120455178308557, seven cues decorBlossomTree, decorBathtubSofa, decorHollowLog, decorIceCream, decorDuckFountain, decorJukebox, decorCatTree. Logic.decorSound(DecorId) gives the cue and an optional moving part name; init.luau noticeDecor scans each Plot's Decor folder and plays once within 12 studs, re-arming at 24 (Logic.rareNotice, never a loop). Moving parts are child Models named *_Swing, *_Spin, *_Bob (Effects/Motion.luau, #647); Blossom, Bathtub, Hollow Log, Ice Cream (Sign_Spin), Duck Fountain (Ducklings_Spin), Jukebox (Record_Spin) and Cat Tree (Toy1_Swing, cat height) names are all wired (#650, #655, #659, #661); a renamed part is a one-line change in Logic DECOR_SOUNDS (the model is the fallback).

2026-11-02, F93 net swing (PR #670): CatCafe_Sheet_Catch.ogg (mono), sheetCatch 104211245998996: netSmack, netBounce, strayHop, wordGreat, wordExcellent. NetSmackPress plays your whoosh then smack after Config.NetSmackDelay; others' NetSwung plays theirs; your own miss bounces; HopAt plays strayHop and suppresses straySprint (N297); CatchResult grades pick the word (Logic.catchWord, via the onRemote helper). Same day PR #675 silenced catLevelUp and the zone chimes with their toasts (UI #669, Derek 10-28 "spammy").

2026-11-02, F92 Team Rescue (PR #765): the 5.2 rescue rows never had files (rescues were silent), so all ten plus teamRescue share CatCafe_Sheet_Rescue.ogg (mono), sheetRescue 105628750022355. TeamRescue moment (Gameplay #763) plays teamRescue flat on both screens over rescueDone (C major, pip from C5).

2026-11-02, F90 cafe orders (#784, id PR #884): CatCafe_Sheet_Cafe.ogg, sheetCafe 100577291813581 (orderPour, orderDing, trayClink, tipBank), the month's last upload on Derek's OK 19:12. tipSweep reuses tipPile's file.

**Why:** the upload cap would have blocked the release batch; sheets keep future batches cheap.
**How to apply:** add new short sounds to a sheet (or a new sheet) when uploads are scarce; keep 3D parts in a mono sheet. See [[cat-cafe-audio]], [[cat-cafe-audio-upload]].

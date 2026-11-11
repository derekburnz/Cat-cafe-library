# Animation-Engineer handoff, 2026-11-11 17:20 UTC (threads ending, moving to a fresh project)

Read this first, then `Animation Engineer.md` in this folder. That file has the role, standing rules, tools and gotchas, last fully updated 11-09. The older notes are `handovers/handoff-2026-11-11.md` (12:25) and `handovers/handover-2026-11-05.md`. Nothing is left unpushed on any local branch.

## Open PRs (auto-merge on with MERGE; each will merge itself once CI is green)
- **#3329 `friend/mystic-pool` (part of #3314).** Mystic Pool model and roll effect.
  - Main was merged in at 17:15 (#3313 Traits is merged), and auto-merge is on.
  - **Model** (`assets/cat-cafe/blender/mysticpool.py`, `CatCafe_Camp_Park_MysticPool`): Sage Sorrel, a wizard cat whose hat and beard ride `_Sage_Head`, his cape `Prop2` and his staff `_Sage_Staff` on `LegF2`; a stone ring; `_Liquid_Glow` (Neon); a pad; and the MYSTIC POOL sign.
    - Attachments: `PromptAnchor`, `BangAnchor`, `GlowAnchor`, `PoolDrop` and `StaffTip`. The root has the attribute `SageTurn` = -20.
    - It sits on the Picnic station's spot. Gameplay swaps the Catalog model name when the `traits` LiveFlag goes on.
  - **Effect:** `Effects/MysticPool.roll(station, cat, rarityId, onReveal) -> skip`.
    - `rarityId` is `"common"` to `"mythic"`, as in `shared/Traits.RARITIES`. Colours come from there too.
    - `cat` is a Model, an asset name such as `"CatCafe_Cat_Tabby_Sit"`, or nil.
    - The sequence: the staff goes up, the cat floats and drops in, the liquid steps every 0.6 s and stops on the rolled rarity, then the cat pops out and `onReveal` runs.
    - A mythic gets a purple flash, a rainbow shimmer, stars and confetti.
    - `skip()` jumps straight to the card. Reduce Motion shows the final colour and the card at once.
  - **Logic:** `Logic.poolSteps`, `poolSeconds` and `poolAt`; numbers in `Presets.mysticPool`; the `poolBubble` emitter. The spec is `EffectsMysticPool.spec`.
  - **Still to do, Gameplay or UI's side:** the station menu calling `roll`, and the Catalog swap behind the flag. Then a Studio check of every rarity: colour order, timing and tap to skip. Leave #3314 open until those land.
- **#3289 `friend/stray-call` (part of #3022).** The waiting stray hops, looks and flicks its tail at you within 30 studs.
  - It had an `Effects/init.luau` conflict with StationReveal. I merged main in at 17:18 and kept both lines; the type check and Effects specs (416) pass. Auto-merge is on.

## Closed today
- Merged: #3021 Golem carry (closed #3018), #3269 station reveal burst, #3273 golden decor polish (closes #3271), #3293 cannon course fix (closes #3292).
- Issue #3232: the home video re-upload. Derek2 uploaded the v2 video and it's in Roblox's review.

## Waiting on others
- **#2687 station unlock epic:** my parts are merged. Close it once Sound's #3270 (fanfare) merges.
- **#3314 Mystic Pool:** see #3329 above. Gameplay owns the menu, payment and saves. Monetization signed off on the stacking.

## Home video (Derek2, 11-11)
- Uploaded: `/mnt/project-files/Animation-Engineer/CatCafe_HomeVideo_WithMusic_v2_27s.mp4`.
  - It's 27.6 s at 1920x1080.
  - The cut: 0 to 11 s of Sound's cut, then 14 to 23 s (it ends after the Sphinx card), then Laptop-Tester's `core-loop-v2-1080p` from 21.9 s to the end.
  - The music is `Sound-Agent/trailer/CatCafe_Trailer_Music_28s.wav` at -24 LUFS, with a 0.3 s fade in and a 1.5 s fade out.
  - The no-music version sits next to it.
- **Upload rules** (saved in memory as `roblox-video-upload.md`):
  - The page has one video slot, so remove the old video first.
  - There are 3 uploads per rolling month, and the next reset is Dec 9.
  - Refreshing or closing the tab while the upload bar runs still uses up one upload. Remind Derek every time.
- Never upload videos yourself. Derek uploads them.

## Gotchas learned today
- **Blender transforms gate:** a piece can't carry an object rotation. To turn a whole built cat, as `mysticpool._sage` does:
  - turn its mesh: `ob.data.transform(R)`;
  - turn its primitive log: `common.PRIMS[ob.data.name]`, since rbx_export builds parts from PRIMS, not the mesh;
  - move `ob.location`.
- **Neon parts:** an object name ending in `_Glow` exports Neon and walk-through. `_Water` exports Glass at 0.3.
- **Borrowing cat props:** to give a one-off cat props, put it in `props.PROPS` / `PROPS2` just around the `cats.build_cat` call, then take it out again, as `mysticpool._sage` does. The NPC cat needs no roster entry.
- **cloudcheck's analyzer** doesn't narrow on `IsA`. Cast instead: `d :: Model`, `found :: Attachment`, `(src :: Model):Clone() :: Model`.
- **The UI gate on PRs** compares against main's baseline. A red UI gate from a finding the PR didn't cause means main has moved: merge main in and push. Today's case was #3319's TipJar fix.
- **Auto-merge:** `PUT /repos/{o}/{r}/pulls/{n}/ccr/auto_merge -f merge_method=MERGE` returns 422 "clean status" when no checks are pending yet. Retry once the new push's checks have started.
- **Local uigate** takes longer than 10 minutes. Don't run it in the foreground; CI runs it.

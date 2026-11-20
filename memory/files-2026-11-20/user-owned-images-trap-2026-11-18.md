---
name: user-owned-images-trap-2026-11-18
description: Images uploaded on Derek's user account never load in game; always upload-image.yml with owner group; Nov 18 sweep fixed 71 ids (#5247)
metadata:
  type: project
  modified: 2026-11-18T14:38:47.603Z
---
upload-image.yml defaults to owner **user** (Derek's account). The game is owned by the Creampuff Games group, and a user owned image never loads in game. Always pass `owner: group`.

Nov 18 2026 (Model-Agent, PR #5247): Derek said "harvest hollow image isnt loading". AssetCheck (run-luau.yml, script AssetCheck.luau, ids input; prints `ours=true/false`, true = group owned) over all 490 picture ids in src found 72 user owned. 71 re-uploaded group owned and swapped (old/new table: `assets/cat-cafe/exports/icons/group-reupload-2026-11-18.md`). Theme.iconSheet left (unused). Harvest Hollow also had no `Theme.areaPictures.harvest` cannon card; added `Area_harvest.png` (99559086501127).

**Why:** the fallback glyphs hide a broken picture, so these went unnoticed for days (some since Nov 10). Same trap as #2866 and #5120.

**How to apply:** after any image upload, check the id with AssetCheck and look for `ours=true`. To sweep: grep `rbxassetid://` ids from games/cat-cafe/src (skip client/Audio), feed them to AssetCheck (276 ids ran fine in one call). Related: [[model-agent-lane]], [[ci-and-actions-traps]].

---
name: cat-cafe-cloud-images-reports
description: Threads upload images, read bug reports and analytics, and make game passes through GitHub Actions workflows on the Cat Cafe Open Cloud key
metadata:
  type: project
  modified: 2026-11-02T16:50:00.000Z
---

Built 2026-10-27 by Tools-Agent in PR #302 after UI-Engineer's button tile (UI_ButtonTiles.png, PR #287) waited on Studio's Asset Manager and QA could read bug reports only in Studio.

- **upload-image.yml**: actions_run_trigger run_workflow, workflow upload-image.yml, ref main, inputs {path, branch (optional, an unmerged branch holding the file), name, type Image|Decal}. Uploads as an Image asset owned by user 40908216 (Derek) and prints `rbxassetid://<id>` in the job log and summary. Image ids work directly in ImageLabel.Image. Each run makes a new asset, so upload once and commit the id. Moderation: blank until approved.
- **bug-reports.yml**: inputs {day YYYYMMDD (empty = today UTC), count, studio}. Lists BugReports_v1 keys `r_<day>_` (or `s_`) through Open Cloud data stores v2 and prints one line per report plus JSON. Read only. Reports hold friends' own words and names: quote only what a ticket needs.
- Both use `ROBLOX_PUBLISH_KEY`. First upload UI_ButtonTiles.png = rbxassetid://79710930693221 (10-27). bug-reports 404 "Data store not found" means no report saved yet (counts as 0 since #352).
- **Key permissions**: full since 11-02 16:33 (Derek), incl. datastores objects and legacy-universe:manage. Messaging publish works too (countdown answered 200 since v140).

- **Batches**: 26 shop icons 10-28 (ids in /mnt/project-files/Tools-Agent/icon-ids-2026-10-28.md). Since #694 one upload-image run takes many space-separated paths; a third dispatch cancels the pending one.

- Analytics (#588, fixed #819 and #825 11-02): analytics.yml (inputs days, funnel), beta Analytics Query API. FunnelName and CustomEventName are filter-only, so it reads each funnel and event alone (names from dimension-values), paced to 28 POSTs a minute; about 2 min a run. catch_attempt and bait_cycle count runs, not players; catch_attempt steps mixed before 11-03 (F93 renumber).
- Daily reads (PR #618, merged 11-01 23:07): analytics.yml (days 1 then 7) and bug-reports.yml (yesterday then today, MASK=1: name first letter, id last 3 digits, no JSON, since Actions logs on the public repo are public) run by schedule at 10:17 UTC. Find with list_workflow_runs event schedule. Proposed: BugReportService saves a TextService-filtered copy of the text before release (Gameplay-Engineer), then bug-reports.sh prints only that.
- Game passes (#663): game-passes.yml list, create (passes.json entries not yet made, off sale; prints Config lines) or set (id or name, "price=N forSale=true regional=false icon=path"). Made 11-02 12:00, off sale, default icon: 2x Money 2064604577, 3x Money 2064670602, 4x Money 2064357148, Long Nap 2064345084 (R$199; R$100 launch week, restore day 8). Passes cannot be deleted: only merged-code passes go in passes.json. Next: Grand Cafe R$799, Royal cat R$599, Grand cat R$999.

- Trading kill switch (#861, 11-02): flags.yml show | set trading true|false | set tradeMinTier 0-99 | clear key (writes "config" = unset). Data store CatCafe_Flags, servers read it every 60 s. First run 16:16 got 403 (no objects:read); Derek gave the key FULL perms 16:33 and flags show works since (both unset, trading on). Step 24 (#863) documents read, create and update.
- Store page text (#881, 11-02): store-page.yml show | set; set writes name and description from tools/opencloud/store-page.txt on main to the root place (Places PATCH). Set 19:11: "Catch a Cat Cafe", still PRIVATE.
**Why:** images (golden fish coin, potion icons, 36 surface styles) and alpha bug reports would otherwise each wait on Derek at a PC.
**How to apply:** use the workflows instead of asking Derek for Asset Manager uploads or Studio report reads, once the key edit is confirmed. See [[cat-cafe-merge-publish]], [[cat-cafe-alpha-build]].

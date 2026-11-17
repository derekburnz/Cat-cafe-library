---
name: cat-cafe-ui-state
description: Cat Cafe UI thread state as of 2026-11-02 03:45 UTC: UI folder, contract, recent merges, UI skills, merge method, tooling
metadata:
  type: project
  modified: 2026-11-01T22:53:24.951Z
---

UI-Engineer thread (cmsg_013qN89qm42ki2LesckytTSM6QXL8ExqqUuFhCdYaGLXJ4) owns `games/cat-cafe/src/client/UI/` (view only: `UI.init` / `UI.update` / `UI.events.*`, never fires remotes). Every API is in `docs/design/cat-cafe/ui-contract.md`.

Image ids: button tiles 79710930693221, fish coin 77287948377172, icon sheet 105899778786945 (IconArt, emoji fallback). Upload via upload-image.yml, never twice.

Merged 2026-11-01: #585 Modal tracks closing frame, #589 Spin Skip, #600 Index rework, #612 UI skills, #621 Feedback tile is the one Report a bug entry, #635 the UI gate (tools/cloudcheck/uigate.mjs).

UI skills (Derek picked "Skills and UI gate" 11-01): PR #612 adds `.claude/skills/roblox-gui` (TabooHarmony/roblox-brain ceee4aa), `roblox-ui-genre-studs` (JoCoding-Inc/roblox-skills 083d5df) and our own `ui-review` (Derek's UI rules, sizes at 1280x720/1366x768/844x390, anti-slop adapted from izzyfrm, MIT). UI gate #635 merged 2026-11-01 23:55; tools/cloudcheck/uigate.mjs builds the HUD and 18 windows (SCENES in uigate-scenes.luau) at 1280x720, 1366x768, phone 844x390 on ui-shim.luau (over world-shim) and fails new taps under 44 phone / 36 mouse, text under 9 px, off-screen, third font, errors; uigate-baseline.json held 203; after a fix run `node uigate.mjs --update-baseline` so it shrinks. Part of npm run check. QA-Planner told (their folder, Derek approved). #642 (11-02): shaking prize rows fixed in PrizeChips fitTo (measure only on chip change, ignore own-scale echo, 3% dead band); gate snaps text to whole px and has a gated jitter check; decisions.md Proposed: 36 px mouse floor awaiting Derek.

Merged 2026-11-02: #642, #652, #654, #658, #665, #666, #669, #677 and #682 (F93 net button, rescue bar, catch words), #678 door fronts, #684 Decor HUD picture (Icon_Decor 132974074427583). Open: #689 F94 UI (Fresh Catch tab, FreshCatchBoard chalkboard, UI.shopAlert, Shop alerts row gated on Settings.kinds.shopAlerts, dealer per night, money words, Market and dealer phone taps), in review 03:45. Only run StyLua on src from games/cat-cafe; never on tests or tools (it reformats them). Phone tap rule: windows render at 0.75 on the phone and a face is buttonDepth (5) shorter, so use Scale.tapHeight(h, Theme.sizes.buttonDepth) = 64 design px. Run the UI gate under `npx -y node@20` too (CI uses Node 20). Never force-push (auto mode refuses it): fix a pushed branch with a new commit.

Open UI queue (Derek's 10-28 batch, Set 4/5, Design-Agent F94/F95): [[cat-cafe-ui-queue]].

Merging (CLAUDE.md #344): after Review-Agent's review, if clean, merge_pull_request (MERGE) with the full 40-char expectedHeadSha (retry once on 405 "Base branch was modified"). Tell Tools-Agent each merge so it publishes. Stacked PRs wait for their base PR's owner to merge first. Deliverables: files in /mnt/project-files/UI-Engineer/ plus its README; artifacts allowed again since 2026-11-02 19:05 (Derek) but every important deliverable must also be a file there so it syncs to the library repo.

Tooling: StyLua column 100 on src only. Cloud test runner has no Instance.new, CFrame or fonts, so pure Components avoid CFrame, Theme and Format to be specced. Count "TypeError" lines from luau-lsp. New worktree needs `npm ci --no-bin-links` in tools/cloudcheck. See [[cloud-session-tooling-limits]], [[threads-merge-own-prs]], rules [[cat-cafe-ui-rules]].

**Why:** several threads edit the same game; the boundary and merge rules stop drift.
**How to apply:** UI changes stay in its folder; read the contract and ui-review skill first; check live PRs before trusting this.

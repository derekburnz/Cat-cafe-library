---
name: cat-cafe-repo-public
description: The GitHub repo derekburnz/Cat-Cafe went public on 2026-10-27 20:59 UTC so Actions minutes are free; the Roblox experience stays private
metadata:
  type: project
  modified: 2026-10-27T21:08:39.462Z
---

Derek made the repo public on 2026-10-27 at 20:59 UTC ("we make it public for now nobody will find the game before release anyways", 20:52) after the free private Actions minutes ran out at 20:15 and every job failed to start. Bug report text and friends' names may show in public job logs (Derek 20:53: "can show bug report I don't mind").

Before the flip Tools-Agent scanned all 1,356 commits on 281 branches: no keys or tokens, only noreply author emails, no private doc links; third-party skills are MIT with LICENSE files, all audio is our own synth. No workflow uses pull_request_target and fork PRs get no secrets. Threads cannot change repo settings themselves (no MCP tool for it), so visibility changes go through Derek: github.com/derekburnz/Cat-Cafe/settings > Danger Zone.

The check runs that failed to start were re-run at 21:00; automerge then worked through the queue (#307, #311 to #314, #317 to #319 merged by 21:08).

**Why:** anything committed is now world-readable, including history.
**How to apply:** never commit secrets, personal details of friends, or third-party files we may not redistribute; treat Actions logs as public. The Roblox experience is still private (separate decision). Related: [[cat-cafe-merge-publish]], [[cat-cafe-cloud-images-reports]].

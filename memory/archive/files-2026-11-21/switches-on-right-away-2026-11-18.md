---
name: switches-on-right-away-2026-11-18
description: Derek Nov 18 23:04 UTC standing rule, switches go on the same hour their PR publishes, no 2 h spacing, no next-day slots
metadata:
  type: feedback
  modified: 2026-11-18T23:06:09.829Z
---
Derek, Nov 18 2026 23:04 UTC (relayed by the coordinator): SWITCHES ON RIGHT AWAY, NO STAGGERING. A switch goes on the same hour its PR publishes. There is no 2 hour spacing between switches and nothing is pushed to the next day. This replaces the old "2 h from other switches" rule and every planned slot, including the ones in [[motion-fx-switch-slots-2026-11-19]].

**Why:** Derek saw switches waiting on staggered slots and wants changes live at once.

**How to apply:**
- Review-QA reviews fast so nothing waits on review. When a PR's OFF_BY_DEFAULT comment or PR body plans a delayed slot ("2 h from other switches", "at a clear minute", "on Nov 29"), flag it in the verdict and say it goes on the hour it publishes.
- Checks that must happen first (Sync's look, a restart publish for new saved ids) still count. Do them in that same hour; do not schedule a later slot for them.
- Every thread that turns switches on with flags.yml follows this.

Update Derek 2026-11-18 23:27 UTC (standing): "just finish all prs and issues and do one restart when I say so", "can push it silently for now". Publish silently, no restart or warned shutdown; one restart only on Derek's word (overrides restarts-on-time for now). Switches still go on as soon as their PR merges, one at a time. Library commit after 66d545b.

Update Derek 2026-11-18 23:48 UTC: "continue working through all issues and prs just publishing when done no need to wait (dont restart servers)". Publish each PR when done, never restart servers.

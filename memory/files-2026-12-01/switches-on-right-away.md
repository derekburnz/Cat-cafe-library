---
name: switches-on-right-away
description: Derek Nov 18 23:04 UTC standing rule: switch goes on the same hour its PR publishes, no 2 h spacing, no pushing to next day
metadata:
  type: feedback
---
Derek, Nov 18 23:04 UTC (after the blanket test checklist showed switches staggered through Thu Nov 19): SWITCHES ON RIGHT AWAY, NO STAGGERING. A switch goes on in the same hour its PR publishes. There is no 2 h spacing for Growth reads, and nothing gets pushed to the next day.

**Why:** Derek wants to test everything and did not want a day of staggered flips holding features back.

**How to apply:** once a switch PR is merged and published (and any Sync look it needs has passed), flip it via flags.yml at once, one run at a time. Growth reads use the real on minute, even when flips overlap. This replaces the old "clear minute, 2 h apart" habit in [[design-agent-2026-11-18-evening]] and [[gameplay-engineer-2026-11-18-evening]].

Derek Nov 18 23:27 UTC: "just finish all prs and issues and do one restart when I say so" / "can push it silently for now". Publish silently (no restart, no warned shutdown). Only one restart, when Derek says so. Switches still flip as soon as their PR merges, one run at a time. Note: code reaches a server only after it restarts, so a flipped switch is live only on new servers until Derek's restart.

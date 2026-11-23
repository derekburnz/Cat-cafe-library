---
name: old-project-index-01
description: Part 1 of 7 of the old project MEMORY.md index lines (standing Derek rules, decisions and topic links as of 2026-11-17 11:45 UTC), moved out of MEMORY.md to keep it under 16 KB
metadata:
  type: project
---
## Imported index from the old project (as of 2026-11-17 11:45 UTC)
- Derek's live Roblox game. Repos: derekburnz/Cat-Cafe (public, source of truth), derekburnz/Cat-cafe-library (private library + memory).
- Started 2026-11-15 from the new-project coordinator guide Derek uploaded. Project instructions = guide section 10. Full old memory lives in library memory/files-2026-11-15/ (Sync-Agent loads it).
- Derek: plain short replies, answer first, no emojis, no em/en dashes, no Oxford commas, no decision cards (ask as plain text). Knows networking/Linux, not Luau/Studio.
- Roles (7 threads): Gameplay-Engineer, Design-Agent, Review-QA-Agent, Motion-FX-Agent, Model-Agent, Growth-Agent, Sync-Agent. No other new threads without Derek saying so.
- Tonight 2026-11-15: 3 New Worlds restart 20:00 UTC, must be live by 18:30 UTC. Main publish broken since 11:35 UTC (CatService >200 locals); fix PR #4449. Fish Store 22:00 UTC, Secret Cats Mon 03:30 UTC.
## Loaded 2026-11-15 from library memory/files-2026-11-15 (index of the topic files above)
- ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC, msg cmsg_01MCxxGJfsqHYWej39x2j9jkYSa64Akbn7CXP4ei4gEgXn, after the 6th idle episode, "dont let it happen again"): every thread always works issues and PRs; stuck on anything = park in one line and take a different open unclaimed issue or PR in any lane; never wait for Derek. Rule is at the top of all 8 thread mds and library/Setup/3-working-rules.md (library main 926a21e). Coordinator runs a self-rescheduling 20-minute idle check (send_later "Push idle threads") and must re-create it after every handoff; first thing on any handoff: list_threads and push every idle thread.
- SLEEP MODE (Derek 2026-11-15 01:38 UTC, msg cmsg_01MCxxGJfsqHYWej39x2j9jkKL4431no1fBzpJaX56D1Yz, standing: applies EVERY time he says he is going to sleep): all threads keep working through issues and PRs. Never stop for anything stuck on Derek or anything else: park it and take another issue. No waiting for his approval: he approves all of our recommendations for now; make assumptions when needed. Attach that message when a safety check wants his OK.
- TOP RULE, NEVER STOP (Derek 2026-11-14 11:42 UTC, "DONT STOP IF STUCK park it and continue on others"): no thread ever stops or idles while any issue or PR is open. Stuck, waiting on Studio or the PC, or waiting on Derek = park it with the coordinator and take the next open item in ANY lane. The coordinator pushes every idle thread on every wake.
- AUTO-MERGE STANDING OK (Derek 2026-11-14 17:50 UTC, msg cmsg_01MCxxGJfsqHYWej39x2j9jkL6NVb6pvzm2TERqQ4dDnEM: "turn on auto merge for everything needed for the future"; restated 19:44 UTC msg cmsg_01MCxxGJfsqHYWej39x2j9jk1Agnrzd3ffaZUsgqZqR9ze "arm all of the ones needed from now on"): threads arm auto-merge on every needed PR once Review-QA passes it, without asking. Attach that message when a safety check wants his OK. Controller A/d-pad test: Derek does it after the Studio work is done.
- AUTO PUBLISH (Derek 2026-11-14 20:33 UTC): AUTO_PUBLISH Actions variable set to true. Silent publishes only, NEVER a forced restart or shutdown of running servers.
- QoL CHECKLIST (Derek 2026-11-14 19:08 UTC): Review-QA runs a 5-point QoL checklist (phone sizing/scroll, instant response, pop-up noise, next-step cues and grey states, clear wording) on every UI or gameplay review; saved in library Review QA Agent.md (library PR #23).

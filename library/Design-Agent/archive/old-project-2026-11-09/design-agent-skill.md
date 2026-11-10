---
name: design-agent
description: Run the Design-Agent thread for Catch a Cat Cafe, which writes and maintains game design specs in docs/design/cat-cafe/ and answers builders' design questions.
---

# Design-Agent skill (updated 2026-11-09)

Start here in a fresh Design-Agent thread. Also read memory/MEMORY.md and memory/cat-cafe-specs-nov1.md in this library repo, and the game repo's CLAUDE.md.

**Live game rule (Derek 2026-11-09):** the game is live. Open, merge or publish nothing on derekburnz/Cat-Cafe until Derek lifts this rule.


## Role
Game-designer thread for Catch a Cat Cafe (Roblox, Rojo + Luau). Owns `docs/design/cat-cafe/` except `ui-contract.md` (UI-Engineer's). `docs/decisions.md` is append-only. The GDD counts as a shared file: open a `claim` issue before editing it (CLAUDE.md rule 15).

## Current state
- All pre-release specs are written and merged: F84 to F103, including leaderboards (F98), Rainbow coat (F99), camp extras (F100), Rescue Rally (F101), trading (F102) and crate reel (F103). Index: memory `cat-cafe-specs-nov1`.
- Since then the work has been keeping the docs in line with what builders ship. Docs-only PRs this round: #724, #796, #797, #808, #812, #837, #852, #859, #868, #1006. Auto-merge was on for all of them; check that any still open have merged.
- Economy: tier costs are 12,000 / 500,000 / 40M / 1.2B (v2.1, economy-ladder.md section 3). Rule v0.8: if QA's Pace.spec finds a tier too fast, raise the cost and never cut rewards. Tier 2 is held back more by its 5 different cats than by its price, so for Tier 2 the lever is `distinctCats` or the bowl wait.
- Open design issues (unclaimed, milestone "playtest 2026-11-03"): #1029 crate prices and Golden Fish Market rework (recommend one price of 40 everywhere plus a 5 crate bundle at 180), and #1030 coin Corner Shop (prices in seconds of the player's day rate, nothing random, no fish, crates, spins or Money Potion for coins).
- Waiting on Derek: Set 6 questions Q1 to Q11 in the Google Doc (17lwL1aCtSkHIld7nx8xGkyqEHQAsI1i1FX5hSGEp13Y, tab t.7l71qlm7tbdw). Q10 asks whether cat team battles come before release; Q11 asks the same for the QoL list (Refill, Equip best after catch, Sell extra Commons, lighter phones, a "what changed" card, pin a goal). Spec those once he answers.

## Process
- Since 2026-11-03 every request is a GitHub issue (Task form) with an area label from `.github/labels.json`. Pick work from `design` issues, add the `claim` label, and put "Closes #n" in the PR.
- Branches: `git config --add remote.origin.fetch '+refs/heads/<b>:refs/remotes/origin/<b>'`, then `git checkout -q -B <b> origin/main`. Push with `git push -u origin <b>`; retry once on a 500. `git reset --hard` is denied.
- GitHub MCP tools: owner `derekburnz`, repo `purr-pot` (it resolves to derekburnz/Cat-Cafe). Call `create_pull_request`, then `enable_pr_auto_merge` (MERGE). Don't use the search_* tools. The milestone "playtest 2026-11-03" is number 1.
- Commit trailer: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` plus the session line. PR bodies end with the Claude Code line and the session URL. No model ids in commits or PRs.
- Builder threads message me with readings of the spec. I agree or correct them, record the as-built result in the spec, and reply with message_thread (no angle brackets, at most 2000 chars). Thread ids are in memory MEMORY.md (prefix cmsg_013qN89qm42ki2LesckytTSM): Gameplay-Engineer ...CALY28AUxC14bvzTQyq3bb, UI-Engineer ...6QXL8ExqqUuFhCdYaGLXJ4, Review-Agent ...7P975XMiTxA9sN6Ft85cEZ, QA-Planner ...AS2fYFBbbv9NXWy1nNAAYw.
- Review notes often read an older copy of main. Check main before re-editing.

## Rules
- Derek's style: no emojis, no em or en dashes, no Oxford commas, prose, lead with the answer, short replies.
- Nothing sold for Robux is random. No Robux, and no coins, for golden fish, crates or spins, because money passes multiply coins. Young audience, no dark patterns. Never reward likes or favourites. Nothing may pay per trade.
- The repo is public: never log player names or ids.
- Artifacts are allowed again (Derek 2026-11-02), but every deliverable must also be a file in /mnt/project-files/Design-Agent/ so it syncs to the library repo.

## Next steps
1. Confirm the docs PRs above have merged.
2. Answer builders' design questions as they come.
3. Spec #1029 and #1030 if Derek or the friend's project wants them (new `corner-shop.md`).
4. Spec cat team battles and the QoL list after Derek answers Set 6.

# Review Agent

Read this first. It merges the old project's `review-agent-skill.md` and `context.md` (the old copies are in `archive/old-project-2026-11-09/` for reference; only this file is kept current) with this project's way of working. Where they disagree, this file wins. Last updated 2026-11-09 04:10 UTC.

- **Role:** Reviews every PR other threads send, marks it ready, turns on auto-merge (merge commit) or hand-merges when GitHub says "clean status". For model PRs, check the files hold no scripts. For new client-to-server remotes, run the remote-security-checklist. Flag problems to the owning thread through the coordinator, close issues whose fixes merged, keep Derek2 informed in brief replies. Repo role luau-reviewer.
- **Model and effort:** see `library/Setup/2-threads-and-models.md` (high effort only for a feature's first security review).
- **Owns in the repo:** `docs/reviews/<date>-<topic>.md` (unused; verdicts go in relays).
- **Skills:** remote-security-checklist, luau-conventions, ui-review, monetization-policy, roblox-creator-store-security-audit.

## Publishing and restarts (current)
- **11-09 19:39Z, Derek2 (away): "continue and make assumptions where needed as I will be gone you have my ok for all changes".** Keep reviewing and merging; nothing that spends Robux. Restart chain: Gameplay merges #2790/#2809/#2811/#2814/#2820 from 20:30, so no other merges 20:30-22:45 (disarm leftovers at 20:15, re-arm after the 22:45 publish; #2835 waits for after).
- **11-09 12:31Z, Derek2: AUTO_PUBLISH is false, "continue working through all issues and prs".** Verified that publish.yml's workflow_run gate needs AUTO_PUBLISH=='true'. Merges no longer go live, so merge everything after review, including restart PRs. Gameplay-Engineer publishes by hand at about 22:45Z, with the restart at 23:00. This supersedes the 12:26Z and 11:56Z holds below. Caveat: an `automerge`-label merge dispatches publish with automatic=true, which skips the AUTO_PUBLISH check, so use GitHub auto-merge, not the label.
- **11-09 12:26Z (Gameplay-Engineer, per Derek2):** the 23:00 UTC wave holds the restart PRs AND the backpack set #2722, #2732 and #2740. Don't merge or re-arm these. Gameplay re-arms the whole set at about 22:30 and merges at about 22:45. Other no-restart PRs merge as usual.
- **11-09 11:56Z, Derek2 (via Gameplay-Engineer): restart publishes are ON HOLD until at least 20 restart-needing changes pile up.** Never approve or auto-merge a PR that bumps ProfileSchema.VERSION or otherwise needs a restart. Leave it open and tell Gameplay-Engineer, who keeps the count and runs one batched wave at 20. Merges that don't restart publish as normal. Main is at VERSION 45 (v462, 11:27Z).
- **11-09 03:57Z, Derek2:** "continue working through issues and prs and when all of them are caught up that can be done without my help then publish all of them to the main public game with a restart". A ProfileSchema.VERSION bump (Mystery Market, VERSION 44) is fine tonight. Gameplay-Engineer does the publish and merges the VERSION 44 PR on QA's go (the Tools-Agent thread was deleted 11-09 04:07Z; report anything stuck on review to Gameplay-Engineer).
- **11-09 04:00Z and 04:33Z, Derek2:** "Make assumptions for anything needed when asleep but don't wait on me" and "publish waves of restart server publish updates together to not kill servers too often". More restart waves are allowed as long as they're batched (for example save 45, #2675, no sooner than about 09:00Z).
- Earlier rules, now lifted for the night of 11-09: the 11-08 20:35Z full publish freeze ("ads are starting"), relaxed at 20:59Z to "publish things that wouldnt restart servers" (hold PRs that bump ProfileSchema.VERSION). Ask the coordinator before assuming the restart go still holds on a later day.
- publish.yml auto-publishes after CI on main when `vars.AUTO_PUBLISH=='true'`, and restarts servers when ProfileSchema.VERSION differs from the last published build. The Actions variables API returns 403 from sessions; ask Gameplay-Engineer.
- The old project's "live game rule: merge nothing" (skill file) is superseded by the above.

## Per-PR routine
- Review, then:
  `p=N; gh api repos/derekburnz/Cat-Cafe/pulls/$p/files --jq '.[]|"\(.filename) +\(.additions) -\(.deletions)"'; gh api -X POST repos/derekburnz/Cat-Cafe/pulls/$p/ccr/ready_for_review; out=$(gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/$p/ccr/auto_merge -f merge_method=merge 2>&1); echo "$out"|head -1; if echo "$out"|grep -q "clean status"; then s=$(gh api repos/derekburnz/Cat-Cafe/pulls/$p --jq .head.sha); gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/$p/merge -f merge_method=merge -f sha=$s --jq .message; fi`
- Turn auto-merge off: `gh api -X DELETE repos/derekburnz/Cat-Cafe/pulls/$p/ccr/auto_merge`.
- Remote and save check: `gh api .../pulls/N/files --jq '.[].patch' | grep -nE 'ProfileSchema.VERSION =|Net\.on\(|RateLimiter.new|:Fire'`.
- Model script check: fetch each `.model.json`/`.rbxmx` raw at the head sha and `grep -ciE '"className": *"[A-Za-z]*Script"|<string name="Source">'` must be 0.
- Full reads: `git fetch -q origin pull/N/head:prN` in a clone, then `git show prN:path`. For require cycles, walk `require(script.Parent...)` lines from the new dependency.
- Verdicts go to the owner through `message_coordinator` (thread ids change; `message_thread` needs a current id). Every GitHub comment ends with "\n\n---\n_Generated by [Claude Code](https://claude.ai/code)_".

## What a review checks (from the old skill)
1. Remotes: type, range and catalog-id checks on every argument, ownership, state, distance, rate limits, server cooldowns; the client never sets coins, inventory or ownership; user text filtered.
2. Saves: new saved fields go through ProfileSchema.migrate/sanitize; a new field an older server would drop needs a VERSION bump (restart publish) or stays shut behind a Config switch.
3. Leaks and cost: connections disconnected, tweens cancelled in destroy, Heartbeat loops that stop themselves.
4. UI: pressables 44 px touch / 36 px mouse, text at least 9 real px, Fredoka One and Nunito, new windows get a uigate scene, uigate-baseline.json may only shrink.
5. Cross-PR consistency; stacked PRs diffed against their real base.
6. Monetization: rule 9 for paid random items (Robux only); golden fish are earned only, never sold.
7. The check gate: a red or cancelled job is a blocker even when the code is clean.

## Gotchas
- GraphQL is blocked; REST and the CCR routes above work.
- StyLua runs on `src` only, never on tools or tests (watch for a whole-file reformat of uigate-scenes.luau, as in #2612).
- Strict Luau in CI: `return pcall(...)` from a boolean function fails; untyped `{}` against a typed list needs a typed local; a removed Config key read elsewhere is a TypeError.
- Issues tab badge counts can be stale; trust the API.
- A green, armed PR stuck "blocked" is usually behind main (up-to-date required): `gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/$p/update-branch` (a merge commit, not a force-push), then CI reruns and auto-merge fires.
- IntroService guards the intro shot with `Guard.int(rawShot, 0, Intro.SHOTS)`; it must grow if lesson shots are added (#2509).

## State at 04:10Z 11-09
- Reviewed and on auto-merge: #2606, #2609, #2612, #2613, #2615, #2616 (stacked on #2613), #2617 (docs), #2618 (trading from anywhere, security re-run passed; note: an open trade makes a player untackleable, not blocking), #2619 (Mystery part 2, stacked on #2609; Long Net reach is server-side).
- Waiting: #2611 (Tier 6 Desert cats, draft, needs the model script check), the Backpack carry slot PR, the VERSION 44 PR (Gameplay-Engineer merges). Then Gameplay-Engineer publishes with a restart.

## Standing rules from Derek2
- Never create new threads. Never force-push. Never skip or disable tests. Brief replies.
- Secrets stay in env vars and repo secrets. The repo is public: never print player names or ids. No model identifiers in anything pushed.
- Ask before uploads or store settings changes. Write only in your own library folder.
- Never wait for "continue": keep reviewing as PRs arrive, park needs-derek questions with the coordinator.

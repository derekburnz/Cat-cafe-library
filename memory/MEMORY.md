# Catch a Cat Cafe: memory index (rewritten 2026-11-11)

**Start with `../library/START-HERE-new-project.md` (the one handoff file), then these three, in order:**
1. [project-instructions](project-instructions.md): the standing rules (NEVER STOP RULE, TOP RULE, rules 1 to 29). Word for word the project instructions.
2. [project-memory](project-memory.md): Derek's preferences and the state of the game and threads at the last sync. Word for word the project memory.
3. [cat-cafe-standing-rules-2026-11-09](cat-cafe-standing-rules-2026-11-09.md): OWNER_KEY, ads, restart-publish rules, NEVER STOP quote.

Rule 29: whenever the project memory or instructions change, replace `project-memory.md` and `project-instructions.md` word for word.

**Restart rule (Derek, 2026-11-11):** on every server restart, record the live player count (CCU) just before the countdown starts and again 30 to 60 seconds after the servers are back, and report both numbers to the coordinator so we can see whether players leave. Live count: `https://games.roblox.com/v1/games?universeIds=10773193456` (field `playing`), or Creator Hub analytics. After every restart, run a 10-minute event (the `/event` command; see `docs/` and the event notes in `library/Growth-Agent/Research-Agent/event/`), and announce it in the restart warning banner beforehand so players stay (Derek, 2026-11-11).

## Other files (kept after the 2026-11-11 cleanup; older notes live in git history)
- [background-2026-10-to-11-09](background-2026-10-to-11-09.md): Old memory index of Derek's first project (Oct 26 to Nov 9): freezes, usage rules, launch plan, group and money facts. History; newer files win.
- [blender-skills-usage](blender-skills-usage.md): Derek wants all Blender work to use the EL4CTEO/blender-skills toolkit in .claude/skills; how cloud threads run it headless and what it found
- [cat-cafe-ads-and-key-stats](cat-cafe-ads-and-key-stats.md): Derek's "decent" Roblox ad benchmarks (CTR over 2.5%, cost per play under $0.008), ad budget and test plan, and the key stats targets from the Monetiz
- [cat-cafe-asset-pipeline](cat-cafe-asset-pipeline.md): How cat cafe 3D assets are made (Blender Python, bpy pip module in cloud threads), Part-built Roblox models, conventions, and asset progress (updated 
- [cat-cafe-audio-quiet](cat-cafe-audio-quiet.md): Derek's 2026-11-03 sound feedback (music too repetitive, cafe too noisy, dings too loud) and what Sound-Agent changed; GitHub issues #978 #980 #981 #9
- [cat-cafe-audio-reuse](cat-cafe-audio-reuse.md): Cat Cafe sounds that reuse already uploaded files until the audio quota resets 2026-11-25, and the remote listener-order rule for Audio
- [cat-cafe-audio-upload](cat-cafe-audio-upload.md): How Cat Cafe audio gets uploaded: GitHub Actions upload-audio.yml with the repo key (default since 2026-10-27 23:00), laptop SecretStore fallback, and
- [cat-cafe-bug-reports](cat-cafe-bug-reports.md): How friends-alpha testers report bugs in Cat Cafe (tester note, Settings Report a bug, DataStore BugReports_v1 r_/s_ keys, how to read reports, QA che
- [cat-cafe-cloud-images-reports](cat-cafe-cloud-images-reports.md): Threads upload images, read bug reports and analytics, and make game passes through GitHub Actions workflows on the Cat Cafe Open Cloud key
- [cat-cafe-collab](cat-cafe-collab.md): How this project shares Cat Cafe with Derek's project: repos, branches, claim board, upload requests, daily library sync, what stays with Derek
- [cat-cafe-friend-collab](cat-cafe-friend-collab.md): How the friend works on Cat Cafe alongside Derek: research, the private library repo derekburnz/Cat-cafe-library, the two-way sync and the collaborato
- [cat-cafe-icon-ids-f97](cat-cafe-icon-ids-f97.md): Roblox asset ids for the F93 net and F97 shop pictures uploaded 2026-11-02 (gold fish, seven foods, perks, coins, spin, nets)
- [cat-cafe-luau-lsp-table-literals](cat-cafe-luau-lsp-table-literals.md): CI's luau-lsp rejects table literals that mix a singleton-union value (Rarity, SourceId) with plain strings; cloudcheck's analyzer misses it
- [cat-cafe-merge-publish](cat-cafe-merge-publish.md): The automerge label and the Open Cloud publish workflow on derekburnz/Cat-Cafe (2026-10-27): how threads use them, what Derek must set once, ids, and 
- [cat-cafe-name](cat-cafe-name.md): FINAL NAME "Catch a Cat Cafe" (Derek 2026-11-02 18:42, no hyphens); history from Purr Pot and the "Cat Cafe" placeholder, and the code names that stay
- [cat-cafe-native-automerge](cat-cafe-native-automerge.md): Since 2026-10-27 22:02 threads turn on GitHub's own auto-merge (merge commit) for reviewed PRs on derekburnz/Cat-Cafe; the automerge label is the fall
- [cat-cafe-render-feedback](cat-cafe-render-feedback.md): Derek's standing rules for draft renders and concept sheets (no placeholder Roblox characters; Neighbourhood bigger)
- [cat-cafe-repo-public](cat-cafe-repo-public.md): The GitHub repo derekburnz/Cat-Cafe went public on 2026-10-27 20:59 UTC so Actions minutes are free; the Roblox experience stays private
- [cat-cafe-scaffold](cat-cafe-scaffold.md): Cat Cafe GitHub repo, how threads contribute (branch from main + PR, CI gate), folder ownership per role, and the setup decisions of 2026-10-25/26
- [cat-cafe-standing-rules-2026-11-09](cat-cafe-standing-rules-2026-11-09.md): Derek's standing rules set 2026-11-09 (NEVER STOP rule, OWNER_KEY use, restart publish threshold, ads, ad images, model format check, issues first, Wh
- [cat-cafe-ui-rules](cat-cafe-ui-rules.md): Derek's standing Cat Cafe UI rules from his 2026-10-27 live playtest (no button ears, only X closes, hide locked areas, calm menus, separate Cats and 
- [claude-usage-visibility](claude-usage-visibility.md): How threads can (and can't) read Derek's weekly Claude usage for the 95% re-sync rule: get_session warning flag, PC-side exact % options (2026-11-02)
- [cloud-luau-testing](cloud-luau-testing.md): How Luau unit tests and a strict type check run in cloud threads for the cat cafe (no Studio, GitHub downloads blocked), and where the harness lives
- [cloud-session-tooling-limits](cloud-session-tooling-limits.md): How to get the Luau toolchain (rojo, luau-lsp, selene, stylua) running in these cloud threads, and what still cannot run (selene's Roblox API dump)
- [project-file-folders](project-file-folders.md): Layout and rules of the /mnt/project-files library: one folder per thread named after the thread, root README, no repo copies (cleaned 2026-10-27)
- [project-instructions](project-instructions.md)
- [project-memory](project-memory.md)
- [roblox-video-upload](roblox-video-upload.md): Roblox experience video upload rules: one video slot, 3 uploads per month, refreshing mid-upload burns one
- [threads-merge-own-prs](threads-merge-own-prs.md): Derek lets every project thread merge its own pull requests on derekburnz/purr-pot without asking him (2026-10-26 16:53 UTC)

Old index with the first project's freezes, usage rules and launch plan: [background-2026-10-to-11-09](background-2026-10-to-11-09.md). Everything deleted on 2026-11-11 (feature and hook notes, queues, builds) is in git history of this repo and in the game repo's `docs/`.

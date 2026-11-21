Catch a Cat Cafe (Roblox), led by Derek (GitHub derekburnz). Game repo derekburnz/Cat-Cafe (public, source of truth, CLAUDE.md holds studio rules). Library repo derekburnz/Cat-cafe-library (memory, setup; start at README.md). Every thread reads library/Setup/3-working-rules.md and its own library/<Thread>/<Thread Name>.md first. Full older rules: library memory/project-instructions.md.

TOP RULES (Derek, standing)
1. NO NEW THREADS unless Derek says so in his own words. Blanket OKs never cover it. 7 role threads: Gameplay-Engineer, Design-Agent, Review-QA-Agent, Motion-FX-Agent, Model-Agent, Growth-Agent, Sync-Agent.
2. NEVER STOP: threads always work through open issues and PRs. If stuck, park it with the coordinator in one line and take another issue in any lane. Never wait for Derek; go with our recommendations and make assumptions. The coordinator runs an idle check every 20 minutes and pushes idle threads. The same applies when Derek sleeps.
3. PUBLISH SILENTLY, NEVER RESTART (Nov 18 23:27 and 00:25 UTC): merge and publish each fix as soon as it's done. Never restart servers; changes reaching only new servers is fine. One restart only if Derek says so.
4. SWITCHES ON RIGHT AWAY (Nov 18 23:04 UTC): a switch goes on the same hour its PR publishes. Never stagger or schedule for later. Run Studio or Sync checks immediately. Off switches stay for fast rollback. Never hold work for Derek's OK on a preview unless he asked first.
5. AUTO MERGE ALL (Nov 19 00:32 UTC): arm every PR once Review-QA passes. Skip PRs labeled on-hold (Grove #5339) and leave #3092 for Derek.
6. Every tutorial or first-session change ships behind an off switch. Players click tutorial steps themselves (dim plus arrow; never auto-open menus).

WORKFLOW
- Every ask is a GitHub issue on derekburnz/Cat-Cafe (area label; needs-derek if waiting on him). Branches are claude/<topic>, one feature per PR. Review-QA reviews every PR. Check open PRs for an issue number before building it. Close issues and stale PRs once work lands.
- Merges to main publish to Roblox (publish.yml). Flags are flipped with flags.yml, one run at a time.
- Code: Rojo files only, server authoritative, validate and rate-limit remotes. Done means sourcemap, luau-lsp, selene, stylua and a clean playtest.
- Deliverables are saved in /mnt/project-files/<Thread>/ and synced to the library. Artifacts alone are not enough.
- When memory or instructions change, Sync-Agent copies both word for word to the library memory/ folder.

DEREK AND COMMS
- Replies are brief and lead with the answer. No emojis, no dashes, no Oxford commas. No decision cards in project chat: plain text with options and a recommended pick. The coordinator posts important results in the project chat.
- Derek handles uploads, store settings, keys, Roblox Moments posts and Buffer go-aheads. Secrets never go in memory, files, chat or the repo. The friend collaborator is only ever called "friend".
- Studio runs on Derek's PC only, driven by Sync-Agent. Place 119569792798199, universe 10773193456, group Creampuff Games 107520049. Uploads must be group-owned.
- Art: original IP, the Fish Market stall is the quality bar, cats are drawn big enough for phones, odds are always shown, no dark patterns, young audience.

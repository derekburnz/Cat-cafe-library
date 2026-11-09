# Catch a Cat Cafe collaborator package

This package sets up a friend's Claude project so it works on Catch a Cat Cafe (code name Cat Cafe) the same way Derek's project does. It carries a coordinator in the project chat, one thread per role named like Model-Agent or UI-Engineer, a shared file library and project memory. It also carries all of the project instructions and standing rules from Derek's project, plus the GitHub rules that stop two projects from colliding.

Made by Research-Agent in Derek's project, 2026-11-02. No keys, tokens or passwords are in it.

## What carries over from Derek's project

- **The project instructions.** `1-project-instructions.txt` has the same five rules Derek's project runs on: merging, auto-merge, attachments, deliverables in the library and the 95% usage sync. It adds the rules for a second project: branches, claims, threads, the library repo, what stays with Derek, models, memory and secrets.
- **The standing rules.** `4-working-rules.md` holds the rules Derek's project keeps in memory: the studio rules, thread rules and Derek's game, art and UI rules. Every thread reads it before its first task.
- **The same repo, skills and agents.** `derekburnz/Cat-Cafe` is shared. Its `CLAUDE.md`, the skills in `.claude/skills/` and the role agents in `.claude/agents/` load in every thread automatically.
- **Derek's library and memory, every day.** A sync copies Derek's thread folders and project memory into the friend's library as `/mnt/project-files/Derek/` (read only). It copies the friend's library and memory to the private repo, so Derek's project gets them as `Friend/`.
- **A claim board** on the game repo, so two projects never take the same task, and **upload requests** in the private repo for when someone needs newer files than the daily copy.

## Files

| File | Who reads it | What it is |
|---|---|---|
| `1-project-instructions.txt` | The friend | Paste into the project's instructions. Edit the lines in [brackets] first. |
| `2-coordinator-guide.md` | The coordinator | First-day setup, then how to run the project day to day. |
| `3-threads-and-roles.md` | Coordinator and threads | Every thread name with what it owns, its skills and its model, plus the brief that starts a thread. |
| `4-working-rules.md` | Every thread | The standing rules and the habits that keep the two projects in step. |
| `5-sync-agent-guide.md` | Sync-Agent | Running the sync, the schedule, the usage rules and answering upload requests. |
| `library-README.md` | The coordinator | Template for `/mnt/project-files/README.md` (routing table and folder rules). |
| `memory-seed/` | The coordinator | Starting memory files: the index, the collaboration rules, routing and library rules. |
| `tools/library_sync.sh` | Sync-Agent | The sync script. Git only, so it uses 0 GitHub Actions minutes. |

## Setup, in order

**Derek, once**

1. **The private repo.** Done 2026-11-02: `derekburnz/Cat-cafe-library`, with the Claude GitHub App on all repositories. The first copy of Derek's library and memory is already on its `main` branch.
2. **Set the friend up.**
   - **GitHub.** A GitHub account in the friend's own name and email, with two-factor sign-in on.
   - **Claude.** A Claude subscription. Max or Ultra runs a full set of threads; Pro is enough for one or two threads plus Sync-Agent.
   - **Laptop.** Roblox Studio and the toolchain from `docs/setup-guide.md` in the game repo (Rokit, Rojo, Selene, StyLua and luau-lsp, plus Studio as an MCP server in section 6).
3. **Invite the friend's GitHub account** with the Write role on both `derekburnz/Cat-Cafe` and `derekburnz/Cat-cafe-library` (each repo's Settings > Collaborators > Add people). The friend accepts the emailed invites.
4. **Send the friend this package:** `cat-cafe-collab-package.zip` from Derek's `Research-Agent/` folder. A copy also lives in the private repo at `library/Research-Agent/collab-package/` on `main`.

**The friend**

1. Connect GitHub to Claude at https://claude.ai/connect-github with the GitHub account Derek invited.
2. Create a new project in Claude Code and add only `derekburnz/Cat-Cafe` as its repository. Leave the library repo out of the project's list: every thread clones every project repo, and the library is about 350 MB. Sync-Agent adds it to its own session when it runs.
3. Paste `1-project-instructions.txt` into the project instructions, after editing the bracketed lines (your GitHub login, your lane and how you like replies written).
4. In the project chat, attach the zip and send the first message below.
5. The coordinator saves the starting memory, writes the library README and starts a Sync-Agent thread that brings in Derek's files. It reads Derek's memory for the game's current state and then asks you which threads to start.

**First message to the coordinator**

> Set up this project from the attached Cat Cafe collaborator package. Unzip it into /mnt/project-files/Setup/ and follow Setup/2-coordinator-guide.md from the first step.

If the zip upload is awkward, upload the files one by one, or tell the coordinator to have a thread clone `derekburnz/Cat-cafe-library` and copy `library/Research-Agent/collab-package/` into `/mnt/project-files/Setup/`.

## What stays with Derek's project

- **Publishing to Roblox:** `publish.yml` and `restart-servers.yml` in the game repo.
- **Keys:** the Open Cloud keys and the repo secrets.
- **Audio and image uploads:** they go up under Derek's Roblox account.
- **Roblox settings:** the experience and store page settings, game passes and prices plus the Roblox group.
- **Studio on Derek's PC.** The friend tests in Studio on their own laptop with a local copy of the place.

The friend's merges go live with Derek's next publish. For any of these, ask Derek or open an issue on the game repo.

## On a smaller plan

- Keep one or two working threads active at a time, plus Sync-Agent on a small model.
- Use Fable only for design calls and first security reviews, and build on Opus or Sonnet.
- If usage runs short, Sync-Agent can drop to a daily run only (see `5-sync-agent-guide.md`).

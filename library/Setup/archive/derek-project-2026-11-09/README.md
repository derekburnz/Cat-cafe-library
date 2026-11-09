# Setup: build Derek's Cat Cafe project from this library

Start here. Everything a new Claude project needs is in this repo (derekburnz/Cat-cafe-library, branch main): library/ holds one folder per thread, memory/ holds the project memory.

1. Read library/Coordinator/coordinator.md. It is the coordinator's skill file (role, rules, current state, open asks, key ids).
2. Create the Claude project and paste library/Setup/1-project-instructions.txt as its instructions. Compare with the old project's settings if still available; the file was rebuilt from the standing rules and may miss wording Derek added in the settings.
3. Add these repositories to the project: derekburnz/Cat-Cafe only. Do NOT add Cat-cafe-library (350 MB clone per thread). Only Sync-Agent attaches it, to its own session, with add_repo.
4. Copy library/ to /mnt/project-files/ (every folder, including Setup/ and Coordinator/). Copy every file in memory/ into project memory (start from Setup/memory-seed-MEMORY.md, which is the MEMORY.md index). Memory files may contain only facts, never secrets.
5. Set the default model to Opus 5.5 medium. Thread models are in library/Setup/2-threads-and-models.md.
6. Start Sync-Agent first (Sonnet 5.5) with the brief in 2-threads-and-models.md and the guide library/Setup/4-sync-agent-guide.md. Its command is: bash /mnt/project-files/Setup/library_sync.sh derekburnz/Cat-cafe-library main friend:Friend (the script in Research-Agent/collab-package/tools/ is the same file). It now adds commits with a plain push and never force-pushes. Its 3-hourly trigger "Sync check" (cron 38 */3 * * *) must be created again with create_trigger in the new session, and the old trigger trig_01F49FbVQELiM7nttGWtVQk8 deleted.
7. Ask Derek which threads to start. Do not start any thread without asking. Start each with the brief in 2-threads-and-models.md and its skill file. Each thread reads library/Setup/3-working-rules.md first.
8. The game is live (11-09): no PRs, merges or publishes on derekburnz/Cat-Cafe until Derek lifts the freeze. Issues are fine. Ask Derek before lifting anything.
9. Report to Derek in one message: what is set up and what waits on him (open asks are listed in coordinator.md).

## Contents

- 1-project-instructions.txt: the project instructions.
- 2-threads-and-models.md: every thread with model, effort, skill file and owned folders.
- 3-working-rules.md: standing rules for all threads.
- 4-sync-agent-guide.md: how the library sync and upload requests work.
- library_sync.sh: the add-only sync script.
- memory-seed-MEMORY.md: the memory index. The full memory is in memory/ in this repo.

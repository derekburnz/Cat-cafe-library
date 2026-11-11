# Claude mods for the Roblox Dev project

Research-Agent, 2026-11-01. Answers Derek's 10-29 question: can Claude projects use mods, and which ones would help him watch the threads without opening each one or raising usage.

## Short answer

Not in a way that helps. A project can load a mod (Project settings > Plugins puts a plugin into every new cloud thread), and its code does run there. But per Claude Code's own docs, nothing a mod draws appears in a cloud session: no panes, no bands above the prompt, no buttons. Every one of the nine mods on the list is mostly a drawing, so in project threads they would either do nothing visible or, in one case, could stall a thread. None of them can see other threads anyway. Each mod works inside one Claude Code session and shows only that session's own work.

The view Derek is after already exists and costs nothing: the project's **Overview** pane plus desktop notifications (details below). Mods only make sense on his own PC, in the Claude Code terminal or the Code tab of the desktop app, and none of the nine is needed for this project there either.

## Why mods don't reach project threads

- Where mods draw: the terminal, the desktop app's Code tab and the VS Code extension. For a cloud session the docs' table says hooks run "Yes, for a plugin that reaches the cloud session" and what the mod draws appears "No". Project threads are cloud sessions. ([Mods overview, "Where mods run"](https://code.claude.com/docs/en/plugins/mods))
- How a plugin gets into a thread: only through Project settings > Plugins. Plugins listed in the repo's `.claude/settings.json` don't load in cloud threads, and neither do repo hooks, repo skills or `.mcp.json`. ([Projects, "What threads pick up from your repositories"](https://code.claude.com/docs/en/claude-projects))
- A thread that runs on Derek's PC through Remote Control uses what is installed on the PC, so a local mod would load there, but it draws in the terminal on the PC, not in the project.
- I did not test a mod in this thread, because writing one makes the app ask Derek to turn mods on, and the docs already answer the question. If he ever wants proof, a ten-line test mod settles it in one turn.

## The nine mods

| Mod | What it is | In project threads | On Derek's PC | Usage cost | Verdict |
|---|---|---|---|---|---|
| Savvy Progress (JohnnyVizz/claude-kit) | Progress bar above the prompt and a live pane of the current session's subagents with model, context and estimated cost | Draws nothing | Works, but only for subagents inside one local session | None stated | Skip. Several unrelated mods share the name, so the wrong one is easy to install |
| Claude Skins (hellosverre/claude-skins) | 16 visual themes, restyled tool rows and diff cards, a band with context and plan-limit rings | Draws nothing | Works (terminal, Code tab) | About 130 tokens of instructions per session when charts are on (`/skin hints off` removes it); optional `design` tool spends normal model usage | Skip. Cosmetic. 63 stars and its catalog security scan was still queued |
| You Should Know (built into Claude Code, off by default) | A side agent rereads the conversation from time to time and posts a "heads up" note above the prompt | Draws nothing | Works | High. Each check bills several thousand tokens of instructions plus the reply, on top of the cached conversation | Skip. Usage heavy, which rules it out by Derek's own test |
| Filetree (data-goblin/claude-code-filetree) | IDE-style file tree in the right sidebar, marks what Claude read, wrote and committed, file previews | Draws nothing | Works (Claude Code 2.1.306+, fullscreen terminal at least 110 columns, or the Code tab) | None stated | Skip. PR diffs on GitHub already show what each thread changed |
| Cache Tax (karanb192/cache-tax) | Stops a "cold" send once and shows what re-reading the cache will cost; can keep the one-hour cache warm with keep-alive sends | Draws nothing; keep-alive sends would still spend | Works | Keep-alive sends count against usage; reviewers found it can erase the savings for idle or bursty work | Skip. Its one useful idea is a habit, listed under usage below. Its release notes still ask for an early-access switch that Claude Code now ignores |
| Blast Radius (Anthropic sample) | Holds risky shell commands such as `rm -rf` or a force push and shows Proceed and Cancel buttons | Risky: the buttons can't appear in a cloud thread, so a held command has no visible way forward | Works | None | Skip. Main branch protection and the CI gate already guard the repo, and it only reads command text, so wrappers slip past it |
| Reflect (BayramAnnakov/claude-reflect) | Not really a mod: a skill plus settings hooks that queue "no, do X" corrections into a file and write them to CLAUDE.md on `/reflect` | Its queue lives in the thread's throwaway container and is lost when the thread ends | Works | Small (a `/reflect` run is a normal turn) | Skip. Project memory and docs/decisions.md already capture corrections across threads |
| Terminal Browser (zenbu-labs/terminal-browser) | A web browser pane inside the Claude Code terminal | Draws nothing | Needs a Homebrew binary and a terminal with kitty graphics, which a normal Windows setup doesn't have | None | Skip. Threads already put previews and screenshots in the Library |
| Replay Theater (Anthropic sample) | `/replay` steps through the file edits of the last turn | Draws nothing | Works | None | Skip. Shows edit requests, not confirmed results, and GitHub PR diffs cover this |

## Other mods I looked at

The community list at [awesome-claude-code-mods](https://github.com/whyashthakker/awesome-claude-code-mods) (100+ mods) has usage meters (Quota Watch, Desktop Usage Strip, Desktop Quota Clock, cctop) and subagent boards (Agent Board, Desktop Agent Desk, Flightdeck). All of them watch the single session they run in, and none reaches cloud sessions or project threads. I found no mod anywhere that monitors several sessions or a project's threads from one place. Anthropic's own samples (token-weather, blast-radius, replay-theater) are the same: one session, terminal or desktop only.

## What does the job today, at no extra usage

1. **Overview pane** (button in the project header, shows a dot when a thread needs Derek). Its Threads tab groups every thread as Ready for review, Waiting on you, Working, Landing, Idle or Resolved. Other tabs: Library (all thread files), Pull requests (every PR threads opened), Scheduled tasks. Clicking a row opens that thread's transcript inside the pane, so he can read or answer it without leaving the project chat.
2. **Desktop notifications** in the Claude desktop app when the coordinator posts, a thread errors or a thread needs input. Optionally also each time a thread finishes a turn: project sidebar menu > Notifications. The browser has no notifications, only the dot on Overview.
3. **Mobile app**: projects work there too, so the Overview check can happen from the phone.
4. **Thread checklists**: each thread keeps a live checklist of its steps, visible when its card or row is opened.
5. **Project settings > Usage**: token use by thread and by model, and how much the project chat used. This is the place to spot which thread is eating the plan.

Asking the coordinator for "a status update on every thread" also works, but it is the one option here that spends tokens, so it suits a weekly catch-up rather than a habit.

## Usage habits worth more than any mod

From the Projects docs, "Usage and cost":

- A thread idle for more than an hour re-reads its whole conversation the next time anything reaches it, because the cache lasts an hour. This project's long-lived threads (Model-Agent, Gameplay-Engineer and the rest) are large, so each small follow-up sent to one after a quiet hour costs a full re-read. For a new piece of work, a fresh thread can be cheaper than reviving a big old one.
- An idle thread costs nothing, except a thread watching a pull request: it wakes and spends on every CI result and review comment. Threads should drop the watch once their PR merges.
- The coordinator can answer small questions itself instead of starting a thread, and chores can run on a smaller model (CLAUDE.md rule 11 already says Sonnet or Haiku for chores).

## Sources

- [Mods overview (Claude Code docs)](https://code.claude.com/docs/en/plugins/mods)
- [Let Claude coordinate ongoing work with Projects](https://code.claude.com/docs/en/claude-projects)
- [Configure cloud environments, "What carries over from your setup"](https://code.claude.com/docs/en/cloud-environments)
- [Interactive mode, "You should know" suggestions and their cost](https://code.claude.com/docs/en/interactive-mode)
- [JohnnyVizz/claude-kit savvy-progress](https://github.com/JohnnyVizz/claude-kit/tree/main/plugins/savvy-progress)
- [hellosverre/claude-skins](https://github.com/hellosverre/claude-skins)
- [data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree)
- [karanb192/cache-tax releases](https://github.com/karanb192/cache-tax/releases) and [MindStudio's review of it](https://www.mindstudio.ai/blog/claude-code-cache-tax-cost)
- [BayramAnnakov/claude-reflect](https://www.sourcepulse.org/projects/22176241)
- [zenbu-labs terminal-browser listing](https://mods.aidojo.si/mods/zenbu-labs--terminal-browser--terminal-browser/)
- [Anthropic sample mods (claude-code-playground)](https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods)
- [awesome-claude-code-mods](https://github.com/whyashthakker/awesome-claude-code-mods)
- [The AI Fire roundup the nine names came from](https://www.aifire.co/p/9-claude-code-mods-to-save-tokens-work-10x-faster) (mostly paywalled; names and one-line purposes only)

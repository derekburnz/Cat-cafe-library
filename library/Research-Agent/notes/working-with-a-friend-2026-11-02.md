# Working on Cat Cafe with a friend

Research-Agent, 2026-11-02. Answers Derek's 11-02 question: how can a friend (or anyone who joins) help on Cat Cafe, ideally with the same Claude context, without the two of you tripping over each other, and is a tiny studio with a domain, email and the Claude Team plan worth it.

US prices before tax, from the pages linked at the bottom. Canadian billing will differ.

## Short answer

**Nobody else can join this Claude project, and the Team plan won't fix that.** Anthropic's docs say a project belongs to one user and can't be shared, and that projects "aren't offered on Team or Enterprise plans yet". The "shared projects" on the Team plan are the older claude.ai chat projects: a set of instructions and files that teammates can chat against. They are not this coordinator and thread setup. Moving to Team today would lose the setup that runs Cat Cafe.

**The repo is the shared brain.** Every Claude session, in any plan or on any PC, reads `CLAUDE.md`, `docs/plan.md`, the GDD and `docs/decisions.md` from GitHub. Your branch, pull request and CI gate is already the system that lets two people work at once. What a friend needs is a lane of their own, a way to claim work, and their own Claude plan if they want to drive work themselves.

**Recommendation:** start with option A (the friend feeds ideas and playtests into this project, $0). Move to option B (the friend gets Claude Pro at $20 a month and works their own lane in the same repo) once they want to build. Skip the Team plan for now and look again when Projects reach Team plans. The domain is about $11 a year and is worth buying once you want a studio name, a support email and a Roblox group, but it isn't needed for B.

## What Claude can and can't share today

| Thing | Shareable with a friend? | Notes |
|---|---|---|
| This project (coordinator, threads, Overview) | No | "A project belongs to one user. You can't share a project or its threads with another user." Not on Team or Enterprise yet |
| Project memory and project instructions | No, but copyable | The friend's own Claude would need its own copy. Keep shared facts in the repo instead (see below) |
| `/mnt/project-files` library | No | Files the friend needs go in the repo, or in a Google Drive folder shared with them |
| The GitHub repo | Yes | Add the friend as a collaborator. Their Claude reads the same CLAUDE.md and docs |
| Team plan "shared projects" | Only on Team, and they're chat projects | Instructions plus knowledge files, shared by email. Chats stay private. No repo threads |
| Claude Tag (Claude in Slack) | Team and Enterprise only | Several people give one Claude work in a Slack channel and see each other's asks. It is the closest thing to "both of us in one project", but it means Team plus Slack |

## Three ways for a friend to help

### A. The friend feeds this project, with no Claude of their own

The friend writes ideas and answers in the Google Doc (which the coordinator already reads), sends in-game bug reports (the bug-reports workflow already collects them), playtests and joins the voting rounds. You pass anything bigger to the coordinator.

- Cost: $0. It doesn't touch your usage beyond what you'd spend on the work anyway.
- Conflicts: none, because only your threads touch the repo.
- Limit: The friend can't start work themselves, and everything goes through you.

### B. The friend has their own Claude and a lane in the same repo (recommended once they want to build)

The friend gets Claude Pro and either Claude Code on their PC (simplest; it also loads the repo's `.claude/skills/`, which cloud project threads don't) or their own Claude project pointed at the same repo. You add them as a collaborator on `derekburnz/Cat-Cafe`. Their Claude follows the same CLAUDE.md rules, the same gate and the same auto-merge.

- Cost: Pro is $20 a month ($17 a month billed yearly). Their usage is on their plan, so it doesn't eat yours. Your threads still spend your usage when they review or build on the friend's PRs.
- Conflicts: low if the lane rules below are kept.
- Limit: their Claude doesn't see this project's memory. Projects are also still rolling out, so their account may not have Projects yet, but Claude Code on a PC works today.

### C. A small studio on the Claude Team plan (not now)

| Point | What the docs say |
|---|---|
| Sign-up | Needs a business email: "Public domains like @gmail.com ... aren't allowed" for the account creator. Admins can then allow Gmail for other members, so one domain address (yours) is enough |
| Seats | Minimum two members, up to 150 |
| Standard seat | $25 a month ($20 yearly), 1.25x Pro per session plus a weekly cap. Includes Claude Code |
| Premium seat | $125 a month ($100 yearly), 6.25x Pro per session plus a weekly cap |
| Usage | Per member, not pooled. Prepaid credits can top up |
| Projects (this setup) | Not offered on Team yet |
| Upgrading your own account | Converting your current account in place moves its content into the organization, and "content moved into an organization can't be moved back". Choosing "Keep your personal account separate" leaves it untouched |

On value for money, a Premium seat at $125 for 6.25x Pro and Max at $100 for 5x come out the same per dollar on monthly billing (and the $200 Ultra tier, at 10x weekly with no 5-hour limit, is the same rate again). Yearly Team billing gives about 25% more usage per dollar but locks you in for a year. So Team buys admin controls, central billing and Claude Tag, not extra usage, and today it costs you Projects. If you try it later, keep your personal account separate so this project survives.

## Monthly cost side by side

| Setup | Derek | Friend | Total a month | Keeps this project |
|---|---|---|---|---|
| Today | Max $100 (or $200 tier) | none | $100 | Yes |
| A. Friend feeds this project | Max $100 | $0 | $100 | Yes |
| B. Friend on Pro | Max $100 | Pro $20 | $120 | Yes |
| B, friend building heavily | Max $100 | Max $100 | $200 | Yes |
| C. Team, you Premium, friend Standard | $125 | $25 | $150 ($120 yearly) plus about $1 for the domain | No, not until Team gets Projects |
| C. Team, both Premium | $125 | $125 | $250 ($200 yearly) plus the domain | No |

## Working at the same time without collisions

Most of this already exists. These are the few additions that make two people safe:

1. **One lane each.** CLAUDE.md already gives every folder an owner. Give the friend whole roles or features, not shared files. Good lanes for a newcomer: the game-designer side for areas and ideas they care about, Studio building and playtesting, or one self-contained feature such as a new catching area. The worst lane is server gameplay code (`Config`, remotes, saves), because this project's threads touch it every day.
2. **Claim work before starting.** Use GitHub Issues as the shared board: one issue per feature, assigned to whoever is doing it. Add one line to this project's instructions so the coordinator checks the friend's open issues before starting work in that area. This replaces the shared project chat you don't have.
3. **Branches and PRs as now.** The friend uses a `friend/<feature>` branch prefix (or their own name), small PRs and the same gate. The existing rule that a PR merges only on a head that includes the latest main stops a stale branch from breaking main. You or Review-Agent review the friend's PRs. Rule 4 (no agent signs off its own work) covers people too.
4. **Shared state lives in the repo, not in memory.** Keep `docs/decisions.md` (append only, so conflicts there are a two-line fix) and `docs/devlog.md` current. Ask the coordinator to add a short weekly "where the game is" entry to the devlog. That gives the friend's Claude the context your project memory holds, without exposing private notes. The repo is public, so keep money and personal notes out of it.
5. **One way to publish.** Only the GitHub Actions publish workflow goes live. The friend never publishes from Studio. A Studio window holding the live place also blocks your publishes ("server is busy"), so the friend closes Studio on the live place too.
6. **Studio: separate places, not one shared Rojo session.** The live place is built entirely from the repo (`rojo build default.project.json` in the publish workflow), so anything made only in Studio never ships. Each person runs `rojo serve` into their own local place. Don't have two people running Rojo into one Team Create place, because each sync overwrites the other's scripts. Team Create is still handy for playing or building side by side in a sandbox place, with anything worth keeping exported to `assets/cat-cafe/rbx/` through a PR.
7. **Secrets stay with you.** The Open Cloud key lives in GitHub Actions secrets, so the friend never needs it. Uploads, publishing, analytics and bug reports keep running from Actions.

Friend's setup, in order: a GitHub account and your collaborator invite (Write access), then `docs/setup-guide.md` (Git, Rokit, Rojo, Studio), then Claude Pro, then Claude Code in the clone. The Claude GitHub App is already installed on the repo.

## Roblox side: the group

Your 11-01 answer already puts the game under a group before it goes public, and the group is also where a revenue split lives.

- **Creating the group** costs 100 Robux.
- **Moving the experience** from your account to the group is supported: you start it in the experience's content settings and the group owner accepts within 7 days. The game ID, place ID and URL stay the same, so the DataStores and the `PLACE_ID` in the publish workflow don't change. Roblox closes all servers and sets the experience private. The group then has to wait 30 days before transferring it again. Card details on the experience are removed. Your Open Cloud key should keep working when the group is yours. Since the game is private until it's finished anyway, now costs no players.
- **The asset gotcha.** The upload workflows upload as your user (creator id 40908216), and the code references 118 asset ids. Roblox's audio privacy rules allow audio from the account or group that owns the experience. After a move, your user-owned sounds may need permission granted to the experience, one by one, or a re-upload under the group. Images may need the same. Test this on a Saved (not Published) version first. Then switch the upload workflows to upload as the group, with a group-owned Open Cloud key. The sooner the move happens, the fewer assets need fixing.
- **Roles.** Give the friend a role that can edit the group's experiences (for Studio and Team Create) but can't spend group funds or change roles.
- **The split.** Group payouts can be one-off or a recurring percentage, set under the group's Finances > Payouts. Agree the split in writing before launch (open question 4 in `docs/plan.md` section 12) and log it in `docs/decisions.md`. Cashing Robux out through DevEx is per person, with its own 30k minimum.

## The studio idea, costed

| Item | Pick | Cost |
|---|---|---|
| Domain (.com) | Cloudflare Registrar, sold at cost with free privacy | About $11 a year (the .com wholesale price rose on 2026-11-01, from about $10.46 to about $11.17) |
| Email | Cloudflare Email Routing: forwards `derek@` and `hello@` to your Gmail. Enough to receive Claude sign-in codes and Roblox mail | $0 |
| Email with real inboxes | Zoho Mail Forever Free: up to 5 users, 5 GB each, web and app only | $0 (paid tiers from about $1 per user a month) |
| Website (optional) | A one-page site on GitHub Pages or Cloudflare Pages | $0 |
| GitHub organization (optional) | Move the repo into a free org named after the studio: member roles, teams and team code owners. Recheck the Claude GitHub App install and the Actions secrets after a move | $0 |
| Roblox group | Owns the game and handles payouts | 100 Robux once |
| Claude Team (later) | Two seats minimum, see option C | $50 to $250 a month |

So the studio shell (domain, email, site, GitHub org, Roblox group) costs about $11 a year plus 100 Robux, and none of it locks you into the Team plan. Buy the domain when the final game or studio name is picked (still an open ask), so the domain, the group and the store page share one name.

## What I'd do, in order

1. Now: option A. Point the friend at the Google Doc and the friends alpha tester note (`QA-Planner/friends-alpha-tester-note.md`) and invite them to playtest.
2. When the name is picked: buy the domain, set up Email Routing, create the Roblox group and move the experience (fix the asset permissions on a Saved version before going public).
3. When the friend wants to build: option B. Add them as a GitHub collaborator, agree a lane, and start the Issues board and the weekly devlog entry.
4. Look at Team again only when Anthropic lists Projects on Team plans, or if you start using Slack together and want Claude Tag.

## Sources

- [Let Claude coordinate ongoing work with Projects (Limitations; Usage and cost)](https://code.claude.com/docs/en/claude-projects)
- [What is the Team plan?](https://support.claude.com/en/articles/9266767-what-is-the-team-plan)
- [How do I get started with the Team plan?](https://support.claude.com/en/articles/9267247-how-do-i-get-started-with-the-team-plan)
- [Claude pricing](https://claude.com/pricing)
- [Project visibility and sharing (Team chat projects)](https://support.anthropic.com/en/articles/9519189-project-visibility-and-sharing)
- [Claude Tag overview](https://claude.com/docs/claude-tag/overview)
- [Roblox experience ownership transfer](https://create.roblox.com/docs/projects/experience-ownership-transfer)
- [Roblox groups (payouts)](https://create.roblox.com/docs/projects/groups)
- [Roblox audio privacy changes (DevForum)](https://devforum.roblox.com/t/1701697)
- [DevForum: granting an experience permission to use a sound](https://devforum.roblox.com/t/studio-repeatedly-asks-for-permission-to-use-my-own-audios/3974632)
- [Cloudflare domain prices (CostGoat, checked 2026-10-20)](https://costgoat.com/pricing/cloudflare-domains)
- [Cloudflare Email Routing](https://developers.cloudflare.com/email-routing/)
- [Zoho Mail pricing sheet](https://www.zoho.com/mail/images/mail-pricing-usd.pdf)
- Repo: `.github/workflows/publish.yml`, `.github/workflows/upload-audio.yml`, `.github/workflows/upload-image.yml`, `docs/plan.md` section 12, `docs/studio-plan.md`

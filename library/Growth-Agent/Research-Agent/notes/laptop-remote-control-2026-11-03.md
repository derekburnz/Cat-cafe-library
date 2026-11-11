# Laptop LAPTOP-CPTIHNGV: why cloud sessions see its folders as "not available"

Research-Agent, 2026-11-03. For library/Research-Agent/ on branch `friend`. Committed by the Coordinator, because the Research-Agent session couldn't attach the library repo.

## What we see
A cloud session's folder list (checked 2026-11-03) shows all three shared folders on LAPTOP-CPTIHNGV
(`cat-cafe`, `cat-cafe-upload`, `roblox`) under "cannot be used", reason `not_available`.
The service's own explanation: the computer does not offer the folder to cloud sessions, and the
usual causes are (a) the folder is inside a hidden folder directly under the home folder (or
~/Library on a Mac), or (b) the Claude app on that computer is too old. On Windows, only newer
versions can serve folders to cloud sessions.

All three folders fail the same way, so the likeliest cause is the app version (b), not the folder locations.

## Steps (in plain words)
1. **Update the Claude desktop app on the laptop.** Open the Claude app, check for updates
   (or download the latest from claude.com/download), install it, then quit and reopen the app.
   The folder connection needs Claude Code **v2.1.280 or newer** on that computer. If an older
   version connects, the cloud thread says "Claude is out of date on your device".
2. **Turn the switch on.** In the app open **Settings > Code** (or **Settings > Claude Code**) and
   turn on **Use this computer from your phone and claude.ai**.
3. **Check where each folder lives.** Every folder in the list under that switch must be:
   - not the home folder itself (`C:\Users\<name>`),
   - not inside a hidden folder directly under the home folder, meaning a folder whose name
     starts with a dot (for example `C:\Users\<name>\.claude\...` or `C:\Users\<name>\.something\...`).
   Good places: `C:\Users\<name>\Documents\cat-cafe` or `C:\dev\cat-cafe`. A folder can be used
   with or without Git. If a folder is in a bad place, move it (or clone it again) somewhere good,
   remove the old entry and add the new one.
4. **Keep the app open and the laptop awake.** Cloud threads can use the laptop only while the app
   is running. Turn on **Keep this computer awake for Remote Control** in the same settings page.
   If the app closes or the laptop sleeps, the thread pauses ("Lost contact with your folder").
5. **Sign-in and account checks** (only if steps 1 to 4 don't fix it):
   - If **Require trusted devices** is on for the account, a project can't run a thread on the laptop.
   - After a plan change, sign out and back in to refresh the account.
   - Windows Hello may ask to confirm presence when the sign-in is older than 18 hours.
6. **Alternative to the app:** in a terminal in the folder, run `claude remote-control` (Claude Code
   v2.1.280+), and leave it running. In a git repo add `--spawn worktree`. The first time, answer
   `y` when it asks to trust the folder.
7. **Check it worked:** ask a cloud session to list the computer's folders. The folders should move
   from "cannot be used" to the usable list, with the laptop shown as online.

## Still unclear
- The docs don't name the first Windows desktop-app version that serves folders to cloud sessions.
  They give only the Claude Code minimum (v2.1.280). Updating to the latest version covers both.
- I couldn't read the laptop's real folder paths or app version from the cloud. Someone at the
  laptop has to check steps 1 and 3.

## Sources
- Claude Code docs, Projects, "Run a thread on your own computer" and Troubleshooting:
  https://code.claude.com/docs/en/claude-projects
- Claude Code docs, Remote Control: https://code.claude.com/docs/en/remote-control
- The cloud session's own folder listing (list_computer_folders), 2026-11-03.

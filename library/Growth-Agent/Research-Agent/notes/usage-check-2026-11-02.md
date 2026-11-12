# Can threads see the weekly usage?

> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.


Research-Agent, 2026-11-02, for Derek's 95% re-sync rule (the coordinator should push a full sync to the library repo before usage runs out).

## Answer

**Yes, through Derek's PC.** A script on the PC reads the exact weekly percentage with Claude Code's `/usage` command, which costs no tokens, and writes it to `C:\Users\Derek\Documents\cat-cafe-usage\usage.json`. Sync-Agent reads that file at its 3-hourly check through folder access (one approval tap from Derek).

**Cloud threads alone see only a warning flag.** `get_session` says whether the week has passed a warning threshold, but not the percentage. It already reads "warning" at 74%, so on its own it can't tell 75% from 95%. Sync-Agent falls back to it when the PC file is stale or the PC is off.

**Computer control works but is the worst option.** Reading the Usage page through the browser or desktop control costs thousands of tokens of screenshots per check.

## Set up on Derek's PC (19:15 UTC)

Done through Remote Control on DESKTOP-DFOGFG7. The folder `C:\Users\Derek\Documents\cat-cafe-usage\` holds:

| File | What it does |
|---|---|
| `check-usage.ps1` | Runs `claude -p "/usage"` (0 tokens). If that fails, it falls back to one tiny Haiku call (about 1,070 tokens) and reads the `rate_limit_event`. Writes `usage.json` and appends to `usage-log.csv`. |
| `run-hidden.vbs` | Starts the script with no window flashing, for Task Scheduler. |
| `usage.json` | The latest reading (below). |
| `usage-log.csv` | One line per check: `checked_utc,weekly_percent,status`. |

First reading:

```
ok=true, weekly_utilization=0.75, weekly_percent=75,
weekly_resets_at="Nov 8, 5pm (America/Toronto)", status="not_reported",
source="usage_command", checked_utc=2026-11-02T19:15:31Z
```

- `status` is `not_reported` because `/usage` doesn't give one. It is filled in only when the Haiku fallback runs.
- `weekly_resets_at` is plain text on the `/usage` path. The reset is Sunday 2026-11-08 22:00 UTC.
- `source` says which method ran: `usage_command` or the Haiku fallback.
- Both methods read 75% in testing.

### Hourly task (registered 19:19 UTC)

Claude Code's auto mode on the PC first blocked the Remote Control session from registering a scheduled task ("unauthorized persistence"). Derek then asked the session to run it itself (19:18). The block, for a normal PowerShell window with no admin needed:

```powershell
$dir = 'C:\Users\Derek\Documents\cat-cafe-usage'
$action = New-ScheduledTaskAction -Execute 'wscript.exe' -Argument '"C:\Users\Derek\Documents\cat-cafe-usage\run-hidden.vbs"' -WorkingDirectory $dir
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Hours 1)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
$principal = New-ScheduledTaskPrincipal -UserId 'DESKTOP-DFOGFG7\Derek' -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName 'CatCafe Usage Check' -Action $action -Trigger $trigger -Settings $settings -Principal $principal
Start-ScheduledTask -TaskName 'CatCafe Usage Check'
```

- The task runs only while Derek is logged in on the PC.
- **Registered and tested 19:19 UTC** by the Remote Control session after Derek's OK. First scheduled run: LastTaskResult 0, `run-hidden.vbs` worked, usage.json read 75% at 19:19:13Z. Next runs every hour (20:19 UTC onward), with no end date.
- **Undo:** `Unregister-ScheduledTask "CatCafe Usage Check"`, then delete the folder.

## How Sync-Agent uses it

At each 3-hourly "Sync check", Sync-Agent reads `usage.json` through folder access. When `ok` is true and `checked_utc` is under 3 hours old:

| Weekly % | Sync-Agent |
|---|---|
| Below 80 | Syncs once a day, as usual |
| 80 or more | Syncs on every check |
| 95 or more | Runs a full usage sync at once (same as "usage sync now") and tells Derek in one line, once per week |

If the file is stale or missing, or the PC can't be reached, it uses the `get_session` warning flag rule instead: sync on every check while the week says `allowed_warning`.

**Why 80 and not 90.** On 2026-11-02 the project used 75% in the 21 hours since the week began, about 3.5% an hour. At that pace a 3-hour gap can jump from below 90% to 100%, and no thread can sync once the limit is reached. Syncing every check from 80% keeps the last sync within about 3 hours of the cutoff.

## PC test result (19:12 UTC)

A Remote Control session on Derek's PC (Claude Code 2.1.292) ran one headless Haiku call:

```
claude -p "Reply with OK." --model haiku --system-prompt "Reply with OK." --tools "" `
  --strict-mcp-config --no-session-persistence --output-format stream-json --verbose
```

The output had one `rate_limit_event`:

```
{"status":"allowed_warning","resetsAt":1794175200,"rateLimitType":"seven_day","utilization":0.74,
 "isUsingOverage":false,"unifiedWindows":{"seven_day":{"utilization":0.74,"resetsAt":1794175200}}}
```

- `utilization` is a fraction from 0 to 1, so 0.74 is 74%. It matched the app.
- A nested `claude` call inside a Claude Code session needs `$env:CLAUDECODE` cleared first.
- `--strict-mcp-config` skips MCP servers such as the Studio MCP.
- The setup run then found `claude -p "/usage"` gives the same number for 0 tokens, so that became the main method.
- The desktop app's own usage view at the same time showed weekly all models 75%, weekly Fable 49% and the plan as Pro with extra usage off. Derek says he is on Ultra (19:18), so that plan label is wrong.

## What cloud threads can read (19:05 UTC)

`get_session` on this thread returns:

```
"rate_limit_info": {"rateLimitType": "seven_day", "status": "allowed_warning",
                    "resetsAt": 1794175200, "isUsingOverage": false}
```

- **Status values.** `allowed`, `allowed_warning` (past a warning threshold) and `rejected` (limit reached).
- **No percentage.** Claude Code's own data format has a `utilization` field, but this metadata leaves it out. Nothing else in a cloud container carries it.
- **Session cost isn't the meter.** `get_session` shows each thread's own token cost, which can't be converted to the plan percentage.

Claude Code's documentation confirms the exact number exists on the PC side: a status line script receives `rate_limits.seven_day.used_percentage` for Pro, Max and Ultra subscribers ([status line docs](https://code.claude.com/docs/en/statusline)).

## Options compared

| Option | Exact %? | Usage cost | Limits |
|---|---|---|---|
| **1. Warning flag** (fallback) | No | None | Can't tell 75% from 95% |
| **2. Hourly check on the PC** (chosen) | Yes | None with `/usage`; about 1,070 tokens per run on the fallback | PC on and logged in |
| **3. Status line on the PC** | Yes | None | Updates only while Claude Code is in use on the PC |
| **4. Computer control or Chrome** on claude.ai Usage | Yes | Thousands of tokens per check | Desktop app open; breaks when the page changes |
| **5. Unofficial usage address** with the saved sign-in token | Yes | None | Handles a secret. Not recommended |
| **6. Derek tells the coordinator** | Yes | None | Needs Derek |

Derek saying "usage is at 95%" still triggers an immediate "usage sync now" from the coordinator.

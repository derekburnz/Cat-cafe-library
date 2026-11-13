# Friday 2026-11-13 launch checklist (Toronto times, EST = UTC-5)

Owner in brackets. GE = Gameplay-Engineer, GA = Growth-Agent, MA = Model-Agent, QA = Review-QA-Agent.

## Morning: station menus update
| Toronto | UTC | Step | Owner |
|---|---|---|---|
| 10:00 AM | 15:00 | Public player count and visits logged (before) | GA |
| 10:20 AM | 15:20 | Menus build confirmed on main and on new servers (no restart for menus) | GE |
| 10:30 AM | 15:30 | Menus go live: GE flips `menuFamily` (no restart; reaches each player at their next join) | GE |
| 10:30 AM | 15:30 | In-game Notify Me ask moves to the 5 PM card by itself (UpdateEvents list) | automatic |
| 10:35 AM | 15:35 | Description first line trimmed (menus part out), see friday-5pm-drafts.md section 2 | GA |
| 10:45 AM | 15:45 | Quick check on a phone that the new menus open and buy (Studio dev copy only) | QA |
| 11:30 AM | 16:30 | Menus card ends by itself; count logged (after) | GA |

## Before 5 PM
| Toronto | UTC | Step | Owner |
|---|---|---|---|
| done | | petCats ships (Studio PASS, merged): keep PET A CAT on the card, use post version A | GE, GA |
| by 4:00 PM | 21:00 | #3819 merged (queues Saturday 17:00 UTC weekly gift behind Friday crates); must be in before the restart | GE |
| by 4:00 PM | 21:00 | Secret cats, Speed Shoes, gift (3 golden crates, 22:03 UTC) and party (update-1113) on main and reviewed | GE, QA |
| 4:45 PM | 21:45 | Count logged (before) | GA |
| 4:50 PM | 21:50 | 10 minute restart warning starts (scheduled by GE; tell GE before 21:40 if anything moves) ("Update in 10 min! Stay for 2x money and 3 golden crates") | GE |

## 5 PM update
| Toronto | UTC | Step | Owner |
|---|---|---|---|
| 5:00 PM | 22:00 | Restart (OK'd by Derek), switches on: secretCats, speedShoes, petCats, picnicTreats (if #3796 merged); bagColours right after | GE |
| 5:00 PM | 22:00 | Card "Speed Shoes + Secrets" starts by itself; party hour starts | automatic |
| 5:01 PM | 22:01 | Count logged (servers back) | GA |
| 5:03 PM | 22:03 | Gift: 3 golden crates to everyone in game | automatic |
| 5:05 PM | 22:05 | Group post (version A or B), description line, update line | GA (Claude in Chrome) |
| 5:05 PM | 22:05 | idea-credits.yml add-player for mangilay (Secret tier) and Riichanneko (petting, if on); creditId on What's New rows | GE |
| 5:10 PM | 22:10 | Error report check for the new features | QA, GA |
| 5:30 PM | 22:30 | Count logged (half way) | GA |
| 6:00 PM | 23:00 | Party and card end; count logged (end) | GA |

## Rules
- Only this one restart today. Restart is followed by the 30 minute in-game event and players are told every time.
- No money, ads or budgets touched. Money numbers only in key-stats-private.
- Secret cats only as dark shapes outside the game.

## State 11:15 UTC (Gameplay-Engineer)
- #3819, #3796, #3827 merged. Switches and idea credits scheduled at 22:04 UTC. RestartNotice switches its own text, nothing to change at 23:00.

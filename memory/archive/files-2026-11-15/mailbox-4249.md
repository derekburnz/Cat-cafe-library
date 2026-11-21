---
name: mailbox-4249
description: Mailbox (#4249) client/server contract agreed by Design-Agent and Gameplay-Engineer, Nov 14 2026; build after the 22:00 UTC Nov 14 build
metadata:
  type: project
  modified: 2026-11-14T18:35:07.419Z
---

Derek 17:56 UTC Nov 14: Feedback button becomes a Mailbox (thank-you gifts, giveaways); Feedback moves to Settings. Derek OK'd mockup 18:04 UTC (Design-Agent/mailbox-2026-11-14/mailbox-mock.png).

Contract (Design-Agent 18:34 UTC):
- LiveFlags `mailbox`, off by default; Design-Agent's branch claude/mailbox-ui adds the key to KEYS and OFF_BY_DEFAULT (server side must not add it again; bump the LiveFlags spec count once).
- state.mail: array, newest first, filtered to the player and not expired: { id, title, note, from, sentAt, endsAt?, prize = { coins?, coinSeconds?, fish?, crates?, potions?, spins?, lures?, catFood?, traitTokens? }, claimed }. Always a table (empty = no letters), never nil (UI.update skips nil).
- RemoteFunction ClaimMail(id) -> (ok, why?). UIController wires UI.mailbox.setClaim(function(id) return ClaimMail:InvokeServer(id) end).
- Gameplay-Engineer: letters store (DataStore), claim once per player via the normal payout path, owner-only send tool, validation and rate limit.

**How to apply:** client pushes after the 22:00 build; build server to match. See [[update-release-process]].

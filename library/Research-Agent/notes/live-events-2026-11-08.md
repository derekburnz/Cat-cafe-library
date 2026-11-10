# Live events with countdown icons (issue #2483)

Research-Agent, 2026-11-08. Derek2's ask: owner-run events like other games' "admin abuse" events, announced with hourglass icons ("3 HOURS", "NOW", "NEW UPDATE!"), built and tested now while the game is small.

## 1. What other games do (sources at the end; secondary reporting, directional)
- **Grow a Garden "Admin Abuse":** the developer triggers it by hand, usually about **1 hour before a weekly update** goes live. It gives rare weather, boosted mutations and glowing crops server-wide in every server, and the best boosts come early. Timing is deliberately loose, so players pile in around update time.
- **Grow a Garden vs Steal a Brainrot "Admin Abuse War" (Aug 2025):** announced a week ahead on X with a public countdown, starting at a fixed time (Sat 7:00 AM PT = 14:00 UTC). It was judged on peak concurrent players. Both games hit record concurrency on update days.
- **Why players come:** a free headstart (boosts and rares they'd otherwise grind for), the fear of missing a server-wide moment, and social buzz. The event mostly feeds the **launch boost window**, because the algorithm weighs session starts and retention (release-timing-2026-11-07.md).
- **The hourglass icon:** the game icon gets a badge ("3 HOURS", then "NOW", then "NEW UPDATE!") swapped by hand or through Open Cloud. Roblox's icon guidance: 512x512, readable at about 150x150, matches what players get, and every upload passes moderation first (delay unknown). So **upload the variants early** and only swap at the time. (Tools-Agent: Open Cloud has no API-key route for the experience icon, so swaps are manual or done by Remote Control.)
- **Roblox's own tool: Experience Events** (Creator Hub > Engagement > Events & Updates). A shareable event page, a "Notify Me" RSVP that sends an inbox or push notification at the start, a Join Event button, and the "Trending Events" chart once an event has 1,000+ RSVPs. Up to 10 upcoming at once. Joiners carry the event id in `GetJoinData()`, so we can measure them. Updates: at most one announcement every 3 days, 60 characters.

## 2. What we already have to build on
- `LiveFlags` (DataStore switches, every server within about a minute, written by the flags workflow), `Clock.dayKinds` (Lucky, Golden and Rainbow days), `Luck`, `Pity` (global spawn plus first-catch claim through MemoryStore and MessagingService), `GlobalCatch` (cross-server chat lines), `Rally` (weekend event with a forced window), `JoinSource` (#1888), badges (#1934), What's New board, `OwnerTest`.

## 3. Proposal: one generic "Cafe Event" system
**A schedule, not a live button.** Each event is a record in a DataStore (`CatCafe_Events`): `id`, `startsAt`, `endsAt` (UTC), a short title, and its effects. The events workflow writes it, like flags.sh, so Derek or Tools-Agent can schedule without a publish. Every server reads it every 60 s and the shared clock decides, so all servers start within seconds. An owner-only "start now" in a private server is for testing.

**Effects (any mix, each one capped in Config):**
1. **Stacked days:** force Lucky, Golden and Rainbow days at once in every server for the window (they stack as today).
2. **Money boost for everyone:** x2 (multiplies with passes, as Derek chose for rainbow), for at most 1 to 2 hours.
3. **Rare showers:** N Mythical or Rainbow Legendary+ strays across all servers, using the Pity claim so each cat is caught once game-wide. Spread over the window (for example one every 5 minutes), not all at once.
4. **Luck boost:** +X Luck for everyone, inside LuckMax.
5. **Event reward:** a free badge plus a free cosmetic (a coat or decor) for joining or catching during the event.

**Players see:** a countdown on the Town Square board and a small HUD chip from 3 hours before ("Cafe Party in 2:59"), a banner at the start, an end time always shown, and a What's New line.

**Announce:** an Experience Event in Creator Hub 3 to 7 days ahead (RSVPs give an inbox ping at the start), the icon swaps (normal, "3 HOURS" at T-3h, "NOW" at the start, normal or "NEW UPDATE!" after), a group post, and the code on the board.

**Timing and cadence:**
- Saturday, starting about 14:00 to 16:00 UTC (before the 19:00 UTC weekend peak, US morning, Europe afternoon), lasting 1 to 2 hours.
- Tied to the weekly Saturday update, starting about 1 hour before it.
- At most one big event a week, so they stay special. Small ones (a stacked day) can fill quiet weeks.

**Rules (young audience, our studio rules):**
- Free for everyone. Nothing sold inside the event, no paid skip, no "buy now" pop-ups.
- Countdowns are only for real, scheduled events. No fake urgency, and the end time is always shown.
- Event rewards: **decided by Derek2 (2026-11-08):** free event rewards rotate back at later events, and there are no limited items at all.
- Economy and server safety: cap the money window and the shower count so rares stay rare and servers don't flood.

## 4. Testing now, while the game is small
1. Studio: run every effect from OwnerTest with a 5-minute window.
2. Live: schedule a small "test event" (stacked days plus 3 Mythicals) for a quiet hour, check two servers start together, and check the claim works across servers.
3. One full dress rehearsal on a weekday with the countdown, banner and icon swap, before the first real Saturday event.
4. Measure: event joiners (`GetJoinData` event id), first_hour by join source, D1 of event joiners against others.

## 5. Hand-offs (issues)
#2485 Design-Agent: the spec and numbers. #2486 Gameplay-Engineer: the event system. #2487 UI-Engineer: the countdown and banner. #2488 Tools-Agent: the events workflow, the icon swap and the Experience Event checklist (PR #2491). Model-Agent: the hourglass icon variants. Monetization-Agent: the policy check (inside the spec).

## Sources
- https://www.digitalcitizen.life/grow-a-garden-admin-abuse-schedule/
- https://beebom.com/poll-who-will-win-admin-abuse-war-grow-a-garden-vs-steal-a-brainrot/
- https://create.roblox.com/docs/production/promotion/experience-events
- https://create.roblox.com/docs/production/promotion/game-icons
- https://rowatcher.com/news/when-is-roblox-busiest-we-mapped-every-hour-of-the-week

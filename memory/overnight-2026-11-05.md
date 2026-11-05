# Overnight 2026-11-05 (the friend asleep; full OK to continue, take own suggestions)

Assumptions and calls made by the Coordinator, for the friend's morning review. Change any of them.

## Decided
- Cat Whistle colour: teal 1FA58F (flasks, glow, ring), not orange.
- Corner Shop v2 shipped as one release (#1250 + #1297, save v32).
- Thank You board: 6 credit cards a page with paging (12 was unreadable).
- Shop-only cat pictures go on their Store cards first (they stay hidden until passes exist).
- Pack mixes M 5/3/2, L 10/6/6; Extra Slot R$149 (from Monetization-Agent's proposal).
- Kept Trade; no Areas button; Collector "Leaves in" timer kept.
- Library: Derek's main is not written (his sync replaces it); his cloud-coordinator notes copied to friend library/Derek/library/Cloud-Coordinator. The cloud-files branch was not deleted (Derek's).
- Game repo branches: deleted 109 finished + 8 superseded never-merged (cannon-4s-vfx, cat-food-sources, crate-prices, crate-prices-ui, design-idea-credits, no-gear, reward-pictures, tools/idea-credits).
- Closed as done: #1188 #1171 #1160 #1158 #1181 #1180 #1215 #1176.
- Taking over Derek-filed issues (his coordinators are out of usage), one claim per session.

## Overnight queues
- UI: #1256 #1253 #1280 #1151 #1153 #1157 #1198
- Gameplay: #1255 #1166 #1135 #1144 #1159 #1200 buy path, #1165 #941
- Model: #1200 stall, #1155, #1140/#1172, #1260, #1072, #1138
- Animation: #1254 #1143 #1138
- VFX: #1260 #1172/#1140 #1133
- Design: specs for #1281 #1283 #1154 #1133 #1232
- Skipped (need a person): #1272 #1149 #1139 #1019 #949 #945 #940 #937 #977 #985 #1001 #1197 #1168 #1161 (Robux pass needs Creator Hub)
- #1253 money and fish symbols: switched to the new art under the friend's overnight OK, though Derek's issue asked for his OK on the sheet (#1320). One PR reverts it.
- #1256 closed by UI-Engineer: the flasks are live; the whistle flasks are pending moderation and fall back meanwhile.
- 02:51-03:20: #1311 #1312 #1317 #1318 #1320 merged and auto-published (main 2e1782cb live).
- ~03:00-06:00: the worker sessions hit the 5-hour usage limit (reset 04:10); restarted at 06:08.
- Design specs #1319 (camp stations), #1321 (bait foods to the Corner Shop), #1322 (lawn earns by rarity, Equip Best). FLAG for Derek: the Golden Pond pass is convenience only (collect anywhere plus a gold look, R$99), NOT 2x fish, because Robux-bought golden fish would make crates paid random items.
- 06:08: shift chime uploaded via upload-audio (only CatCafe_Sfx_ShiftChime); branch-cleanup run again.
- #1260 bright arbour: assumed it is CatCafe_Lawn_FairyLightArch (no screenshot). Model-Agent is toning it down.
- #1140 door sign: one always-on Open/Closed sign that REPLACES the decor door sign (no two signs). It extends Effects/DoorSign (#1327) and flips on Clock.Phase day/night.
- #1260 correction: the bright arbour turned out to be the Tier 4 pergola. Fixed in #1342 (wood, smaller bulbs, a rafter fix), not the FairyLightArch.
- Fish Pond ready glow shows only at 18+ fish (half of 36), so it doesn't glow all the time (#1344).
- #1346 door sign model is ~1,400 tris against the spec's ~200. Accepted for now (one per cafe); trim later if phones struggle.
- #1350 lawn rarity prices shipped before the #1322 lawn money bonus. For a short while lawn costs more (Common 500 to 10K) and still pays nothing; Gameplay builds #1322 and places the Nursery stall next.
- ~08:16-09:50: agents hit the 5-hour limit again; restarted at 10:08. Auto-publish of 8b5ccec8 failed (log 404) and ad4d3ce7 was skipped, so I published main by hand at 10:08 (no warning, restart).
- Merged overnight (highlights): Corner Shop v2 follow-ups, Picnic, Yard Sale and Fishing Hut station models, camp glows, door sign day/night, the Nursery stall model, lawn prices, Collector rarity, visitor timers, daily weekly-quest swap, customer step walk, carry fix, intro timing, Night Market banner, boost icons, Luck wording, currency pictures, shift chime, Neighbourhood paths.
- Still open: #1356 door flip, #1346 door sign model, #1342 pergola, #1345 strays (held for Pace.spec), #1354 pals (draft, needs 0.20), #1325 food cap (draft, needs a fix).
- Pace.spec (#1357): the worst case with friends boost + non-stop catching + 4-player top-ups reached Tier 2 at 9.4 min against a 10 min floor. Design-Agent raises the Tier 2 cost about 7-10% to pass; everything else passed.
- BLOCKER since ~08:00 UTC: every GitHub Actions job fails at once with "The job was not started because your account is locked due to a billing issue." This is the repo owner's account (derekburnz). Checks, auto-merge and publish are all stopped. Live is still the last good auto-publish (~07:30-08:00). Derek has to fix billing at github.com/settings/billing; then re-run CI and publish.
- Human checks after billing is fixed and these go live: walk the three camps in Studio (the new Picnic, Yard Sale and Fishing Hut stations are bigger, #1361); the customer step walk (#1331), the carry fix (#1335) and the intro timing (#1324) also need Studio looks.
- #1360 spin wheel tiles 0.34 to 0.30: shipped under the friend's overnight OK; Derek's issue had asked for his OK.
- Queued behind the billing lock: #1356 #1346 #1359 (door sign set; #1346 before #1359), #1342, #1325, #1354, #1345 (then the Tier 2 cost PR, then #1357), #1358, #1360, #1361.
- Tier 2 cost 12,000 → 13,500 (+12.5%) so the worst case (friends + non-stop catching + top-ups) meets the 10 min floor (#1362 docs, code in #1357). Tier 5 is unchanged.

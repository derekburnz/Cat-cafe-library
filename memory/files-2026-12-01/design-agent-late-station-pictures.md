---
name: design-agent-late-station-pictures
description: rbxassetid ids for Ticket Booth prizes, shelf, dragon stages, card families and station icons (Model-Agent Nov 15) to wire into ShopIcons; #4096/#4103 way-in notes
metadata:
  type: project
---
Model-Agent uploaded these Nov 14 to 15 (complete set as of 09:35 UTC Nov 15). Wired: ShopIcons ids in #4422 (dragonStage, dragonFamily, booth lookups), Keep window pictures #4427, booth ticket picture #4429 (Icon_Clean_Ticket 129842731005234, Model-Agent #4424). Booth prize/shelf pictures not yet drawn anywhere (the weekly shelf UI comes with GE's follow-up).
- Booth prizes: BoothPlush 126308376800797 (Icon_ShopCat_BoothPlush), Water Squirter 127849436597884, Pool Noodle 137047405302523.
- Booth shelf: FlamingoFloat 104577381956407, SplashFountain 73775856027824, TicketArch 123078102631830, WavePoolTiles 94896793871597, LifeguardChair 85047858255430, SnackHut 128018175497731, SnorkelMask 89416076906488, SwimCap 118865614034085, SunVisor 140281430991767, StarfishShades 83848413674386.
- Dragon stages (#4412, CatCafe_Icon_Dragon_<Stage>): Hatchling 99135344316065, Whelp 102034058992887, Drake 134663605479359, Elder 72176959650077, Crowned 71739636873722.
- Card families (#4415): Flame 77240575634492, Claw 90005938117764, Wing 94092411571418, Hoard 131216459580695, Heart 100631268032899, Crown 91850271285128.
- Station icons (#4417, replace station emoji on ring cards and window headers): TicketBooth 96195139920509, Observatory 72696437397422, DragonKeep 122710978883444.
- #4419 (Model-Agent): hoard chest model and a ChestSpot on the keep, for the Dragon's Hoard card.

Way in: Water Park card on the Desert cannon opens the Ticket Booth (GE kiosk #4414 adds TicketBoothPrompt); Castle card on the Ruins cannon opens the Dragon Keep (#4103, b665ac80b), DragonKeepPrompt hook waits for GE to place CatCafe_Camp_Castle_DragonKeep. Growth told (09:40 UTC Nov 15) both switches go on at 20:00 UTC; tell Growth by 17:30 UTC if either PR has not merged.

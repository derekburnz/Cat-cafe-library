**TASK 34 detail: Creator Hub Error report, full messages and stacks** (read only, PC tester, read 2026-11-10 ~18:45 UTC). Version = "first seen version" in the report; times are the report's "first seen at" in PC local time (UTC-5). Player names and ids in stacks are redacted. Paths shortened: `Client.` = `Players.<Player>.PlayerScripts.Client.`.

## A. Older errors (only in the 7-day window, **none in the last 24 h**)
7 days: 45,162 errors and warnings, 89 groups. Last 24 h: 117, 41 groups.

| Count (7 d) | Ver | Message | Stack / detail |
|---|---|---|---|
| **41,813** | V296 | `Maximum event re-entrancy depth exceeded for Object.AbsoluteContentSizeChanged when calling fitPerks on line 365 in Client.UI.Screens.CatCollection` | no stack given |
| **2,838** | V277 | same, `fitPerks` on **line 364** in `CatCollection` | no stack given |
| 51 | V408 | `Client.UI.Screens.HUD:4298: attempt to index nil with 'Position'` | `HUD` line 4298 `_placePotionTimers` <- `HUD` line **749** |
| 51 | V408 | same message | `HUD` line 4298 `_placePotionTimers` <- `HUD` line **764** |
| 51 | V408 | `Client.UI.Screens.HUD:4147: attempt to index nil with 'GetChildren'` | `HUD` line 4147 `_layoutMenu` <- `HUD` line **773** |
| 27 | V409 | `Failed to load object. PBR textures may not be visible in game.` | every instance is a **player's avatar accessory** `Accessory (dark_fae).Handle.SurfaceAppearance`: on `PlayerGui.EffectsClouds.Rider.CannonGlide.<player>...` (our cannon glide copy of the avatar) and on `Workspace.<player>...`. Not our asset. |
| 22 | V277 | `[Net] rate limit hit: user <PlayerId> on RescueBegin` | (old wording; now `rate limit drops ... RescueBegin x1`, 2 in 24 h, V469) |
| 20 | V446 | `Failed to load animation with sanitized ID. Animation failed to load` | `rbxassetid://102357151005774`, `rbxassetid://507765000` (2 in 24 h, only 507765000) |
| 15 | V446 | `MeshContentProvider failed to process asset because 'could not fetch'` | `https://assetdelivery.roblox.com/v1/asset/?id=16510733062` |
| 11 | V446 | `Failed to load sound: DnsResolve` | `rbxassetid://10066921516`, `rbxassetid://136895580073047` (HttpError; network) |

## B. Last 24 h (current builds)
| Count | Ver | Message | Stack / detail |
|---|---|---|---|
| 33 | V477 | `[EventService] record 1 ignored: makeover-1109: already over` (server warning) | finished event still in the record; log noise |
| **19** | V482 | `Failed to load sound: Requester does not have permission for Asset.` | `rbxassetid://104681497739384` = `sheetLate` (Spa splash/chime, Museum bell, held-ring tick). Not shared with the game; **#3061** (asset-permissions `grant`) |
| 6, 5, 4, 3, 3, 2, 2, 2, 1... | V461-V482 | `[Net] rate limit drops for user <PlayerId>: DropCat / Tackle / ClaimAchievement / InviteCard / BuyCornerShopAll / LaunchCannon / ClaimQuest / RescueBegin / FeedCat / UsePotion / SwingNet / CatchPress / BuyCrateBundle / RankUp+RescueHelp x9` | server guard, no stack |
| 3 + 3 | V396 | `MemoryStoreService: InternalError ... HashMap.Get, Data Structure: pity` and `[PityService] could not read the Mythical timer (InternalError): keeping the last one seen` | Roblox side, handled |
| 2 | V475 | `[CatService] autopress_flag set for <PlayerId>: over 95% Perfect in the last 50 circles` | anti-autoclick |
| 2 | V461 | `DataStore request was added to queue...` | `Key = <PlayerId>` |
| 2 | V446 | animation load | `rbxassetid://507765000` |
| 1 | V482 | `DataStoreService: InternalServerError ... API: GetAsync` | store `CatCafe_Flags` |
| 1 | V461 | `RunService: UnbindFromRenderStep removed different functions with same reference name` | `CatCafeCatchHitStop` 2 times |
| 1 each | V409-V477 | `Failed to load sound: DnsResolve / HTTP 502 / NetFail / ConnectFail` | `136895580073047`, `83352686708210`, `101914371530807`, `107614584511698` (network) |
| 1 | V409 | `Error in loading DateTimeLocaleConfig file of th-th` | Roblox engine |

### 15 s script timeouts (`Script has run for over 15.0xx seconds and may timeout`), 11 one-offs, client
All on **V482** except one on V475; none on V483+ (the #2950 effects fix shipped at 12:38 UTC). Where each one was when it hit 15 s:
| Ver | Stack (top first) |
|---|---|
| V475, V482 | `Client.Effects.DoorSign` L157 `signOf` <- L193 `consider` <- L227 (2 hits) |
| V482 | `Client.Effects.ShopCats` L574 `considerCrest` <- L599 `start` <- `Client.Effects` L141 `start` <- `Client.Main` L58 |
| V482 | `Client.Effects.ShopCats` L597 `start` <- `Client.Effects` L141 <- `Client.Main` L58 |
| V482 | `Client.Effects.Ambient` L71 `classify` <- L583 |
| V482 | `Client.Effects.Context` L62 `focus` <- L66 `distance` <- `Client.Effects.Ambient` L526 `tick` <- L587 |
| V482 | `Client.Effects.Splash` L44 |
| V482 | `Client.UI.Components.Create` L10 `Create` <- `Outline` L15 `text` <- `Screens.IndexStrip` L345 `_buildCard` <- L236 `setCatalog` <- `Screens.DecorIndex` L303 <- `Screens.CatCollection` L854 <- `Client.UI` L648 `setCatalog` <- `Client.UI` L1564 `init` <- `Controllers.UIController` L2508 `start` <- `Client.Main` L37 |
| V482 | `Client.UI.Components.Create` L26 `Create` <- `PrizeChips` L381 `_amountLabel` <- L582 `set` <- `Screens.Quests` L772 `render` <- `Client.UI` L627 `render` <- L1695 `update` <- `UIController` L691 `applyState` <- L1825 |
| V482 | `Client.UI.Screens.LeaderboardBoards` L292 `_render` <- L133 |
| V482 | `RbxCharacterSounds` L375 (Roblox's own script) |

These look like the whole client being starved during startup on a slow device (each hit lands wherever the 15 s ran out), which #2950 spread out; worth one more look at `UI init -> setCatalog` building every Index card at join.

Screenshots: `library/Laptop-Tester/images/error-report-2026-11-10-*.jpg` (Cat-cafe-library). Nothing was changed in Creator Hub.

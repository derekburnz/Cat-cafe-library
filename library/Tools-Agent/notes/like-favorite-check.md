# Can the game check a like or a favourite? (for the starter cat gate)

Derek, 2026-11-01 22:36 UTC: "I believe I have seen features that prompt me to like or favourite made me then run a check before giving the item". Checked against Roblox's API references and policy pages on 2026-11-01.

## What a game can detect

| Action | Can the game prompt it? | Can the server check it? | How games that "check" do it |
|---|---|---|---|
| **Favourite** | Yes. `AvatarEditorService:PromptSetFavorite(placeId, Enum.AvatarItemType.Asset, true)` opens Roblox's own favourite dialog in game, and `PromptSetFavoriteCompleted` reports the result | Only through the player's own client. `AvatarEditorService:GetFavoriteAsync(placeId, Asset)` answers for the local player, who then tells the server. An exploiter can fake that message | Prompt, then check on the client, then the server hands over the item. This is the check Derek saw. A web route also exists (`games.roblox.com/v2/users/{userId}/favorite/games`), but game servers can't call roblox.com and would need a third-party proxy, which is fragile and not worth the risk |
| **Like (thumbs up)** | No. There is no engine API to prompt or read a vote | No. The only vote endpoint for a player (`/v1/games/{universeId}/votes/user`) needs that player's own login cookie, which a game never has | They don't really check. They wait a few seconds after asking, or watch the game's total like count, which proves nothing about one player |
| **Group join** | Yes. `GroupService:PromptJoinAsync(groupId)` | Yes, fully on the server: `player:IsInGroupAsync(groupId)`. CodeService already uses it | Real server check |
| **Notifications** | Yes. `ExperienceNotificationService:PromptOptIn()` (13+) | Partly. `CanPromptOptInAsync()` turns false once the player has opted in, and `OptInPromptClosed` fires when the prompt closes | Prompt once and don't nag again |

## Moderation risk

- Roblox's Community Standards (read 2026-11-01) do not mention likes, favourites or ratings at all. The only policy rule close to this is the one against contests and giveaways for prizes.
- The DevForum community says rewarding a player for **liking or favouriting** is not allowed. It quotes a policy line, "in exchange for something (e.g., in exchange for a thumb up on your game)", that I could not trace to a current official page. No Roblox staff answer exists, and I found no case of a game being moderated for it. Favourite-for-reward is still common in simulator games.
- Rewards for **joining a group** are widely treated as fine, and launch-ops.md already plans a group perk.
- Our own rule 10 (young audience, no dark patterns) argues against holding a free item hostage to an engagement action. A gate that only trusts the client also teaches exploiters a free path, though a starter cat is low stakes.

Risk by option:
- Group join gate: low.
- Favourite prompt with no reward: none.
- Favourite gate (client check): moderate. It isn't banned in writing, but the community calls it against the rules, and the check can be faked.
- Like gate: not possible to check, and the highest risk.

## Recommendation

1. **Starter cat gate = join the group**, checked on the server with `IsInGroupAsync`, once the group exists (going-public-plan.md section 3). Until then, gate it on a short task in town instead, for example "walk to the stand and pet the cat", so the claim still feels earned.
2. **Ask for a favourite separately, with no reward**: `PromptSetFavorite` once, at a good moment such as right after the first tame. Ask for notifications the same way, 13+ only, as Derek's Q5 answer suggests. Space the prompts out so the early screen isn't crowded.
3. **Likes**: ask in words only ("Enjoying Cat Cafe? A like helps!"), plus the milestone code that launch-ops.md plans (when the game reaches N likes, a code for everyone). Never tie a like to a reward for one player.
4. If Derek still wants the favourite gate, it can be built: prompt, then the client's `GetFavoriteAsync`, then a rate-limited remote, then the server grants the cat once per save. Mark it as client-trusted in the spec, and accept the moderation risk above as his call.

---
name: model-agent-store-packs-2026-11-13
description: Store v2 pack models PR #4031 and the card renders (#4026); hold merge until after 22:00 UTC Nov 13
metadata:
  type: project
---
Store v2 packs (#4026, Derek OK'd the draft 20:13 UTC Nov 13 and asked for cards of cats close up wearing the fits).
- Models: PR #4031 (branch claude/store-packs, worktree scratchpad/wt-packs): blender/storepacks.py with 4 wearables (CoolShades on Outfit_Glasses; WinterBobble, PackChefHat, BubbleHelmet on Outfit_Hat), 4 banner signs, 4 decor, UNIFORM_COLOURS and ACCESSORY_SLOTS. Non-event, so merge only after the 22:00 UTC restart (Derek's 21:10 cutoff).
- Renders: /mnt/project-files/Model-Agent/for-derek-2026-11-13/packs/ (cards 1600x800, icons 512, store-packs-all.png). Script blender/store_cards.py; it drops the cats' own _Prop objects and avoids cats with props baked into the Body (Pepper, Tabby, Biscuit, Blue, Ginger and others).
- Uploaded 21:00 UTC, all 8 approved: ids in /mnt/project-files/Model-Agent/for-derek-2026-11-13/packs/image-ids.md and on issue #4026; sent to Design-Agent.
- Winter Bobble changed from cocoa brown to red (shirt_red) after the first card.
**Why:** Design-Agent builds the store v2 page from these; Gameplay adds the Looks slot field and uniform rows.
**How to apply:** after 22:00 arm #4031 once Review-QA passes; re-render with store_cards.py if Design-Agent wants the sign word removed. See [[model-agent-open-work-2026-11-12]].

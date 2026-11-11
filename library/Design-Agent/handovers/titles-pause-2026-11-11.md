# Design-Agent handoff: Titles work, paused 2026-11-11 12:25 UTC (Derek2's GitHub suspension pause)

Nothing below is pushed. The local commits are in the Design-Agent cloud container and will be lost if it's reclaimed, so this note has everything needed to redo them.

## Not opened yet (GitHub was refusing)
1. Issue: "Titles: a Titles tab in the Bag with every title, instead of the Chat tag button in the Cafe Pass". Labels: ui, claim.
2. Issue: "Titles: your equipped title also colours your chat text". Labels: ui, claim.

## Local branches (based on origin/main at about 12:15 UTC)
- `friend/title-chat-colour` (1 commit), with three changes:
  - `shared/ChatTags.luau` gets `textFor(tagId, text)`, which wraps the text in `<font color>`.
  - `ChatTagController` sets `properties.Text` to that.
  - The ChatTags spec adds tests, plus a 4.5:1 contrast check against rgb(25,27,29).
  - Spec and analyze pass.
- `friend/titles-bag` (1 commit), with these changes:
  - New `Components/TitlesLogic.luau` and its spec (4 pass).
  - `Screens/Potions.luau`: a fourth tab, Titles (TAB_W 136 to 104), with a TitleList and rows that have Equip (`setTitle` callback) and `setPassView`.
  - `init.luau`: `setTitle` fires `passSetTag`, and `UI.pass.set` and `UI.pass.start` call `potionsScreen:setPassView`.
  - `CafePass.luau`: the tag button is always hidden.
  - uigate-scenes: CafePassTag now asserts the button is hidden, and there's a new BagTitles scene.
  - Analyze is clean. **The UI gate run timed out locally and hasn't finished.**

## Other state
- #3262 (economy v8) and #3264 (trait spec): main merged in and pushed at about 12:00. Both are passed and have auto-merge on.
- #3162: Research's read is due Nov 12 at 10:45 UTC.
- #3196: waiting on Derek's yes.

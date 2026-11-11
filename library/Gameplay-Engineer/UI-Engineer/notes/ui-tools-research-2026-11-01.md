# UI skill packs and tools for Roblox UI (2026-11-01)

Derek asked (2026-10-30): look for UI GitHub skill packs or tools that would help build good Roblox UI, the way the EL4CTEO/blender-skills kit helps Model-Agent.

## Short answer

There is no single UI kit as strong as the Blender one. Two MIT skill packs are worth adding to `.claude/skills/`, and they cover different things. The bigger win would be our own **UI check gate**, the UI version of the Blender kit's asset-qa gate. It would build every window in the cloud test runner and fail the build on small tap targets, tiny text, or windows that run off a phone screen.

## Recommended

| Pick | What it adds | Fit with our setup |
|---|---|---|
| **roblox-gui** from [TabooHarmony/roblox-brain](https://github.com/TabooHarmony/roblox-brain) (MIT, about 150 stars, the most used pack) | Correctness rules. Design for the smallest landscape phone first. "Reflow, don't shrink." Keep interactive UI inside CoreUISafeInsets, clear of the thumbstick, jump button and chat. Gamepad needs one owner for SelectedObject, SelectionGroup and layered Back. Open and close every screen repeatedly to find leaks. "A button is not an authority boundary." | Good. It assumes UI built in code, as ours is. Install only this one skill (`--skill roblox-gui`) plus its `references/full.md`, not all 29. |
| **roblox-ui-genre-studs** from [JoCoding-Inc/roblox-skills](https://github.com/JoCoding-Inc/roblox-skills) (MIT, new, 0 stars) | Simulator and tycoon style with numbers. Outlined blocks with a darker lip and a top-light gradient. Fixed meanings: green buy, red X close, purple gift, gold rare, grey owned. HUD zones keep the centre 50% x 50% clear, with at most 6 menu tiles a side. Phone text minimums. Panel pop 0.85 to 1 over about 0.3 s, close about 0.18 s. Press scale about 0.93. Strokes scale with screen height. Plus an anti-slop list (emoji as icons, more than 2 fonts, one button size for everything, permanent upsell buttons). | Very close to the look we already have (thick outline, lip, gradient, Fredoka). It is a style spec with no code, so it does not fight Rojo. Its numbers are "starting values", so we check them against our screens. |
| Anti-slop checklist from [izzyfrm/roblox-ui-skill](https://github.com/izzyfrm/roblox-ui-skill) (MIT, 2 stars) | A short list: no glow everywhere, no thick stroke on everything, not every group needs a card, and "Could I paste it into ten unrelated games unchanged?" Also a rule to improve a working screen rather than replace it. | Small. Fold the checklist into our own review skill rather than installing it whole. |

## Our own UI check gate (proposed, the real Blender-kit equivalent)

Today the cloud runner (`tools/cloudcheck`) only tests pure modules. `Instance.new` is blocked on purpose, so no window is ever built in CI, and nobody sees a screen until Derek opens Studio. The proposal:

1. Add a small fake GuiObject layer to the cloud runner. It needs Frame, TextLabel, TextButton, ImageLabel, ScrollingFrame, UIListLayout, UIPadding, UIScale and the size constraints, with enough layout maths to work out each element's on-screen box.
2. Build every window and the HUD at three screen sizes: 1280 x 720, 1366 x 768 and a phone at 844 x 390.
3. Fail on:
   - a pressable element under 44 px
   - text under the phone minimum
   - an element outside the screen or the safe insets
   - HUD pieces overlapping each other or the thumbstick and jump zones
   - more than two fonts
   - a tween that ignores Reduced Motion
4. Write a contact sheet (one box drawing per screen and size) so a reviewer can see the layout without Studio.

This is about a day of work. It would catch the kind of bugs Derek keeps finding by hand, such as text overflowing, buttons too small on a phone, and things covering each other.

## Looked at and skipped

- **roblox-ui-maker** from [zriptic/roclicks-skills](https://github.com/zriptic/roclicks-skills) (MIT). Strong idea: an HTML mockup with every state, approved first, then generated Luau data modules and a Builder. But it needs Studio MCP to import `.rbxmx` bundles, paid ui-resources.com textures and a licensed icon pack, and it replaces code-built UI with templates. That would mean rebuilding all our windows. We already do HTML mockups before building, which is the useful part.
- **roblox-ui** from [SyphoDev-yt/roblox-ai-skills](https://github.com/SyphoDev-yt/roblox-ai-skills). Builds UI from a JSON spec into a PNG mockup and a Luau builder. It needs Roblox Studio with MCP running all the time and a Knit project layout, and its licence is not named on the page.
- **Figma importers** (Framewisp, UILint, RoImport, GuiForge on the DevForum). Useful only if someone designs in Figma, and we don't.
- **Switching to React Luau or Fusion.** These are mature UI libraries ([react-luau](https://github.com/roblox/react-luau) is Roblox's own). Moving 60-plus existing screens over would be a rewrite with no visible gain for players right now.
- **Roblox UI Styling (StyleSheets, StyleRule, tokens)** ([docs](https://create.roblox.com/docs/ui/styling)). This is Roblox's native CSS-like theming. Our `Theme.luau` already does this job in code. Worth a look for a later restyle, not now.

## Maybe later, for Derek in Studio

- **UI Labs** ([PepeElToro41/ui-labs](https://github.com/PepeElToro41/ui-labs), GPL-3.0, about 200 stars) or **Flipbook** ([flipbook-labs/flipbook](https://github.com/flipbook-labs/flipbook)). These are storybook plugins that show one window at a time in Studio without pressing Play, with hot reload. Each window would need a small story file. Not checked yet: whether UI Labs runs plain Luau stories without React or Fusion.
- **Studio MCP screenshots at device sizes**, taken by the desktop tester agent, as the final visual check after the gate passes.

## Suggested next steps

1. Add roblox-gui and roblox-ui-genre-studs to `.claude/skills/` with their MIT notices, plus a short Cat Cafe UI review skill that merges the anti-slop list with our standing rules. Those rules are: brief by default with Details behind a click, HUD status as outlined text with no box, and only pressable things looking like buttons.
2. Build the UI check gate in `tools/cloudcheck` (owned by QA) and make it a required check, as the Blender kit's gate is for models.

I read each repo's README and the main SKILL.md files listed above. I did not install or run any of them.

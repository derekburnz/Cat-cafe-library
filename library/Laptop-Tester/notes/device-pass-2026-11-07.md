# Device pass in Studio, laptop, 2026-11-07 (release gate #1935, section 3)

Derek approved Studio's emulator instead of real devices (2026-11-07). The emulator's device picker can't be reached without screen control (StudioDeviceEmulatorService isn't exposed to Studio MCP), so this is a **layout-only** pass: I resized the Studio window so the game viewport matches phone and tablet sizes, then captured through Studio MCP. Input stayed mouse and keyboard: **no touch controls, no safe-area insets, no gamepad**. Build: main fcda9a86, owner test mode.

| Preset | Viewport | Screens | Findings |
|---|---|---|---|
| Phone, landscape | 830 x 424 | `device-phone-hud-2026-11-07.jpeg`, `device-phone-store-2026-11-07.jpeg` | HUD fits, nothing clipped or overlapping the character. Store fits inside the viewport with all six tabs and the Starter Bundle hero. **Readability:** Store card descriptions and the Rescue Rally sub-line are very small at this size (around 8 px). The "Upgrades" label under its tile is partly covered by the U key badge (also at desktop size). The tutorial hint toast wraps to two lines over the character. |
| Tablet, 4:3 | 852 x 640 | `device-tablet-store-2026-11-07.jpeg` | Store and HUD fit with room to spare; same small description text. |
| Console / gamepad | — | — | Not done: needs the emulator's gamepad mode or a controller, which needs a person at Studio. |
| Reduce Motion / lighter graphics | — | — | Not done this pass. |

Still to do with a person or a locally started Claude session: emulator touch mode (thumb reach, touch targets), notch/safe-area presets, gamepad navigation through Store and tutorial, Reduce Motion pass.
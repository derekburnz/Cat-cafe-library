# Thumbnail 6, CATCH IT! (#2917), Model-Agent 2026-11-10

Upload file: `Research-Agent/thumbnails/2026-11-10-phone-set/CatCafe_Thumb_6_CatchIt.png`. It is 1920x1080 and 877 KB.

## What's in it
- **The player:** a blocky default-style player on the left swings the Master net, with the hoop facing the camera. The player is drawn from boxes, not from catalog files.
- **The cat:** Jazz Cat (the Alley Mythical, which any new player can catch) leaps into the net on the right.
- **Sizes:** the cat fills about 70% of the frame height and the player about 50%.
- **Background:** flat sky blue with a sunburst. The cat and player have a white glow and a Mythical pink rim.
- **Text:** "CATCH IT!" in the top third and a red "!!" by the cat.
- **Bottom 10%:** nothing important there.
- **Checks:** `check6.png` shows the image at 150 px and in grayscale.

## How to rebuild it
The scripts run on Tools-Agent's store chain (`Tools-Agent/store-render-scripts/store`), with these changes:
- `render_store.py` `BL` must point at `/home/user/Cat-Cafe/assets/cat-cafe/blender`.
- The fonts are LuckiestGuy (Apache) and LilitaOne (OFL), placed in `../fonts`.

Steps:
1. Run `/home/user/.venv-bpy/bin/python render_thumb6.py --samples 96`.
2. Run `python3 compose_thumb6.py`.

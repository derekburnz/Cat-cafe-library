"""Store icon options (Derek 2026-11-03 03:01: "update the thumbnail attached to something better"): square crops of
the set 3 rework renders with the same sky, glow and rim, no text, 512 px."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "compose5.py")).read().rsplit('if __name__ == "__main__":', 1)[0])

ICON_OUT = os.path.join(HERE, "icons")


def _nop(*a, **k):
    return None


def plain(fn):
    """Run a thumb_* composer with every text helper switched off, and return the 1920 x 1080 picture."""
    g = globals()
    keep = {k: g[k] for k in ("title", "rainbow_title", "name_logo", "bangs", "save")}
    for k in ("title", "rainbow_title", "name_logo", "bangs"):
        g[k] = _nop
    g["save"] = lambda img, name, size=None: img
    try:
        return fn()
    finally:
        g.update(keep)


def square(img, x0, name, logo=False, y0=0, side=H):
    sq = img.crop((x0, y0, x0 + side, y0 + side)).convert("RGBA")
    if logo:
        name_logo(sq, (0.5, 0.86), 118)
    sq = sq.resize((512, 512), Image.LANCZOS)
    os.makedirs(ICON_OUT, exist_ok=True)
    path = os.path.join(ICON_OUT, name + ".png")
    sq.convert("RGB").save(path)
    print("wrote", path)
    return path


if __name__ == "__main__":
    want = sys.argv[1:]
    if not want or "rainbow" in want:
        square(plain(thumb_rainbow5), 590, "CatCafe_Icon_D_RainbowPounce", y0=150, side=930)
    if not want or "catch" in want:
        square(plain(thumb_catch5), 300, "CatCafe_Icon_E_PlayerCatch", y0=90, side=990)
    if not want or "home" in want:
        p = pts("home5_16x9")
        hx = p["head"][0] if "head" in p else W * 0.3
        square(plain(thumb_home5), int(max(0, min(W - H, hx - H * 0.45))), "CatCafe_Icon_F_CafeCuddle", logo=True)

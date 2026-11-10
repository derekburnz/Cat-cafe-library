"""#2917 thumbnail 6: CATCH IT! over render_thumb6.py's render (compose4's helpers, the phone set's sky blue)."""

import os

os.environ["STORE_OUT"] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")
_src4 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose4.py")).read()
exec(_src4.split("def thumb_catchp")[0])


def thumb6():
    p = pts("thumb6_16x9")
    cx = (p["cat_lo"][0] + p["cat_hi"][0]) / 2
    img = radial((W, H), hexc("BFEBFF"), hexc("1E88F0"), center=(cx / W, 0.45), reach=0.95)
    rays(img, (cx / W, 0.45), n=22, color=(255, 255, 255, 40))
    hero_glow(img, "thumb6_mask_16x9", hexc("FF5E7E")[:3])
    img.alpha_composite(raw("thumb6_16x9"))
    sparkles(img, [(0.78, 0.12, 0.97, 0.5), (0.4, 0.1, 0.5, 0.3)], 8, 6, 12, 28)
    title(img, "CATCH IT!", LOGO, 190, (0.255, 0.17), top=(255, 246, 110), bottom=(255, 170, 40),
          outline=(74, 30, 10), stroke=24, tilt=4)
    hx, hy = p["head_top"]
    bangs(img, min(W - 120, p["cat_hi"][0] + 20), hy + 200, size=170, tilt=-12)
    return save(img, "CatCafe_Thumb_6_CatchIt")


if __name__ == "__main__":
    thumb6()

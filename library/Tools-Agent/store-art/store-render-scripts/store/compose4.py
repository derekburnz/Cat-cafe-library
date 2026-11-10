"""Set 3 player versions (Derek 2026-11-02 15:12): the same formula with a default-style blocky player doing the
verb, over render_store4.py's renders."""

import os

_src3c = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose3.py")).read()
exec(_src3c.split('if __name__ == "__main__":')[0])


def name_logo(img, centre, size):
    """The final name (Derek 2026-11-02 18:42) as a stacked logo: a smaller CATCH A over the CAT / CAFE block."""
    x0, y0, x1, y1 = title(img, "CAT\nCAFE", LOGO, size, centre, top=(255, 255, 255), bottom=(255, 228, 170),
                           spacing=-8)
    cx = (x0 + x1) // 2
    title(img, "CATCH A", LOGO, int(size * 0.64), (cx, y0 + int(size * 0.5)), anchor="mb", top=(255, 246, 110),
          bottom=(255, 196, 60))


def thumb_catchp():
    img = vgrad((W, H), hexc("2E9BFF"), hexc("BFEBFF"))
    p = pts("catchp_16x9")
    cx = (p["cat_lo"][0] + p["cat_hi"][0]) / 2
    rays(img, (cx / W, 0.6), n=22, color=(255, 255, 255, 36))
    for x, y, w in ((0.08, 0.9, 380), (0.95, 0.88, 340), (0.5, 0.95, 260)):
        cloud(img, x * W, y * H, w, alpha=200)
    hero_glow(img, "catchp_mask_16x9", hexc("FF5E7E")[:3])
    img.alpha_composite(raw("catchp_16x9"))
    sparkles(img, [(0.8, 0.5, 0.95, 0.75), (0.5, 0.62, 0.58, 0.85)], 10, 7, 10, 26, color=(255, 230, 240, 245))
    hx, hy = p["head_top"]
    bangs(img, hx - 230, hy + 60, tilt=10)
    title(img, "MYTHICAL!", LOGO, 176, (0.73, 0.13), top=(255, 246, 110), bottom=(255, 64, 140),
          outline=(64, 14, 70), stroke=24, tilt=-4)
    name_logo(img, (0.125, 0.79), 118)
    return save(img, "CatCafe_Thumb_N_PlayerCatch")


_fly = _src3c.split("def thumb_flyer3():")[1].split("\ndef ")[0]
exec("def thumb_flyerp():" + _fly.replace("flyer3", "flyerp").replace("CatCafe_Thumb_M_CannonFlight",
                                                                     "CatCafe_Thumb_O_PlayerCannon"))


if __name__ == "__main__":
    import sys
    for f in (thumb_catchp, thumb_flyerp):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
    names = [n[:-4] for n in sorted(os.listdir(OUT)) if n.startswith("CatCafe_Thumb_") and n.endswith(".png")]
    sheet(names, os.path.join(HERE, "test_out", "sheet4.png"))

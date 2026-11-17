"""#4543: the town before and after the plots grow to the biggest room (60 x 46). Top view, north up the page is +z."""
from PIL import Image, ImageDraw, ImageFont
S = 3.0
def F(n): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
def panel(title, sub, edge, street, pitch0, capw, capd, show_cap):
    W, H = int(2 * 100 * S), int(2 * 250 * S) + 150
    im = Image.new("RGB", (W, H), (30, 34, 44)); d = ImageDraw.Draw(im)
    def px(x, z): return (W / 2 + x * S, 150 + (250 - z) * S)
    def rect(x1, z1, x2, z2, fill, outline=None, w=1):
        a, b = px(x1, z2), px(x2, z1); d.rectangle([a[0], a[1], b[0], b[1]], fill=fill, outline=outline, width=w)
    rect(-edge - 1, -street - 2.5, edge + 1, street + 2.5, (70, 120, 70))          # hedge
    rect(-edge, -street, edge, street, (132, 186, 112))                             # town lawn
    rect(-16, -street, 16, street, (206, 196, 180))                                 # street
    rect(-69, -90, 69, 90, (104, 168, 96)); rect(-60, -90, 60, 90, (244, 232, 208), (176, 120, 96), 3)
    for side in (-1, 1):
        for zs in (-1, 1):
            for ring in (0, 1):
                z = zs * (90 + 8 + pitch0 / 2 + ring * (pitch0 + 8))
                x1, x2 = sorted((side * 24, side * (24 + capd)))
                if show_cap:
                    rect(x1, z - capw / 2, x2, z + capw / 2, (150, 200, 128), (255, 201, 77), 3)   # the plot (cap room)
                r1, r2 = sorted((side * 24, side * 58))
                rect(r1, z - 22, r2, z + 22, (226, 170, 120), (120, 80, 60), 2)                    # today's 44 x 34 room
                y1, y2 = sorted((side * 59, side * 69)); rect(y1, z - 22, y2, z + 22, (190, 160, 120))   # yard
    d.text((20, 20), title, font=F(54), fill=(255, 201, 77)); d.text((20, 90), sub, font=F(28), fill=(255, 255, 255))
    return im
a = panel("TODAY", "plots 44 x 34, town 138 x 396", 69, 198, 44, 44, 34, False)
b = panel("PLAN", "plots 60 x 46, town 162 x 460", 81, 230, 60, 60, 46, True)
out = Image.new("RGB", (a.width + b.width + 40, a.height + 70), (30, 34, 44)); out.paste(a, (0, 0)); out.paste(b, (a.width + 40, 0))
d = ImageDraw.Draw(out)
d.text((20, a.height + 4), "Brown: the room built today. Yellow outline: the room at Tier 9 and 10.", font=F(22), fill=(255, 255, 255))
d.text((20, a.height + 34), "Front walls and doors do not move. The plots stand 68 apart (52 today).", font=F(22), fill=(255, 255, 255))
out.save("plots-cap-plan.png"); print(out.size)

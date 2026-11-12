"""Codes menu redo (Derek 2026-11-12 13:10 UTC, #3558): Codes Cat with a ticket box, where codes come from, used codes with their prizes."""
from PIL import Image, ImageDraw
from kit import *
SOFT = (120, 90, 140); PURP = (150, 110, 200); BLUE = (110, 180, 255)
def ticket(img, box, s, filled):
    """The code box, shaped like a ticket with notches."""
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box; d.rounded_rectangle([x0 - 6, y0 - 6, x1 + 6, y1 + 6], 26, fill=INK); d.rounded_rectangle(box, 20, fill=(255, 255, 255)); cy = (y0 + y1) // 2
    for x in (x0, x1): d.ellipse([x - 20, cy - 20, x + 20, cy + 20], fill=INK); d.ellipse([x - 14 + (6 if x == x0 else -6), cy - 14, x + 14 + (6 if x == x0 else -6), cy + 14], fill=BODY if False else (255, 240, 214))
    for i in range(8): d.line([x0 + 96, y0 + 10 + i * ((y1 - y0 - 20) / 8), x0 + 96, y0 + 18 + i * ((y1 - y0 - 20) / 8)], fill=(200, 186, 210), width=4)
    paste(img, icon("Hud_Codes", 60), x0 + 52, cy); text(d, (x0 + 122, cy), s, font(46, LUCK if filled else LIL), fill=INK if filled else (180, 165, 190), anchor="lm")
def base(typed=None, done=False):
    img = panel("CODES CAT", (255, 196, 60), "Hud_Codes", "Free prizes. One use per code")
    card(img, (70, 146, 820, 470), (255, 240, 214)); tile(img, (86, 162, 286, 362), "Cat_MapleMuffin", (255, 226, 150), 6)
    d = ImageDraw.Draw(img); d.rounded_rectangle([306, 166, 800, 250], 26, fill=INK); d.rounded_rectangle([311, 171, 795, 245], 22, fill=(255, 255, 255)); d.polygon([(312, 196), (286, 208), (312, 220)], fill=(255, 255, 255))
    label(img, (553, 208), "Yay, that one worked!" if done else "Got a code? Type it here!", 28, anchor="mm")
    ticket(img, (100, 372, 536, 452) if False else (310, 270, 796, 356), typed or "Type a code", bool(typed))
    btn(img, (310, 372, 796, 458), "REDEEMED" if done else "REDEEM", GREEN, None, 44, off=done)
    if done:
        card(img, (86, 372, 290, 458), (214, 240, 220), (80, 170, 110), 18); paste(img, tick(50), 126, 415); label(img, (160, 415), "Done", 28, (60, 140, 90))
    else: btn(img, (86, 380, 290, 452), "PASTE", BLUE, None, 30)
    card(img, (70, 486, 820, 716)); label(img, (94, 514), "WHERE CODES COME FROM", 22, SOFT)
    for i, (p, a, b, st) in enumerate((("Hud_Tutorial", "Every update", "What's New board", "now"), ("Badge_Welcome", "Our group", "Group posts", "now"), ("Badge_PartyGuest", "Game goals", "Visits and likes", "soon"))):
        x = 88 + i * 244; card(img, (x, 536, x + 232, 702), (255, 240, 214) if st == "now" else (232, 226, 236), INK, 18); tile(img, (x + 76, 544, x + 156, 624), p, (255, 255, 255), 2); label(img, (x + 116, 642), a, 24, anchor="mm"); label(img, (x + 116, 674), b, 18, SOFT, "mm")
    card(img, (836, 146, 1264, 716)); label(img, (860, 178), "CODES YOU'VE USED", 22, SOFT); chip(img, (1150, 158, 1246, 198), "%d" % (3 if done else 2), (84, 190, 120), size=22)
    used = [("WELCOME", (("Coins", "$5M"), ("GoldenFish", "x10"))), ("MYSTICPOOL", (("GoldenFish", "x25"), ("PotionFlask_Lucky", "x1")))]
    if done: used.insert(0, (typed, (("Coins", "$59.2M"), ("GoldenFish", "x25"), ("PotionFlask_Lucky", "x3"))))
    for i, (code, prizes) in enumerate(used):
        y = 210 + i * 136; new = done and i == 0; card(img, (852, y, 1248, y + 124), (214, 240, 220) if new else (255, 240, 214), (80, 170, 110) if new else INK, 18); paste(img, tick(40), 884, y + 32); label(img, (914, y + 32), code, 28, p=LUCK)
        if new: tag(img, 1196, y + 30, "NEW", (84, 190, 120), 18)
        x = 868
        for p, amt in prizes: x = prize(img, x, y + 60, p, amt, 52) - 6
    if not done: label(img, (1050, 600), "Each code works once.", 22, SOFT, "mm"); label(img, (1050, 632), "Prizes show here after.", 22, SOFT, "mm")
    return img
if __name__ == "__main__":
    a = base(); b = base("UPDATE2", True); a.convert("RGB").save("new_Codes.png"); b.convert("RGB").save("new_CodesPrize.png")
    k = 0.72; fw, fh = int(W * k), int(H * k); old = Image.open("../ug/CodesPrize.png").convert("RGB").resize((fw, fh), Image.LANCZOS)
    sh = Image.new("RGB", (fw * 3 + 200, fh + 260), (245, 236, 226)); d = ImageDraw.Draw(sh); text(d, (50, 54), "Codes menu redo (#3558)   phone size, nothing built yet", font(46), fill=INK, anchor="lm")
    for j, (im, cap) in enumerate(((old, "today"), (a.convert("RGB").resize((fw, fh), Image.LANCZOS), "new: before a code"), (b.convert("RGB").resize((fw, fh), Image.LANCZOS), "new: after a code"))):
        x = 50 + j * (fw + 50); d.rounded_rectangle([x - 8, 112, x + fw + 8, 128 + fh], 22, fill=(30, 20, 40)); sh.paste(im, (x, 120)); text(d, (x + fw / 2, 170 + fh), cap, font(40), fill=INK)
    text(d, (50, sh.height - 40), "The code, prizes and goal numbers are examples. No code is shown before it is given out. PASTE fills the box from the clipboard on phones.", font(28), fill=INK, anchor="lm")
    sh.save("codes-menu-redo-3558.png"); print(sh.size)

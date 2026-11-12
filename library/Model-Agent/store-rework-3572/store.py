"""Store rework mock (#3572, order #3562): Featured, Cats and Passes at phone size, with the Sale badge."""
from PIL import Image, ImageDraw
from kit import *
SOFT = (120, 90, 140); RED = (240, 70, 90); PURP = (150, 110, 200)
RAIL = (("FEATURED", "StoreTab_Featured"), ("CATS", "StoreTab_Cats"), ("PASSES", "StoreTab_Passes"), ("POTIONS", "StoreTab_Potions"), ("CAFE PASS", "Product_CafePass"), ("CODES", "StoreTab_Codes"))
def sale(img, cx, cy, size=22):
    """The Sale badge: a red tag, a label and nothing that moves."""
    tag(img, cx, cy, "SALE", RED, size)
def price(img, box, new, old=None, size=38):
    """Price button. On sale: old price struck through to its left inside the button row."""
    x0, y0, x1, y1 = box
    if old:
        d = ImageDraw.Draw(img); f = font(int(size * 0.8)); s = "R$%d" % old; w = d.textlength(s, font=f); cy = (y0 + y1) // 2
        text(d, (x0 + w / 2 + 4, cy), s, f, fill=(150, 130, 160), sw=0); d.line([x0, cy + 2, x0 + w + 8, cy - 6], fill=RED, width=5); x0 = int(x0 + w + 22)
    btn(img, (x0, y0, x1, y1), "R$%d" % new, YEL, None, size)
def frame(on, sub="Passes are yours to keep. Prices are in Robux."):
    img = panel("STORE", (230, 170, 40), "Hud_Store", sub)
    for i, (s, pic) in enumerate(RAIL):
        y = 146 + i * 96; card(img, (70, y, 280, y + 86), YEL if i == on else (255, 255, 255), INK, 20); paste(img, icon(pic, 56), 108, y + 43); label(img, (144, y + 43), s, 21, INK if i == on else SOFT)
    return img
def small(img, x, y, w, h, pic, name, line, new, old=None, owned=False):
    card(img, (x, y, x + w, y + h), (214, 240, 220) if owned else CREAM, (80, 170, 110) if owned else INK); t = h - 24; tile(img, (x + 12, y + 12, x + 12 + t, y + 12 + t), pic, (255, 226, 150), 4)
    tx = x + t + 28; label(img, (tx, y + 34), name, 28 if len(name) < 14 else 23); label(img, (tx, y + (68 if h >= 170 else 62)), line, 19, SOFT)
    if owned: paste(img, tick(44), x + w - 36, y + 36); tag(img, x + w - 110, y + h - 44, "YOURS", (84, 190, 120), 24); return
    if old: sale(img, x + 60, y + 18)
    price(img, (tx if h >= 170 else x + w - 250, y + h - 78, x + w - 16, y + h - 14), new, old, 32)
def featured():
    img = frame(0)
    card(img, (300, 146, 1264, 420), (255, 240, 200), (232, 170, 20)); tile(img, (316, 162, 558, 404), "Product_StarterBundle", (255, 226, 150), 4); label(img, (580, 196), "Starter Bundle", 46); label(img, (580, 240), "A head start for a new cafe. Once per player.", 21, SOFT)
    for j, (p, s) in enumerate((("Cat_Sprinkles", "Sprinkles the cat"), ("PotionFlask_BigTip", "10 Big Money"), ("PotionFlask_Swift", "5 Swift"), ("Hud_Tag", "Bakery sign style"))):
        x = 580 + (j % 2) * 236; y = 270 + (j // 2) * 62; tile(img, (x, y, x + 52, y + 52), p, (255, 255, 255), 2); label(img, (x + 62, y + 26), s, 21)
    btn(img, (1050, 300, 1244, 400), "R$99", YEL, None, 42)
    picks = (("Pass_Money2x", "2x Money", "All cafe money x2", 5, None), ("Pass_RoyalCat", "Royal Cat", "Earns like a Legendary", 299, 599), ("Pass_KingPack", "King Cat Pack", "Earns like a Mythical", 499, 999))
    for i, (p, name, line, new, old) in enumerate(picks):
        x = 300 + i * 325; card(img, (x, 436, x + 314, 716)); tile(img, (x + 14, 450, x + 134, 570), p, (255, 226, 150), 4); (sale(img, x + 62, 446) if old else None); label(img, (x + 146, 486), name, 27 if len(name) < 12 else 22); label(img, (x + 146, 524), "Yours to keep", 18, SOFT)
        label(img, (x + 157, 596), line, 21, SOFT, "mm"); price(img, (x + 20, 624, x + 294, 702), new, old, 38)
    return img
def cats():
    img = frame(1)
    rows = (("Product_StarterBundle", "Starter Bundle", "Sprinkles plus potions", 99, None, False), ("Pass_SecondBaitBowl", "Second Bait Bowl", "Lure 2 cats at once", 149, None, False), ("Pass_ExtraSlot", "Extra Slot", "One more cat can work", 75, 149, True),
            ("Pass_RoyalCat", "Royal Cat", "Earns like a Legendary", 299, 599, False), ("Pass_KingCat", "King Cat", "Earns like a Mythical", 399, 799, False), ("Pass_KingPack", "King Cat Pack", "King Cat plus Royal sign", 499, 999, False))
    for i, r in enumerate(rows): small(img, 300 + (i % 2) * 486, 146 + (i // 2) * 192, 478, 180, *r)
    return img
def passes():
    img = frame(2)
    card(img, (300, 146, 1264, 330), (255, 240, 200), (232, 170, 20)); label(img, (324, 190), "Money ladder", 30); label(img, (324, 226), "All your cafe's money, multiplied", 19, SOFT)
    for j, (p, s, st) in enumerate((("Pass_Money2x", "2x", "own"), ("Pass_Money3x", "3x", "next"), ("Pass_Money4x", "4x", "later"))):
        x = 324 + j * 150; tile(img, (x, 246, x + 72, 318), p, (214, 240, 220) if st == "own" else (255, 226, 150), 2); label(img, (x + 80, 270), s, 28)
        if st == "own": paste(img, tick(32), x + 100, 302)
        elif st == "later": label(img, (x + 80, 302), "R$25", 18, SOFT)
        if j < 2: label(img, (x + 128, 282), ">", 30, SOFT)
    label(img, (1010, 186), "Next step: 3x Money", 22, anchor="mm"); price(img, (850, 220, 1244, 310), 15, None, 42)
    rows = (("Pass_VIP", "VIP", "+10% money and a VIP tag", 25, None, False), ("Pass_GoldenPond", "Golden Pond", "Collect it from anywhere", 49, 99, False), ("Pass_Uniforms", "Uniform Styles", "New uniforms, +15% money", 75, 149, False), ("Pass_SignStylePack", "Sign Style Pack", "New looks for your sign", 79, None, True))
    for i, r in enumerate(rows): small(img, 300 + (i % 2) * 486, 346 + (i // 2) * 186, 478, 174, *r)
    return img
def potions():
    img = frame(3, "Potions are used from your Bag. Prices are in Robux.")
    card(img, (300, 146, 1264, 216), (255, 240, 214)); label(img, (324, 181), "In your bag now:", 22, SOFT); x = 520
    for p, n in (("PotionFlask_BigTip", 3), ("PotionFlask_Swift", 3), ("PotionFlask_Steady", 0)): tile(img, (x, 154, x + 54, 208), p, (255, 255, 255), 2); label(img, (x + 62, 181), "x%d" % n, 26); x += 150
    rows = (("Product_PotionXS", "Potion Pack XS", "2 Big Money", 5, 10, False), ("Product_PotionS", "Potion Pack S", "5 potions", 13, 25, False), ("Product_SteadyPawPack", "Steady Paw Pack", "Steady Paw", 13, 25, False),
            ("Product_PotionM", "Potion Pack M", "10 potions", 25, 49, False), ("Product_PotionL", "Potion Pack L", "22 potions", 49, 99, False))
    for i, r in enumerate(rows): small(img, 300 + (i % 2) * 486, 232 + (i // 2) * 164, 478, 154, *r)
    return img
if __name__ == "__main__":
    sheet("Store rework with the Sale badge (#3572, order #3562)   phone size, today on the left, new on the right, nothing built yet",
          (("Store", featured, "Featured"), ("StoreCatsBowl", cats, "Cats"), ("StorePasses", passes, "Passes"), ("StorePotions", potions, "Potions")),
          "store-rework-3572.png", foot="Sale badge: a red SALE tag, the real old price struck through, the new price on the button. No timer, no flashing. Only items that have not sold yet are halved (list on #3572); the rest keep their price and get no tag.")

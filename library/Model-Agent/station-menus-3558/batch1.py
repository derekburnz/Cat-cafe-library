"""Station menu mocks, batch 1 (#3558): Upgrades, Bait bowl, Rank up, Golden Fish Market, Day Cart, Mystery Market."""
from PIL import Image, ImageDraw
from kit import *
def upgrades():
    img = panel("UPGRADES", (255, 110, 110), "Hud_Upgrades", "Tier 3 · Busy Cafe")
    chip(img, (930, 44, 1170, 98), "$1.23B", pic="Coins", size=34)
    tab(img, (70, 146, 300, 206), "CAFE", True, "Hud_MyCafe"); tab(img, (320, 146, 550, 206), "STAFF", False, "Hud_RoleBarista")
    items = (("Hud_Tables", "Tables", 3, 6, "Seats more customers", "$10K", True), ("Hud_Espresso", "Espresso machine", 3, 7, "More money from every cat", "$550K", True),
             ("Net_L2", "Net", 2, 4, "Catch from further away", "$25K", True), ("Hud_LuckyCat", "Lucky Cat", 3, 5, "More luck on every catch", "$4.2M", True))
    for i, (pic, name, a, b, line, price, ok) in enumerate(items):
        x = 70 + (i % 2) * 604; y = 234 + (i // 2) * 244; card(img, (x, y, x + 590, y + 226))
        tile(img, (x + 12, y + 12, x + 172, y + 214), pic); label(img, (x + 190, y + 40), name, 40); stars(img, x + 190, y + 86, a, b)
        label(img, (x + 190, y + 126), line, 26, (120, 90, 140)); btn(img, (x + 330, y + 150, x + 574, y + 206), price, GREEN, "Coins", 34)
    return img
def bait():
    img = panel("FANCY BOWL", (90, 200, 180), "Hud_Bait", "Put food in and a cat comes to your door")
    card(img, (70, 150, 470, 716), (255, 240, 214)); tile(img, (110, 170, 430, 420), "Hud_Plate", (255, 226, 150), 30)
    label(img, (270, 458), "BOWL IS EMPTY", 40, anchor="mm", p=LUCK); chip(img, (100, 494, 440, 546), "A cat comes by in 9 min", (150, 110, 200), size=26)
    btn(img, (100, 584, 440, 688), "REFILL", GREEN, "Salmon", 48)
    rows = (("Salmon", "Salmon", "EPIC", (176, 100, 230), 3), ("Tuna", "Tuna", "RARE", (63, 143, 224), 6), ("Kibble", "Kibble", "COMMON", (140, 146, 152), 12))
    for i, (pic, name, rar, col, n) in enumerate(rows):
        y = 150 + i * 192; card(img, (500, y, 1264, y + 174), edge=col); tile(img, (512, y + 12, 662, y + 162), pic, shade(col, 1.5))
        label(img, (684, y + 54), name, 46); tag(img, 684 + 60 + (40 if rar == "COMMON" else 0), y + 116, rar, col); label(img, (990, y + 54), "You have %d" % n, 28, (120, 90, 140), "rm")
        d = ImageDraw.Draw(img); d.ellipse([1010, y + 52, 1080, y + 122], fill=INK); d.ellipse([1016, y + 58, 1074, y + 116], fill=(110, 180, 255)); text(d, (1045, y + 88), "i", font(40, LUCK))
        btn(img, (1100, y + 46, 1250, y + 122), "USE", GREEN, None, 40)
    return img
def rankup():
    img = panel("RANK UP", (255, 196, 60), trophy(86), "Tier 3 · Busy Cafe")
    card(img, (70, 146, 640, 716), (255, 240, 214)); label(img, (96, 182), "NEXT", 26, (150, 90, 150)); label(img, (96, 224), "Tier 4 · Famous Cafe", 44)
    for i, (pic, s) in enumerate((("Coins", "$16.8M coins"), ("Hud_Cats", "22 different cats"), ("Cat_KingCroissant", "One Mythical cat or better"))):
        y = 268 + i * 106; card(img, (92, y, 618, y + 88), (214, 240, 220), (80, 170, 110), 20); tile(img, (100, y + 8, 172, y + 80), pic, (255, 255, 255), 8)
        label(img, (190, y + 44), s, 32); paste(img, tick(56), 576, y + 44)
    btn(img, (92, 600, 618, 694), "RANK UP", GREEN, "Coins", 46, sub="$16.8M")
    label(img, (676, 172), "IT OPENS", 34, (255, 255, 255), p=LUCK)
    opens = (("Crate_Woods", "The Woods", "New area"), ("Pass_GoldenPond", "Fish Pond", "New station"), ("Hud_RoleWaiter", "2 more role slots", "8 in all"), ("Coins", "Money x1.75", "From every cat"))
    for i, (pic, a, b) in enumerate(opens):
        x = 670 + (i % 2) * 302; y = 204 + (i // 2) * 196; card(img, (x, y, x + 288, y + 178)); tile(img, (x + 84, y + 10, x + 204, y + 104), pic, (255, 226, 150), 10)
        label(img, (x + 144, y + 126), a, 30, anchor="mm"); label(img, (x + 144, y + 156), b, 22, (120, 90, 140), "mm")
    btn(img, (670, 610, 1264, 694), "SEE THE PERKS", (110, 180, 255), None, 36)
    return img
def market():
    img = panel("GOLDEN FISH MARKET", (255, 176, 60), "GoldenFish", "Every crate shows its odds")
    chip(img, (960, 44, 1170, 98), "1,234", pic="GoldenFish", size=34)
    tab(img, (70, 146, 330, 206), "CRATES", True, "Market_Crates"); tab(img, (350, 146, 760, 206), "TREATS AND PERKS", False, "Market_Treats")
    for i, (pic, name, tier, have) in enumerate((("Crate_Alley", "Alley Crate", 1, 1), ("Crate_Park", "Park Crate", 2, 0), ("Crate_Neighbourhood", "Neighbourhood Crate", 3, 0))):
        x = 70 + i * 402; card(img, (x, 232, x + 388, 716)); tile(img, (x + 94, 246, x + 294, 420), pic, (214, 232, 255), 16)
        tag(img, x + 60, 262, "TIER %d" % tier, (84, 190, 120), 22)
        if have: tag(img, x + 330, 262, "x%d" % have, (255, 110, 150), 24)
        label(img, (x + 194, 450), name, 34, anchor="mm"); label(img, (x + 194, 488), "Epic or better in %d more crates" % (8 if i == 0 else 20), 21, (120, 90, 140), "mm")
        chip(img, (x + 124, 516, x + 264, 560), "ODDS", (110, 180, 255), size=26)
        if have: btn(img, (x + 14, 592, x + 184, 690), "OPEN", GREEN, None, 38)
        else: btn(img, (x + 14, 592, x + 184, 690), "40", YEL, "GoldenFish", 38, sub="BUY 1")
        btn(img, (x + 204, 592, x + 374, 690), "180", YEL, "GoldenFish", 38, sub="BUY 5")
    return img
def daycart():
    img = panel("DAY CART", (255, 150, 90), "Hud_CornerShop", "Coins only")
    chip(img, (930, 44, 1170, 98), "$1.23B", pic="Coins", size=34)
    tab(img, (70, 146, 320, 206), "POTIONS", True, "Hud_Potions"); tab(img, (340, 146, 600, 206), "CAT FOOD", False, "Kibble"); tab(img, (620, 146, 840, 206), "BAIT", False, "Hud_Bait")
    btn(img, (1040, 142, 1264, 202), "BUY ALL", YEL, None, 32)
    for i, (pic, name, line, left, price) in enumerate((("PotionFlask_Swift", "Swift Potion", "+4 walk speed for 10 min", "2 LEFT", "$2,400"), ("PotionFlask_Steady", "Steady Paw Potion", "Easier catch circles for 10 min", None, None))):
        x = 70 + i * 604; card(img, (x, 234, x + 590, 716), CREAM if price else (232, 226, 236)); tile(img, (x + 170, 250, x + 420, 480), pic, (226, 214, 255) if price else (214, 208, 220), 24)
        if left: tag(img, x + 500, 276, left, (255, 110, 150), 24)
        label(img, (x + 295, 516), name, 40, anchor="mm"); label(img, (x + 295, 556), line, 26, (120, 90, 140), "mm"); label(img, (x + 295, 588), "Goes into your potion bag", 22, (150, 130, 160), "mm")
        if price: btn(img, (x + 150, 616, x + 440, 692), price, GREEN, "Coins", 40)
        else: btn(img, (x + 150, 616, x + 440, 692), "SOLD OUT", off=True, size=36)
    return img
def mystery():
    img = panel("MYSTERY MARKET", (80, 170, 200), "Hud_MysteryMarket", "Juniper's cart")
    chip(img, (980, 44, 1170, 98), "350", pic="GoldenFish", size=34)
    card(img, (70, 146, 700, 716), (255, 240, 200), (255, 196, 60)); tile(img, (150, 190, 620, 470), "Hud_LongNet", (255, 255, 255), 30)
    tag(img, 150, 176, "SALE!", (232, 52, 72), 34); label(img, (385, 506), "Long Net", 48, anchor="mm"); label(img, (385, 548), "Your net reaches a stud further", 26, (120, 90, 140), "mm")
    d = ImageDraw.Draw(img); text(d, (250, 640), "320", font(44, LUCK), fill=(160, 140, 160)); d.line([208, 644, 294, 632], fill=(232, 52, 72), width=7)
    label(img, (250, 688), "On sale this week", 22, (120, 90, 140), "mm"); btn(img, (350, 596, 676, 692), "240", GREEN, "GoldenFish", 50)
    card(img, (730, 146, 1264, 300)); tile(img, (744, 160, 870, 286), Image.new("RGBA", (10, 10), (0, 0, 0, 0)), (200, 180, 255)); text(ImageDraw.Draw(img), (807, 226), "?", font(84, LUCK), sw=8)
    label(img, (892, 204), "Next week's sale", 34); label(img, (892, 246), "is a mystery", 34)
    label(img, (736, 348), "ALWAYS ON THE SHELF", 30, (255, 255, 255), p=LUCK)
    for i, (pic, name, line, price) in enumerate((("Hud_BigBackpack", "Backpack", "Carry 2 cats", "400"), ("Hud_LongNet", "Long Net", "On sale now", "240"))):
        y = 380 + i * 172; card(img, (730, y, 1264, y + 154)); tile(img, (742, y + 12, 872, y + 142), pic); label(img, (892, y + 54), name, 38); label(img, (892, y + 98), line, 24, (120, 90, 140))
        btn(img, (1080, y + 40, 1250, y + 112), price, YEL, "GoldenFish", 36)
    return img
NEW = (("Upgrades", upgrades, "Upgrade Shop"), ("Bait", bait, "Bait bowl"), ("RankUp", rankup, "Rank up"), ("Market", market, "Golden Fish Market"), ("CornerShop", daycart, "Day Cart"), ("MysteryMarket", mystery, "Mystery Market"))
if __name__ == "__main__":
    k = 0.6; fw, fh = int(W * k), int(H * k); gap = 24; pw = fw * 2 + gap; colw = pw + 70
    sh = Image.new("RGB", (colw * 2 + 50, 130 + 3 * (fh + 120) + 60), (245, 236, 226)); d = ImageDraw.Draw(sh)
    text(d, (50, 54), "Station menus, batch 1 (#3558)   phone size, today on the left, new on the right, nothing built yet", font(46), fill=INK, anchor="lm")
    for i, (scene, fn, name) in enumerate(NEW):
        x = 50 + (i % 2) * colw; y = 120 + (i // 2) * (fh + 120)
        old = Image.open("../ug/%s.png" % scene).convert("RGB").resize((fw, fh), Image.LANCZOS); new = fn().convert("RGB"); new.save("new_%s.png" % scene); new = new.resize((fw, fh), Image.LANCZOS)
        for j, im in enumerate((old, new)):
            fx = x + j * (fw + gap); d.rounded_rectangle([fx - 8, y - 8, fx + fw + 8, y + fh + 8], 22, fill=(30, 20, 40)); sh.paste(im, (fx, y))
        text(d, (x + pw / 2, y + fh + 50), "%d  %s" % (i + 1, name), font(44), fill=INK)
        text(d, (x + 60, y + fh + 50), "today", font(28), fill=(130, 100, 120)); text(d, (x + pw - 60, y + fh + 50), "new", font(28), fill=(60, 150, 90))
    text(d, (50, sh.height - 40), "Names, prices and counts follow today's menus where they show; the rest are examples. Same rules as the arcade mock: title band, picture cards, chunky buttons, 56 px touch size.", font(28), fill=INK, anchor="lm")
    sh.save("station-menus-batch1-3558.png"); print("ok", sh.size)

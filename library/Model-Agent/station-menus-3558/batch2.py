"""Station menu mocks, batch 2 (#3558): Spin Wheel, Codes Cat, Night Market, Daily Treat, Quests, Feedback stand."""
import math
from PIL import Image, ImageDraw
from kit import *
def spin():
    img = panel("SPIN WHEEL", (255, 120, 170), "Spin", "Every prize shows its odds"); d = ImageDraw.Draw(img)
    cx, cy, R = 380, 440, 270
    d.ellipse([cx - R - 22, cy - R - 22, cx + R + 22, cy + R + 22], fill=INK); d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill=(255, 206, 70))
    segs = (("Coins", "+11.8M", (255, 236, 170)), ("Coins", "+59.2M", (170, 230, 210)), ("GoldenFish", "3 fish", (200, 180, 255)), ("Coins", "+177M", (255, 190, 210)),
            ("Caviar", "Caviar", (170, 215, 255)), ("Crate_Classic", "Crate", (255, 214, 150)), ("PotionFlask_Lucky", "Potion", (190, 240, 180)), ("Crate_Classic_Gold", "Gold crate", (255, 226, 110)))
    n = len(segs)
    for i, (pic, lab, col) in enumerate(segs):
        a0 = -90 - 180 / n + i * 360 / n; d.pieslice([cx - R, cy - R, cx + R, cy + R], a0, a0 + 360 / n, fill=col, outline=INK, width=5)
    for i, (pic, lab, col) in enumerate(segs):
        a = math.radians(-90 + i * 360 / n); paste(img, icon(pic, 84), cx + R * 0.66 * math.cos(a), cy + R * 0.66 * math.sin(a) - 12)
        text(ImageDraw.Draw(img), (cx + R * 0.66 * math.cos(a), cy + R * 0.66 * math.sin(a) + 44), lab, font(22), sw=4)
    d = ImageDraw.Draw(img); d.ellipse([cx - 54, cy - 54, cx + 54, cy + 54], fill=INK); d.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill=(255, 150, 190)); paste(img, icon("Arcade_Paw", 60), cx, cy)
    d = ImageDraw.Draw(img); d.polygon([(cx - 34, cy - R - 40), (cx + 34, cy - R - 40), (cx, cy - R + 26)], fill=(255, 90, 110), outline=INK, width=6)
    card(img, (720, 150, 1264, 716), (255, 240, 214)); chip(img, (860, 180, 1124, 250), "3 SPINS", (150, 110, 200), pic="Spin", size=38)
    btn(img, (760, 290, 1224, 440), "SPIN!", GREEN, "Spin", 80)
    btn(img, (760, 486, 1224, 572), "USE ALL 3", YEL, None, 40); btn(img, (760, 612, 1224, 690), "ODDS", (110, 180, 255), None, 36)
    return img
def codes():
    img = panel("CODES CAT", (255, 196, 60), "Hud_Codes", "New codes come with updates and in our group"); d = ImageDraw.Draw(img)
    card(img, (70, 150, 900, 262), (255, 255, 255)); label(img, (104, 206), "Type a code", 44, (170, 150, 180)); btn(img, (930, 152, 1264, 252), "REDEEM", GREEN, None, 48)
    card(img, (70, 300, 1264, 500), (214, 240, 220), (80, 170, 110)); paste(img, tick(72), 130, 400); label(img, (190, 350), "CODE REDEEMED!", 40, p=LUCK)
    x = prize(img, 190, 396, "Coins", "$59.2M", 84); x = prize(img, x + 10, 396, "GoldenFish", "x25", 84); prize(img, x + 10, 396, "PotionFlask_Lucky", "x3", 84)
    label(img, (76, 548), "CODES YOU'VE USED", 30, (255, 255, 255), p=LUCK)
    for i, s in enumerate(("WELCOME", "MYSTICPOOL")):
        card(img, (70 + i * 420, 580, 470 + i * 420, 690)); paste(img, tick(50), 120 + i * 420, 635); label(img, (160 + i * 420, 635), s, 36)
    return img
def night():
    img = panel("NIGHT MARKET", (90, 80, 190), "Hud_NightMarket", "Rare foods for your bait bowl, sold only at night")
    chip(img, (820, 44, 1170, 98), "Here until sunrise", (60, 40, 110), size=28)
    items = (("StarTreat", "Star Treat", "MYTHICAL", (255, 90, 130), "2 in stock", "$2.5M", True), ("MoonMilk", "Moon Milk", "LEGENDARY", (232, 170, 20), "None this time", None, False), ("Caviar", "Caviar", "EPIC", (176, 100, 230), "3 in stock", "$600K", True))
    for i, (pic, name, rar, col, stock, price, ok) in enumerate(items):
        x = 70 + i * 402; card(img, (x, 150, x + 388, 620), CREAM if ok else (232, 226, 236), col); tile(img, (x + 84, 166, x + 304, 370), pic, shade(col, 1.45) if ok else (214, 208, 220), 20)
        label(img, (x + 194, 404), name, 40, anchor="mm"); tag(img, x + 194, 452, rar, col, 24); label(img, (x + 194, 498), stock, 26, (120, 90, 140), "mm")
        if ok: btn(img, (x + 60, 526, x + 328, 600), price, GREEN, "Coins", 38)
        else: btn(img, (x + 60, 526, x + 328, 600), "NONE", off=True, size=36)
    btn(img, (420, 644, 914, 714), "BUY ALL", YEL, None, 38)
    return img
def treat():
    img = panel("DAILY TREAT", (255, 130, 150), "Hud_Rewards", "A stamp for each day you play. Missing a day loses nothing")
    days = ((("Coins", "$14.8M"), ("Sardines", "x2")), (("GoldenFish", "x10"), ("Spin", "x1")), (("Coins", "$29.6M"), ("Kibble", "x1")), (("Spin", "x1"), ("Crate_Classic", "x1")),
            (("Coins", "$44.4M"), ("Kibble", "x1")), (("GoldenFish", "x5"), ("PotionFlask_Swift", "x1")), (("GoldenFish", "x30"), ("StarTreat", "x1"), ("Crate_Classic_Gold", "x1")))
    for i, ps in enumerate(days):
        if i < 4: x, y, w = 70 + i * 302, 150, 288
        elif i < 6: x, y, w = 70 + (i - 4) * 302, 440, 288
        else: x, y, w = 674, 440, 590
        done, nxt, best = i < 2, i == 2, i == 6
        card(img, (x, y, x + w, y + 272), (214, 240, 220) if done else (255, 240, 200) if best else CREAM, (80, 170, 110) if done else YEL if (nxt or best) else INK)
        label(img, (x + 20, y + 34), "DAY %d" % (i + 1) + ("  BEST DAY" if best else ""), 30, p=LUCK)
        if best:
            px = x + 20
            for (pic, amt) in ps: px = prize(img, px, y + 76, pic, amt, 96)
        else:
            for j, (pic, amt) in enumerate(ps): prize(img, x + 30, y + 58 + j * 68, pic, amt, 60)
        if done: paste(img, tick(60), x + w - 46, y + 38); label(img, (x + w / 2, y + 232), "Stamped", 28, (60, 140, 90), "mm")
        elif nxt: btn(img, (x + 24, y + 200, x + w - 24, y + 254), "CLAIM", GREEN, None, 34)
        else: label(img, (x + w / 2, y + 232), "The biggest treat" if best else "Coming up", 24, (150, 130, 160), "mm")
    return img
def quests():
    img = panel("QUESTS", (255, 196, 60), "Hud_Quests", "Fresh quests every day and week")
    tab(img, (70, 146, 290, 206), "DAILY", True); badge(img, 286, 150, 1); tab(img, (310, 146, 560, 206), "WEEKLY", False); badge(img, 556, 150, 1); tab(img, (580, 146, 960, 206), "ACHIEVEMENTS", False); badge(img, 956, 150, 2)
    btn(img, (1010, 142, 1264, 202), "CLAIM ALL", GREEN, None, 32)
    card(img, (70, 234, 1264, 330), (255, 240, 200), YEL); label(img, (96, 282), "ALL DONE BONUS", 32, p=LUCK); x = prize(img, 400, 250, "GoldenFish", "x6", 64); x = prize(img, x, 250, "PotionFlask_Lucky", "x1", 64); prize(img, x, 250, "PotionFlask_Swift", "x1", 64)
    chip(img, (1040, 256, 1240, 308), "2 of 4 done", (150, 110, 200), size=26)
    rows = (("Hud_Cats", "Catch 12 cats", 12, 12, True), ("Hud_Tag", "Rescue 5 stuck cats", 2, 5, False))
    for i, (pic, name, a, b, done) in enumerate(rows):
        y = 356 + i * 186; card(img, (70, y, 1264, y + 168), (214, 240, 220) if done else CREAM, (80, 170, 110) if done else INK); tile(img, (84, y + 14, 224, y + 154), pic)
        label(img, (248, y + 44), name, 40); bar(img, (248, y + 84, 648, y + 116), a / b, GREEN if done else (110, 180, 255), "%d / %d" % (a, b))
        x = prize(img, 690, y + 62, "Coins", "$8.88M", 64); prize(img, x, y + 62, "GoldenFish", "x1", 64)
        if done: btn(img, (1050, y + 44, 1244, y + 124), "CLAIM", GREEN, None, 40)
        else: btn(img, (1050, y + 44, 1244, y + 124), "SWAP", (110, 180, 255), None, 36)
    return img
def feedback():
    img = panel("FEEDBACK", (110, 170, 255), "Hud_Feedback", "Read by the people making the game"); d = ImageDraw.Draw(img)
    label(img, (76, 172), "What happened, and what were you doing right before?", 30, (255, 255, 255))
    for i, (s, col, on) in enumerate((("BUG", (255, 120, 120), True), ("STUCK", (255, 190, 90), False), ("IDEA", (255, 226, 90), False))):
        chunky(img, (70 + i * 250, 206, 300 + i * 250, 276), col if on else (236, 226, 240), r=22, lip=8 if on else 4, out=6); text(ImageDraw.Draw(img), (185 + i * 250, 244 if on else 242), s, font(34, LUCK), fill=(255, 255, 255) if on else (120, 96, 150), sw=5 if on else 0)
    card(img, (70, 310, 1264, 560), (255, 255, 255)); label(img, (100, 352), "I was carrying a cat home when...", 34, (150, 130, 160)); label(img, (1240, 532), "0 / 500", 24, (150, 130, 160), "rm")
    label(img, (76, 600), "Please don't type passwords or personal info", 26, (255, 255, 255))
    btn(img, (70, 630, 520, 708), "CANCEL", (236, 226, 240), None, 38); btn(img, (700, 624, 1264, 708), "SEND", GREEN, None, 46)
    return img
if __name__ == "__main__":
    sheet("Station menus, batch 2 (#3558)   phone size, today on the left, new on the right, nothing built yet",
          (("Spin", spin, "Spin Wheel"), ("CodesPrize", codes, "Codes Cat"), ("DealerNight", night, "Night Market"), ("DailyTreat", treat, "Daily Treat"), ("Quests", quests, "Quests"), ("Feedback", feedback, "Feedback stand")),
          "station-menus-batch2-3558.png")

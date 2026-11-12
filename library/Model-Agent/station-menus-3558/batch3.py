"""Station menu mocks, batch 3 (#3558): Mystic Pool, Oasis Spa, Relic Museum, Cat Cannon, Yard Sale, Tip Jar."""
from PIL import Image, ImageDraw
from kit import *
RAR = (("COMMON 55%", (154, 160, 166)), ("UNCOMMON 28%", (76, 175, 80)), ("RARE 12%", (63, 143, 224)), ("LEGENDARY 4%", (232, 170, 20)), ("MYTHIC 1%", (176, 79, 224)))
def lock(s):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = max(4, s // 16)
    d.arc([s * .26, s * .06, s * .74, s * .6], 180, 360, fill=INK, width=o * 3); d.arc([s * .26 + o, s * .06 + o, s * .74 - o, s * .6 - o], 180, 360, fill=(200, 200, 210), width=o)
    d.rounded_rectangle([s * .14, s * .38, s * .86, s * .94], s * .1, fill=(255, 206, 70), outline=INK, width=o); d.ellipse([s * .43, s * .56, s * .57, s * .7], fill=INK)
    return im
def pool():
    img = panel("MYSTIC POOL", (150, 110, 240), "PotionFlask_Lucky", "Sage Sorrel gives each cat one trait")
    chip(img, (760, 44, 960, 98), "1 token", (60, 40, 110), size=28); chip(img, (980, 44, 1170, 98), "34", pic="GoldenFish", size=34)
    card(img, (70, 150, 400, 560)); tile(img, (100, 166, 370, 400), "Cat_Sprinkles", (226, 214, 255), 20); label(img, (235, 432), "Sir Whiskerton Fluff", 30, anchor="mm"); label(img, (235, 468), "Lv 11 · Working", 24, (120, 90, 140), "mm")
    btn(img, (96, 494, 374, 546), "CHANGE CAT", (110, 180, 255), None, 28)
    card(img, (430, 150, 1264, 440), (255, 240, 200), (232, 170, 20)); tag(img, 560, 190, "LEGENDARY", (232, 170, 20), 28); label(img, (460, 250), "Golden Whiskers", 54)
    for i, (pic, s) in enumerate((("Coins", "+18% this cat's income"), ("Hud_Tables", "+6% rich visitor rate"))):
        tile(img, (460, 296 + i * 68, 520, 356 + i * 68), pic, (255, 255, 255), 6); label(img, (540, 326 + i * 68), s, 32)
    btn(img, (430, 470, 960, 566), "RE-ROLL", GREEN, None, 46, sub="1 TRAIT TOKEN"); btn(img, (990, 478, 1264, 558), "ODDS", (110, 180, 255), None, 36)
    x = 70
    for s, col in RAR:
        w = int(ImageDraw.Draw(img).textlength(s, font=font(22, LUCK))) + 34; chip(img, (x, 588, x + w, 630), s, col, size=22); x += w + 14
    label(img, (76, 692), "Each trait inside a rarity is equally likely", 24, (255, 255, 255)); btn(img, (900, 648, 1264, 714), "COLLECT TOKEN", YEL, None, 30)
    return img
def spa():
    img = panel("OASIS SPA", (90, 170, 255), "Hud_Drop", "A level for every hour of rest")
    chip(img, (960, 44, 1170, 98), "1,234", pic="GoldenFish", size=34)
    x = 70; card(img, (x, 150, x + 388, 560), (214, 240, 220), (80, 170, 110)); tile(img, (x + 94, 166, x + 294, 350), "Cat_MapleMuffin", (255, 255, 255), 16)
    label(img, (x + 194, 384), "Ninja Cat", 38, anchor="mm"); label(img, (x + 194, 424), "Level 15, soaking", 26, (120, 90, 140), "mm"); chip(img, (x + 74, 458, x + 314, 510), "+3 levels ready", (84, 190, 120), size=26); label(img, (x + 194, 536), "Next level in 49 min", 22, (120, 90, 140), "mm")
    x = 472; card(img, (x, 150, x + 388, 560)); d = ImageDraw.Draw(img); d.rounded_rectangle([x + 94, 166, x + 294, 350], 18, fill=(236, 226, 240)); text(d, (x + 194, 256), "+", font(150, LUCK), fill=(190, 170, 210))
    label(img, (x + 194, 384), "Slot 2 is empty", 34, anchor="mm"); label(img, (x + 194, 422), "Room for one more cat", 24, (120, 90, 140), "mm"); btn(img, (x + 54, 456, x + 334, 536), "ADD A CAT", GREEN, None, 36)
    x = 874; card(img, (x, 150, x + 390, 560), (232, 226, 236)); tile(img, (x + 94, 166, x + 294, 350), lock(150), (214, 208, 220), 20)
    label(img, (x + 195, 384), "Slot 3", 34, anchor="mm"); label(img, (x + 195, 422), "Open it to rest 3 cats", 24, (120, 90, 140), "mm"); btn(img, (x + 54, 456, x + 334, 536), "250", YEL, "GoldenFish", 40)
    btn(img, (330, 594, 1004, 690), "COLLECT +3 LEVELS", GREEN, None, 48); label(img, (667, 718), "A cat soaks up a level an hour, up to 24, while you play or are away", 20, (255, 255, 255), "mm")
    return img
def museum():
    img = panel("RELIC MUSEUM", (90, 190, 170), "Hud_Collector", "Give a copy of a cat to fill its exhibit")
    tab(img, (70, 146, 420, 206), "ALLEYWAY 2/10", True); tab(img, (440, 146, 690, 206), "PARK 0/10", False); tab(img, (710, 146, 960, 206), "MORE HALLS", False); btn(img, (1010, 142, 1264, 202), "AUTO FILL", GREEN, None, 32)
    ex = (("Cat_Sprinkles", "Tabby", "given"), (None, "???", "none"), ("Cat_MapleMuffin", "Ginger", "ready"), (None, "???", "none"), ("Cat_DuchessMarzipan", "Garbage Bag Cat", "ready"),
          ("Cat_KingCroissant", "Alley King", "given"), (None, "???", "none"), (None, "???", "none"), (None, "???", "none"), (None, "???", "none"))
    for i, (pic, name, st) in enumerate(ex):
        x = 70 + (i % 5) * 241; y = 234 + (i // 5) * 214; card(img, (x, y, x + 228, y + 198), (214, 240, 220) if st == "given" else CREAM if st == "ready" else (232, 226, 236), (80, 170, 110) if st == "given" else YEL if st == "ready" else INK)
        if pic: tile(img, (x + 54, y + 10, x + 174, y + 120), pic, (255, 255, 255), 8)
        else:
            d = ImageDraw.Draw(img); d.rounded_rectangle([x + 54, y + 10, x + 174, y + 120], 18, fill=(214, 208, 220)); text(d, (x + 114, y + 66), "?", font(80, LUCK), fill=(170, 160, 180))
        label(img, (x + 114, y + 138), name, 24 if len(name) < 12 else 19, anchor="mm")
        if st == "given": paste(img, tick(48), x + 196, y + 30); label(img, (x + 114, y + 174), "On show", 20, (60, 140, 90), "mm")
        elif st == "ready": tag(img, x + 114, y + 176, "GIVE A COPY", (84, 190, 120), 16)
        else: label(img, (x + 114, y + 174), "Not found yet", 20, (150, 130, 160), "mm")
    chip(img, (70, 668, 560, 716), "2 of 70 exhibits · +0% tips", (60, 40, 110), size=24); label(img, (600, 692), "Each finished hall gives +5% tips forever", 24, (255, 255, 255))
    return img
def cannon():
    img = panel("CAT CANNON", (90, 200, 180), "Hud_Cannon", "Pick where to fly")
    areas = (("Crate_Alley", "Alleyway", 5, 0), ("Crate_Park", "Park", 5, 0), ("Crate_Neighbourhood", "Neighbourhood", 5, 0), ("Crate_Woods", "Woods", 0, 4), ("Crate_Sewer", "Sewer", 0, 5), ("Crate_Desert", "Desert", 0, 6))
    for i, (pic, name, n, tier) in enumerate(areas):
        x = 70 + (i % 3) * 402; y = 150 + (i // 3) * 288; card(img, (x, y, x + 388, y + 270), CREAM if not tier else (232, 226, 236)); tile(img, (x + 12, y + 12, x + 150, y + 150), pic, (214, 232, 255) if not tier else (214, 208, 220), 12)
        label(img, (x + 168, y + 48), name, 34)
        if not tier: bar(img, (x + 168, y + 92, x + 368, y + 122), n / 10, (110, 180, 255), "%d / 10 cats" % n); btn(img, (x + 24, y + 174, x + 364, y + 250), "LAUNCH", GREEN, "Hud_Cannon", 40)
        else: label(img, (x + 168, y + 104), "New cats wait here", 22, (120, 90, 140)); paste(img, lock(60), x + 80, y + 212); chip(img, (x + 130, y + 186, x + 350, y + 238), "Opens at Tier %d" % tier, (150, 110, 200), size=24)
    return img
def yard():
    img = panel("YARD SALE", (255, 120, 170), "Hud_YardSale", "A free crate every day")
    chip(img, (960, 44, 1170, 98), "1,234", pic="GoldenFish", size=34)
    card(img, (70, 150, 700, 716), (255, 240, 200), YEL); tile(img, (190, 170, 580, 470), "Crate_Park", (214, 232, 255), 30); tag(img, 160, 180, "FREE", (84, 190, 120), 34)
    label(img, (385, 510), "Park Crate", 50, anchor="mm"); label(img, (385, 554), "Worth 40 golden fish at the Market", 26, (120, 90, 140), "mm"); btn(img, (150, 600, 620, 692), "TAKEN TODAY", off=True, size=40)
    card(img, (730, 150, 1264, 340), (214, 240, 220), (80, 170, 110)); paste(img, tick(80), 800, 245); label(img, (860, 222), "You took today's crate", 32); label(img, (860, 266), "A new one comes tomorrow", 26, (120, 90, 140))
    card(img, (730, 370, 1264, 560)); tile(img, (744, 384, 906, 546), "Market_Crates"); label(img, (926, 440), "Taken crates open free", 30); label(img, (926, 482), "at the Golden Fish Market", 30)
    btn(img, (730, 600, 1264, 692), "ODDS", (110, 180, 255), None, 40)
    return img
def tipjar():
    img = panel("TIP JAR", (255, 150, 80), "Hud_Rewards", "Free gifts for playing. They start again when you leave")
    card(img, (70, 146, 960, 230), (255, 240, 214)); label(img, (96, 172), "Played 25:07", 28); chip(img, (700, 160, 940, 216), "4 gifts ready", (84, 190, 120), size=26); bar(img, (96, 194, 670, 218), 0.5, (255, 150, 80))
    btn(img, (990, 146, 1264, 226), "CLAIM ALL", GREEN, None, 36)
    gifts = (("2 min", "Coins", "$2.96M", "done"), ("5 min", "GoldenFish", "x5", "ready"), ("10 min", "Coins", "$5.92M", "ready"), ("15 min", "GoldenFish", "x5", "ready"),
             ("20 min", "Coins", "$8.88M", "ready"), ("30 min", "Spin", "x5", "wait"), ("40 min", "Coins", "$11.8M", "wait"), ("50 min", "GoldenFish", "x10", "wait"))
    for i, (t, pic, amt, st) in enumerate(gifts):
        x = 70 + (i % 4) * 302; y = 258 + (i // 4) * 232; card(img, (x, y, x + 288, y + 214), (214, 240, 220) if st == "done" else CREAM if st == "ready" else (232, 226, 236), (80, 170, 110) if st != "wait" else INK)
        chip(img, (x + 14, y + 14, x + 130, y + 54), t, (150, 110, 200), size=22); prize(img, x + 30, y + 66, pic, amt, 76)
        if st == "done": paste(img, tick(50), x + 250, y + 36); label(img, (x + 144, y + 180), "Claimed", 26, (60, 140, 90), "mm")
        elif st == "ready": btn(img, (x + 24, y + 152, x + 264, y + 198), "CLAIM", GREEN, None, 30)
        else: label(img, (x + 144, y + 180), "Keep playing", 24, (150, 130, 160), "mm")
    return img
if __name__ == "__main__":
    sheet("Station menus, batch 3 (#3558)   phone size, today on the left, new on the right, nothing built yet",
          (("MysticPool", pool, "Mystic Pool"), ("OasisSpa", spa, "Oasis Spa"), ("RelicMuseum", museum, "Relic Museum"), ("Cannon", cannon, "Cat Cannon"), ("YardSale", yard, "Yard Sale"), ("TipJar", tipjar, "Tip Jar")),
          "station-menus-batch3-3558.png")

"""Station menu mocks, batch 4 (#3558): My Cats, Index, Decor, Bag, Trade, Settings, Store, Cafe Pass."""
from PIL import Image, ImageDraw
from kit import *
from batch3 import lock
BLUE = (110, 180, 255); PURP = (150, 110, 200); SOFT = (120, 90, 140); OFF = (232, 226, 236)
RC = {"Common": (154, 160, 166), "Uncommon": (76, 175, 80), "Rare": (63, 143, 224), "Epic": (176, 79, 224), "Legendary": (232, 170, 20)}
CATS = (("Cat_Sprinkles", "Ninja Cat", 15, "$62/s", "Rare"), ("Cat_MapleMuffin", "Taxi Cat", 14, "$75/s", "Epic"), ("Cat_DuchessMarzipan", "Garbage Bag Cat", 13, "$56/s", "Legendary"),
        ("Cat_KingCroissant", "Snow", 16, "$75/s", "Rare"), ("Cat_MapleMuffin", "Ginger", 12, "$25/s", "Common"), ("Cat_Sprinkles", "Sir Whiskerton", 11, "$18/s", "Uncommon"))
def cats():
    img = panel("MY CATS", (90, 150, 240), "Hud_Cats", "14 cats, 6 working")
    card(img, (70, 146, 1000, 262), (255, 240, 214))
    jobs = (("Hud_RoleBarista", "BARISTA", ("Cat_Sprinkles", "Cat_MapleMuffin", 5)), ("Hud_RoleWaiter", "WAITER", ("Cat_DuchessMarzipan", "Cat_KingCroissant", 4)), ("Hud_RoleGreeter", "GREETER", ("Cat_MapleMuffin", 6)))
    x = 88
    for pic, name, slots in jobs:
        paste(img, icon(pic, 44), x + 22, 174); label(img, (x + 50, 174), name, 22, SOFT)
        for j, s in enumerate(slots):
            bx = x + j * 82
            if isinstance(s, int): tile(img, (bx, 196, bx + 72, 252), lock(40), (214, 208, 220), 6); label(img, (bx + 36, 244), "T%d" % s, 14, SOFT, "mm")
            else: tile(img, (bx, 196, bx + 72, 252), s, (255, 255, 255), 2)
        x += len(slots) * 82 + 34
    btn(img, (1020, 150, 1264, 204), "EQUIP BEST", YEL, None, 28); btn(img, (1020, 212, 1264, 262), "AUTO: ON", GREEN, None, 24)
    tab(img, (70, 282, 250, 342), "ALL 14", True); tab(img, (264, 282, 470, 342), "WORKING 6", False); tab(img, (484, 282, 690, 342), "RESTING 8", False)
    card(img, (710, 288, 1010, 338), (255, 255, 255), INK, 24); label(img, (734, 313), "Search cats", 24, (170, 150, 180)); btn(img, (1030, 284, 1264, 340), "SORT: BEST", BLUE, None, 24)
    for i, (pic, name, lv, inc, rar) in enumerate(CATS):
        x = 70 + i * 201; card(img, (x, 362, x + 188, 716), CREAM, RC[rar]); tile(img, (x + 24, 376, x + 164, 506), pic, (255, 255, 255), 6); tag(img, x + 94, 524, rar.upper(), RC[rar], 16)
        label(img, (x + 94, 560), name, 24 if len(name) < 12 else 19, anchor="mm"); label(img, (x + 94, 592), "Lv %d" % lv, 22, SOFT, "mm"); chip(img, (x + 24, 612, x + 164, 650), "+" + inc, (60, 140, 90), size=20)
        if i < 4: tag(img, x + 94, 684, "WORKING", (84, 190, 120), 18)
        else: btn(img, (x + 20, 660, x + 168, 706), "EQUIP", GREEN, None, 24)
    return img
def index():
    img = panel("CAT INDEX", (70, 180, 120), "Hud_Index", "35 of 70 found")
    for i, (s, n, on) in enumerate((("CATS", 14, True), ("GOLD", 9, False), ("RAINBOW", 3, False), ("DECOR", 0, False))):
        x = 70 + i * 214; tab(img, (x, 146, x + 200, 206), s, on)
        if n: badge(img, x + 190, 150, n)
    btn(img, (960, 142, 1264, 206), "CLAIM ALL (26)", GREEN, None, 30)
    for i, (name, n, of, col) in enumerate((("All cats", 35, 70, (255, 110, 160)), ("Alleyway", 5, 10, (150, 130, 110)))):
        x = 70 + i * 604; card(img, (x, 226, x + 590, 330), (255, 240, 214)); label(img, (x + 22, 256), name, 30); bar(img, (x + 22, 284, x + 360, 312), n / of, col, "%d / %d" % (n, of))
        btn(img, (x + 390, 244, x + 570, 312), "CLAIM", GREEN, "GoldenFish", 28)
    pics = ("Cat_Sprinkles", None, "Cat_MapleMuffin", None, "Cat_DuchessMarzipan", "Cat_KingCroissant", None, "Cat_Sprinkles", None, None, "Cat_MapleMuffin", None, None, None)
    names = ("Tabby", "", "Ginger", "", "Garbage Bag", "Alley King", "", "Snow", "", "", "Taxi Cat", "", "", "")
    for i, pic in enumerate(pics):
        x = 70 + (i % 7) * 172; y = 350 + (i // 7) * 184; card(img, (x, y, x + 160, y + 170), CREAM if pic else OFF, r=18)
        if pic: tile(img, (x + 28, y + 8, x + 132, y + 112), pic, (255, 255, 255), 4); label(img, (x + 80, y + 132), names[i], 20, anchor="mm"); label(img, (x + 80, y + 154), "Found", 16, (60, 140, 90), "mm")
        else:
            d = ImageDraw.Draw(img); d.rounded_rectangle([x + 28, y + 8, x + 132, y + 112], 16, fill=(214, 208, 220)); text(d, (x + 80, y + 60), "?", font(70, LUCK), fill=(170, 160, 180)); label(img, (x + 80, y + 142), "Not found", 18, (150, 130, 160), "mm")
    return img
def decor():
    img = panel("DECOR", (220, 160, 40), "Hud_Decor", "2 placed, decor spots 2 of 4")
    for i, (s, on) in enumerate((("ALL", True), ("PLANTS", False), ("FLOOR", False), ("WALLS", False))): tab(img, (70 + i * 214, 146, 270 + i * 214, 206), s, on)
    btn(img, (960, 142, 1264, 206), "EQUIP BEST", YEL, None, 30)
    items = (("Lawn_LittleFountain", "Fish tank", "+12% money", "Epic", 0), ("Lawn_FairyLightArch", "Neon cat sign", "+8% money", "Rare", 0), ("Lawn_PottedCatTopiary", "Window plants", "+5% money", "Common", 1), ("Lawn_Path_PawPrintPath", "Cozy rug", "+5% money", "Common", 1))
    for i, (pic, name, fx, rar, on) in enumerate(items):
        x = 70 + i * 302; card(img, (x, 226, x + 288, 640), (214, 240, 220) if on else CREAM, (80, 170, 110) if on else RC[rar]); tile(img, (x + 44, 244, x + 244, 424), pic, (255, 255, 255), 10); tag(img, x + 78, 250, rar.upper(), RC[rar], 18)
        if on: paste(img, tick(50), x + 250, 258)
        label(img, (x + 144, 456), name, 30, anchor="mm"); chip(img, (x + 54, 482, x + 234, 526), fx, (60, 140, 90), pic="Coins", size=22)
        if on: btn(img, (x + 34, 552, x + 254, 620), "REMOVE", (255, 255, 255), None, 30)
        else: btn(img, (x + 34, 552, x + 254, 620), "PLACE", BLUE, None, 32)
    chip(img, (70, 662, 480, 714), "Decor now gives +10% money", DEEP, pic="Coins", size=24); label(img, (510, 688), "Buy more at the Decor Shop in Town Square", 24, (255, 255, 255))
    return img
def bag():
    img = panel("BAG", (240, 110, 170), "Hud_Bag", "Potions, cat food, bait and titles")
    for i, (s, pic, on) in enumerate((("POTIONS", "Hud_Potions", True), ("CAT FOOD", "Kibble", False), ("BAIT", "Hud_Bait", False), ("TITLES", "Hud_Tag", False))): tab(img, (70 + i * 228, 146, 286 + i * 228, 206), s, on, pic)
    btn(img, (1000, 142, 1264, 206), "USE ALL", (80, 210, 190), None, 30)
    rows = (("PotionFlask_GoldRush", "Money Potion", "+25% money", "10 min", 1), ("PotionFlask_Lucky", "Lucky Potion", "+50% luck, double gold on bait", "10 min", 2), ("PotionFlask_Swift", "Swift Potion", "+4 walk speed", "10 min", 3), ("PotionFlask_Tip", "Tip Potion", "+50% tips", "10 min", 1))
    for i, (pic, name, fx, t, n) in enumerate(rows):
        x = 70 + (i % 2) * 604; y = 226 + (i // 2) * 232; card(img, (x, y, x + 590, y + 214)); tile(img, (x + 14, y + 14, x + 164, y + 164), pic, (255, 226, 240), 8); badge(img, x + 156, y + 24, n)
        label(img, (x + 184, y + 44), name, 34); label(img, (x + 184, y + 84), fx if len(fx) < 16 else "+50% luck", 22, SOFT); chip(img, (x + 450, y + 22, x + 570, y + 62), t, PURP, size=20)
        btn(img, (x + 390, y + 128, x + 570, y + 196), "USE", GREEN, None, 32)
        if n > 1: btn(img, (x + 184, y + 132, x + 374, y + 192), "USE ALL %d" % n, (80, 210, 190), None, 24)
    chip(img, (70, 678, 470, 722), "Running now: none", DEEP, size=22)
    return img
def trade():
    img = panel("TRADE WITH SAM", (80, 180, 160), "Hud_Cats", "Sam is ready. Press READY when you are")
    def side(x, title, picks, ready):
        card(img, (x, 146, x + 380, 590), (214, 240, 220) if ready else CREAM, (80, 170, 110) if ready else INK); label(img, (x + 22, 176), title, 30)
        if ready: tag(img, x + 310, 176, "READY", (84, 190, 120), 18)
        for i in range(6):
            bx = x + 20 + (i % 3) * 116; by = 204 + (i // 3) * 150
            if i < len(picks): pic, lv, inc, rar = picks[i]; card(img, (bx, by, bx + 106, by + 138), (255, 255, 255), RC[rar], 14); tile(img, (bx + 10, by + 4, bx + 96, by + 86), pic, (255, 255, 255), 2); label(img, (bx + 53, by + 98), "Lv %d" % lv, 18, SOFT, "mm"); label(img, (bx + 53, by + 120), inc, 20, (60, 140, 90), "mm")
            else: d = ImageDraw.Draw(img); d.rounded_rectangle([bx, by, bx + 106, by + 138], 14, fill=(236, 226, 240), outline=(200, 186, 210), width=3); text(d, (bx + 53, by + 66), "+", font(60, LUCK), fill=(200, 186, 210))
        return x
    side(70, "YOU GIVE", (("Cat_Sprinkles", 11, "$12/s", "Common"), ("Cat_MapleMuffin", 13, "$110/s", "Legendary"), ("Cat_KingCroissant", 15, "$62/s", "Rare")), False)
    side(464, "SAM GIVES", (("Cat_DuchessMarzipan", 18, "$240/s", "Epic"), ("Cat_Sprinkles", 7, "$1.2K/s", "Legendary")), True)
    card(img, (70, 512, 844, 590), (255, 240, 214)); label(img, (96, 551), "You give $184/s", 26, (200, 80, 80)); label(img, (470, 551), "You get $1,490/s", 26, (60, 140, 90))
    card(img, (858, 146, 1264, 590)); tab(img, (872, 158, 1060, 210), "CATS", True); tab(img, (1070, 158, 1250, 210), "DECOR", False)
    mine = (("Cat_MapleMuffin", 20, "$125/s", "Legendary", 0), ("Cat_KingCroissant", 15, "$62/s", "Rare", 1), ("Cat_DuchessMarzipan", 24, "$175/s", "Epic", 0), ("Cat_Sprinkles", 19, "$112/s", "Epic", 0), ("Cat_MapleMuffin", 14, "$50/s", "Epic", 0), ("Cat_Sprinkles", 13, "$37/s", "Legendary", 1))
    for i, (pic, lv, inc, rar, used) in enumerate(mine):
        bx = 874 + (i % 3) * 128; by = 222 + (i // 3) * 152; card(img, (bx, by, bx + 118, by + 140), (214, 240, 220) if used else (255, 255, 255), RC[rar], 14); tile(img, (bx + 16, by + 4, bx + 102, by + 86), pic, (255, 255, 255), 2); label(img, (bx + 59, by + 100), "Lv %d" % lv, 18, SOFT, "mm"); label(img, (bx + 59, by + 122), inc, 20, (60, 140, 90), "mm")
        if used: paste(img, tick(40), bx + 96, by + 22)
    label(img, (1061, 556), "Tap a cat to add it", 22, SOFT, "mm")
    btn(img, (70, 612, 400, 708), "CANCEL", (255, 255, 255), None, 38); btn(img, (700, 612, 1264, 708), "READY", GREEN, None, 50); label(img, (550, 660), "Both must press READY", 20, (255, 255, 255), "mm")
    return img
def toggle(img, box, on):
    btn(img, box, "ON" if on else "OFF", GREEN if on else (255, 255, 255), None, 30)
def settings():
    img = panel("SETTINGS", (150, 110, 80), "Hud_Menu", "Saved with your cafe")
    for i, (s, on) in enumerate((("SOUND", True), ("SCREEN", False), ("ALERTS", False), ("HELP", False))): tab(img, (70 + i * 214, 146, 270 + i * 214, 206), s, on)
    rows = (("Hud_SetMusic", "Music", "Day and night cafe tunes", True, None), ("Hud_SetMusicVolume", "Music volume", None, None, 1.0), ("Hud_SetSound", "Sounds", "Meows, coins and taps", True, None), ("Hud_SetSoundVolume", "Sound volume", None, None, 0.7))
    for i, (pic, name, sub, on, vol) in enumerate(rows):
        x = 70 + (i % 2) * 604; y = 226 + (i // 2) * 150; card(img, (x, y, x + 590, y + 134)); tile(img, (x + 14, y + 14, x + 120, y + 120), pic, (255, 226, 240), 6); label(img, (x + 140, y + 42), name, 32)
        if vol is None: label(img, (x + 140, y + 88), sub, 21, SOFT); toggle(img, (x + 440, y + 20, x + 572, y + 76), on)
        else: btn(img, (x + 140, y + 66, x + 204, y + 120), "-", BLUE, None, 40); bar(img, (x + 224, y + 78, x + 480, y + 108), vol, (255, 110, 160), "%d%%" % (vol * 100)); btn(img, (x + 500, y + 66, x + 564, y + 120), "+", BLUE, None, 40)
    card(img, (70, 540, 660, 700), (255, 240, 214)); tile(img, (84, 556, 212, 684), "Hud_Feedback", (214, 232, 255), 8); label(img, (232, 596), "Feedback", 32); label(img, (232, 650), "Tell us how the game is going", 21, SOFT); btn(img, (470, 556, 644, 616), "OPEN", BLUE, None, 30)
    card(img, (674, 540, 1264, 700), (255, 240, 214)); tile(img, (688, 556, 816, 684), "Hud_Tutorial", (214, 240, 220), 8); label(img, (836, 596), "Tutorial", 32); label(img, (836, 650), "Play the first steps again", 21, SOFT); btn(img, (1074, 556, 1248, 616), "REPLAY", GREEN, None, 28)
    return img
def store():
    img = panel("STORE", (230, 170, 40), "Hud_Store", "Help your cafe grow")
    for i, (s, pic, on) in enumerate((("FEATURED", "StoreTab_Featured", True), ("PASSES", "StoreTab_Passes", False), ("CATS", "StoreTab_Cats", False), ("POTIONS", "StoreTab_Potions", False), ("CODES", "StoreTab_Codes", False))): (card(img, (70, 146 + i * 114, 290, 248 + i * 114), YEL if on else (255, 255, 255), INK, 22), paste(img, icon(pic, 64), 114, 197 + i * 114), label(img, (154, 197 + i * 114), s, 23, INK if on else SOFT))
    card(img, (310, 146, 1264, 400), (255, 240, 200), (232, 170, 20)); tile(img, (326, 162, 548, 384), "Pass_KingPack", (255, 226, 150), 4); tag(img, 640, 184, "FEATURED", (232, 170, 20), 20); label(img, (570, 232), "King Cat Pack", 46)
    for j, s in enumerate(("King Croissant cat", "Royal Crest sign", "Grand cafe look", "Royal Velvet Booth", "Potion Pack M")): chip(img, (570 + (j % 2) * 222, 262 + (j // 2) * 46, 782 + (j % 2) * 222, 300 + (j // 2) * 46), s, PURP, size=18)
    label(img, (1137, 250), "Yours to keep.", 20, SOFT, "mm"); label(img, (1137, 276), "Can't be traded.", 20, SOFT, "mm"); btn(img, (1030, 300, 1244, 384), "R$999", YEL, None, 38)
    for i, (pic, name, fx, price) in enumerate((("Pass_SecondBaitBowl", "Second Bait Bowl", "Lure 2 cats at once", "R$149"), ("Pass_Money2x", "2x Money", "Double cafe income", "R$5"), ("Pass_LongNap", "Long Nap", "Earn longer while away", "R$199"))):
        x = 310 + i * 322; card(img, (x, 420, x + 310, 716)); tile(img, (x + 14, 434, x + 134, 554), pic, (255, 226, 150), 4); label(img, (x + 148, 464), name, 24 if len(name) < 12 else 19); tag(img, x + 204, 508, "FOREVER", (84, 190, 120), 16); label(img, (x + 155, 574), fx, 21, SOFT, "mm")
        btn(img, (x + 24, 600, x + 286, 700), price, YEL, None, 40)
    return img
def cafepass():
    img = panel("CAFE PASS", (230, 120, 60), "Product_CafePass", "Season 1: Maple, ends 3 January")
    card(img, (70, 146, 960, 216), (255, 240, 214)); tag(img, 150, 181, "LEVEL 4", (230, 120, 60), 24); bar(img, (250, 166, 760, 196), 300 / 800, (240, 140, 70), "300 / 800 XP"); label(img, (780, 181), "from quests", 20, SOFT)
    btn(img, (980, 142, 1264, 216), "CLAIM ALL (3)", GREEN, None, 30)
    tag(img, 110, 330, "FREE", (84, 190, 120), 20); tag(img, 110, 540, "PAID", (232, 170, 20), 20)
    free = (("GoldenFish", "x5", "ready"), ("Spin", "x1", "done"), ("Coins", "$29.6M", "ready"), ("GoldenFish", "x10", "ready"), ("PotionFlask_Lucky", "x1", "wait"), ("PotionFlask_GoldRush", "x1", "wait"))
    paid = (("Tag_Maple", "Maple tag"), ("PotionFlask_Tip", "x2"), ("Uniform_Pumpkin", "Uniform"), ("PotionFlask_Swift", "x2"), ("Pass_Accessories", "Leaf Beret"), ("PotionFlask_BigLucky", "x1"))
    for i in range(6):
        x = 164 + i * 184; label(img, (x + 86, 244), "LEVEL %d" % (i + 1), 22, (255, 255, 255) if i < 4 else (200, 180, 230), "mm")
        pic, amt, st = free[i]; card(img, (x, 262, x + 172, 456), (214, 240, 220) if st == "done" else CREAM if st == "ready" else OFF, (80, 170, 110) if st != "wait" else INK, 18); tile(img, (x + 40, 270, x + 132, 362), pic, (255, 255, 255), 6); label(img, (x + 86, 380), amt, 24, anchor="mm")
        if st == "ready": btn(img, (x + 14, 398, x + 158, 446), "CLAIM", GREEN, None, 24)
        elif st == "done": paste(img, tick(40), x + 150, 284); label(img, (x + 86, 424), "Claimed", 20, (60, 140, 90), "mm")
        else: label(img, (x + 86, 424), "Level %d" % (i + 1), 20, (150, 130, 160), "mm")
        pic, name = paid[i]; card(img, (x, 472, x + 172, 640), (255, 240, 200), (232, 170, 20), 18); tile(img, (x + 40, 480, x + 132, 572), pic, (255, 255, 255), 6); label(img, (x + 86, 590), name, 20, anchor="mm"); paste(img, lock(30), x + 86, 618)
    label(img, (80, 688), "Paid rewards come back in a later season", 22, (255, 255, 255)); btn(img, (900, 654, 1264, 720), "GET PAID TRACK", YEL, None, 28)
    return img
if __name__ == "__main__":
    sheet("Menus, batch 4 (#3558)   phone size, today on the left, new on the right, nothing built yet",
          (("Cats", cats, "My Cats"), ("Index", index, "Cat Index"), ("Decor", decor, "Decor"), ("Potions", bag, "Bag"), ("TradeOffer", trade, "Trade"), ("Settings", settings, "Settings"), ("Store", store, "Store"), ("CafePass", cafepass, "Cafe Pass")),
          "station-menus-batch4-3558.png")

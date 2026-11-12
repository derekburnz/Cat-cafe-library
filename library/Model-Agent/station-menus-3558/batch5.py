"""Menu mocks, batch 5 (#3558): the stations in each area. Rummage Bin, loot card, Picnic Basket, Fish Pond, Lost and Found, Lawn Stall."""
from PIL import Image, ImageDraw
from kit import *
from batch3 import lock
CUT = "../fa/cut/st_%s.png"
BLUE = (110, 180, 255); PURP = (150, 110, 200); SOFT = (120, 90, 140); OFF = (232, 226, 236)
def pic(name): return Image.open(CUT % name).convert("RGBA")
def pips(img, x, y, have, hold, s=44):
    d = ImageDraw.Draw(img)
    for i in range(hold):
        d.ellipse([x + i * (s + 10), y, x + i * (s + 10) + s, y + s], fill=INK); d.ellipse([x + i * (s + 10) + 5, y + 5, x + i * (s + 10) + s - 5, y + s - 5], fill=(92, 214, 120) if i < have else (226, 214, 230))
def station(title, band, model, sub, area, head, line, have, hold, nxt, button, n=None):
    img = panel(title, band, "Hud_Areas", sub); tag(img, 1010, 70, area, PURP, 24)
    card(img, (70, 150, 560, 716), (214, 232, 255)); tile(img, (90, 170, 540, 620), pic(model), (255, 255, 255), 10)
    if have: tag(img, 315, 664, "READY", (84, 190, 120), 34)
    else: tag(img, 315, 664, "FILLING UP", (150, 130, 160), 30)
    card(img, (590, 150, 1264, 440), (255, 240, 214)); label(img, (620, 200), head, 44); label(img, (620, 250), line, 24, SOFT)
    return img
def bin_bar():
    img = panel("RUMMAGE BIN", (120, 150, 170), "Hud_Areas", "Stop the paw in the green", box=(180, 120, 1154, 660)); tag(img, 870, 176, "ALLEYWAY", PURP, 22)
    card(img, (204, 252, 1130, 482), (255, 240, 214)); tile(img, (218, 266, 420, 468), pic("RummageBin").resize((190, 190), Image.LANCZOS), (214, 232, 255), 6); label(img, (460, 290), "Hit 3 of 5", 36); pips(img, 660, 266, 3, 5, 48)
    d = ImageDraw.Draw(img); d.rounded_rectangle([456, 336, 1110, 404], 34, fill=INK); d.rounded_rectangle([462, 342, 1104, 398], 28, fill=(226, 214, 230)); d.rounded_rectangle([760, 342, 900, 398], 10, fill=(92, 214, 120)); d.rounded_rectangle([690, 330, 716, 410], 10, fill=INK); d.rounded_rectangle([695, 335, 711, 405], 6, fill=(255, 214, 80))
    label(img, (460, 444), "2 more hits opens the bin", 24, SOFT); btn(img, (330, 510, 1004, 626), "HIT!", GREEN, None, 60)
    return img
def loot():
    img = panel("YOU FOUND!", (255, 150, 80), "Hud_Rewards", "From the Rummage Bin", box=(240, 80, 1094, 690))
    rows = (("Tuna", "Tuna", "x2"), ("GoldenFish", "Golden fish", "x10"))
    for i, (p, name, amt) in enumerate(rows):
        y = 220 + i * 150; card(img, (290, y, 1044, y + 134)); tile(img, (306, y + 12, 416, y + 122), p, (255, 226, 150), 6); label(img, (444, y + 67), name, 40); tag(img, 950, y + 67, amt, (84, 190, 120), 40)
    btn(img, (420, 550, 914, 650), "NICE!", GREEN, None, 50); label(img, (667, 524), "Next rummage in 5 min", 22, (255, 255, 255), "mm")
    return img
def picnic():
    img = station("PICNIC BASKET", (240, 110, 110), "PicnicStation", "A free Money Potion every 6 hours", "PARK", "1 Money Potion", "Holds 2. Next one in 2 h 10 min", 1, 2, None, None)
    tile(img, (1060, 176, 1240, 356), "PotionFlask_Tip", (255, 226, 240), 8); pips(img, 620, 300, 1, 2, 56); label(img, (620, 396), "+50% tips for 10 minutes", 24, SOFT)
    btn(img, (590, 470, 1264, 590), "COLLECT", GREEN, "PotionFlask_Tip", 56); label(img, (927, 640), "You can also collect it from the Cat Cannon menu", 22, (255, 255, 255), "mm")
    return img
def pond():
    img = station("FISH POND", (70, 170, 150), "FishingHut", "A golden fish every 10 minutes", "WOODS", "14 golden fish", "Holds 36. Full in 3 h 40 min", 14, 36, None, None)
    tile(img, (1060, 176, 1240, 356), "GoldenFish", (255, 226, 150), 8); bar(img, (620, 300, 1030, 344), 14 / 36, (255, 190, 60), "14 / 36")
    label(img, (620, 396), "Spend them at the Golden Fish Market", 24, SOFT)
    btn(img, (590, 470, 1264, 590), "COLLECT 14", GREEN, "GoldenFish", 56); label(img, (927, 640), "You can also collect it from the Cat Cannon menu", 22, (255, 255, 255), "mm")
    return img
def lost():
    img = station("LOST & FOUND", (110, 130, 200), "LostFoundBooth", "A free find every 2 hours", "SEWER", "2 finds waiting", "Holds 3. Next one in 48 min", 2, 3, None, None)
    pips(img, 620, 290, 2, 3, 56); btn(img, (860, 286, 1240, 410), "COLLECT 2", GREEN, None, 44)
    card(img, (590, 456, 1264, 716)); label(img, (614, 484), "WHAT YOU CAN FIND", 22, SOFT)
    odds = (("GoldenFish", "40 fish", "30%"), ("PotionFlask_Lucky", "2 potions", "22%"), ("Crate_Sewer", "Sewer Crate", "18%"), ("Spin", "2 spins", "15%"), ("Crate_Classic_Gold", "Gold crate", "13%"), ("Cat_DuchessMarzipan", "A lost cat", "2%"))
    for i, (p, name, ch) in enumerate(odds):
        x = 606 + (i % 3) * 218; y = 506 + (i // 3) * 102; tile(img, (x, y, x + 84, y + 84), p, (255, 226, 150), 4); label(img, (x + 94, y + 28), name, 19); label(img, (x + 94, y + 60), ch, 26, (60, 140, 90))
    return img
RC = {"Common": (154, 160, 166), "Uncommon": (76, 175, 80), "Rare": (63, 143, 224), "Epic": (176, 79, 224)}
def nursery():
    img = panel("GARDEN NURSERY", (70, 180, 120), "Hud_LawnStall", "Plants, paths and pretty things for your lawn")
    chip(img, (960, 44, 1170, 98), "$1.23B", pic="Coins", size=30)
    for i, (s, on) in enumerate((("PIECES", True), ("PATHS", False), ("FENCES", False))): tab(img, (70 + i * 234, 146, 290 + i * 234, 206), s, on)
    chip(img, (860, 152, 1264, 202), "Lawn spots used 3 of 8", DEEP, size=22)
    items = (("Lawn_TulipBed", "Tulip Bed", "Common", None), ("Lawn_SandwichBoard", "Sandwich Board", "Common", "$10K"), ("Lawn_PottedCatTopiary", "Cat Topiary", "Uncommon", "$50K"), ("Lawn_BirdBath", "Bird Bath", "Uncommon", "$250K"),
             ("Lawn_GardenBench", "Garden Bench", "Rare", "$2M"), ("Lawn_LittleFountain", "Little Fountain", "Rare", "$15M"), ("Lawn_FairyLightArch", "Fairy Light Arch", "Epic", "$120M"), ("Lawn_GoldenPawStatue", "Golden Paw", "Epic", "$900M"))
    for i, (p, name, rar, cost) in enumerate(items):
        x = 70 + (i % 4) * 302; y = 226 + (i // 4) * 248; card(img, (x, y, x + 288, y + 234), CREAM if cost else (214, 240, 220), RC[rar] if cost else (80, 170, 110)); tile(img, (x + 14, y + 14, x + 134, y + 134), p, (255, 255, 255), 4)
        label(img, (x + 146, y + 44), name.split(" ")[0], 24); label(img, (x + 146, y + 74), " ".join(name.split(" ")[1:]), 24); tag(img, x + 204, y + 112, rar.upper(), RC[rar], 16)
        if cost: btn(img, (x + 20, y + 152, x + 268, y + 218), cost, YEL, "Coins", 32)
        else: paste(img, tick(44), x + 258, y + 30); label(img, (x + 144, y + 186), "Owned", 28, (60, 140, 90), "mm")
    return img
if __name__ == "__main__":
    sheet("Area stations, batch 5 (#3558)   phone size, today on the left, new on the right, nothing built yet",
          (("RummageBinBar", bin_bar, "Rummage Bin (Alleyway)"), ("LootCardTwo", loot, "What you found"), ("CannonExtras", picnic, "Picnic Basket (Park)"), ("CannonPondCollect", pond, "Fish Pond (Woods)"), ("CampPrize", lost, "Lost and Found (Sewer)"), ("LawnStall", nursery, "Garden Nursery (your lawn)")),
          "station-menus-batch5-3558.png", foot=None)

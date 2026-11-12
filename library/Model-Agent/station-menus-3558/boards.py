"""World board faces (#3558): Rescue Rally board, a Leaderboard, the Thank You board. Drawn at 3x the SurfaceGui size."""
from PIL import Image, ImageDraw
from kit import *
SOFT = (120, 90, 140)
def face(w, h, col):
    im = Image.new("RGBA", (w, h), col + (255,)); return im
def rally():
    im = face(1500, 600, (40, 44, 80)); d = ImageDraw.Draw(im)
    text(d, (40, 70), "RESCUE RALLY", font(84, LUCK), fill=(255, 214, 80), sw=10, anchor="lm"); tag(im, 1130, 70, "LAP 2: BIGGER PRIZES", (240, 70, 90), 34); 
    text(d, (1460, 150), "Ends in 1 d 6 h", font(40), fill=(255, 255, 255), sw=6, anchor="rm"); text(d, (40, 150), "Everyone rescues cats together", font(40), fill=(200, 210, 255), sw=6, anchor="lm")
    x0, x1, y = 90, 1410, 300; d.rounded_rectangle([x0 - 10, y - 46, x1 + 10, y + 46], 46, fill=INK); d.rounded_rectangle([x0, y - 36, x1, y + 36], 36, fill=(70, 76, 120)); fr = 135 / 300
    d.rounded_rectangle([x0, y - 36, x0 + (x1 - x0) * fr, y + 36], 36, fill=(255, 120, 90)); d.rounded_rectangle([x0 + 10, y - 28, x0 + (x1 - x0) * fr - 10, y - 12], 8, fill=(255, 170, 140))
    text(d, (x0 + (x1 - x0) * fr + 26, y), "135", font(54, LUCK), fill=(255, 255, 255), sw=8, anchor="lm")
    for n, pic in ((45, "GoldenFish"), (90, "PotionFlask_Lucky"), (150, "Spin"), (225, "Crate_Rally"), (300, "Crate_Classic_Gold")):
        x = x0 + (x1 - x0) * n / 300; got = n <= 135; d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=INK); d.ellipse([x - 60, y - 60, x + 60, y + 60], fill=(255, 226, 150) if got else (214, 220, 240)); paste(im, icon(pic, 92), x, y)
        if got: paste(im, tick(52), x + 50, y - 50)
        text(d, (x, y + 112), str(n), font(48, LUCK), fill=(255, 214, 80) if got else (255, 255, 255), sw=8)
    text(d, (750, 530), "Next prize at 150 rescues: 15 more to go", font(44), fill=(255, 255, 255), sw=6)
    return im
def leader():
    im = face(960, 1230, (58, 100, 78)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 16, 940, 110], 30, fill=INK); d.rounded_rectangle([28, 24, 932, 102], 24, fill=(255, 214, 80)); text(d, (480, 63), "THIS WEEK", font(54, LUCK), sw=8)
    rows = (("Sam", "41 h 12 m"), ("Mia", "38 h 50 m"), ("Alex", "30 h 04 m"), ("Juno", "22 h 31 m"), ("Ava", "19 h 47 m"), ("Kit", "15 h 20 m"), ("Noa", "12 h 02 m"), ("Rio", "9 h 55 m"), ("Lee", "8 h 11 m"), ("Pim", "7 h 40 m"))
    medal = ((255, 206, 70), (206, 212, 222), (224, 150, 90))
    for i, (name, val) in enumerate(rows):
        y = 128 + i * 96; top = i < 3; d.rounded_rectangle([20, y, 940, y + 86], 26, fill=INK); d.rounded_rectangle([27, y + 7, 933, y + 79], 20, fill=medal[i] if top else (240, 246, 238))
        d.ellipse([40, y + 10, 106, y + 76], fill=INK); d.ellipse([46, y + 16, 100, y + 70], fill=(255, 255, 255) if top else (214, 232, 220)); text(d, (73, y + 43), str(i + 1), font(40, LUCK), fill=INK)
        d.rounded_rectangle([126, y + 12, 188, y + 74], 14, fill=(255, 255, 255), outline=INK, width=4); paste(im, icon("Cat_Sprinkles" if i % 2 else "Cat_MapleMuffin", 54), 157, y + 43)
        text(d, (208, y + 43), name, font(44), fill=INK, anchor="lm"); text(d, (910, y + 43), val, font(44), fill=INK, anchor="rm")
    d.rounded_rectangle([20, 1104, 940, 1210], 30, fill=INK); d.rounded_rectangle([28, 1112, 932, 1202], 24, fill=(255, 150, 80)); text(d, (60, 1157), "YOU", font(48, LUCK), sw=8, anchor="lm"); text(d, (200, 1157), "#23", font(48, LUCK), sw=8, anchor="lm"); text(d, (910, 1157), "4 h 12 m", font(46), sw=6, anchor="rm")
    return im
def thanks():
    im = face(1458, 1000, (255, 240, 214)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 16, 1438, 130], 34, fill=INK); d.rounded_rectangle([28, 24, 1430, 122], 28, fill=(240, 110, 150)); paste(im, icon("Badge_HelpingPaw", 92), 86, 73); text(d, (150, 73), "THANK YOU FOR THE IDEAS!", font(64, LUCK), sw=9, anchor="lm")
    ideas = (("Bigger station circles", "v214", "Pip", "Hud_Areas"), ("A sort button at the Oasis Spa", "v213", "a player", "Hud_Drop"), ("Loot card at the Rummage Bin", "v212", "Sam", "Hud_Rewards"), ("Chat line for top 10 players", "v211", "Mia", "Badge_FamousCafe"), ("Park bench to sit on", "v210", "a player", "Lawn_GardenBench"), ("Speed Shoes", "v215", "Alex", "PotionFlask_Swift"))
    for i, (idea, ver, who, pic) in enumerate(ideas):
        x = 20 + (i % 2) * 714; y = 150 + (i // 2) * 250; d.rounded_rectangle([x, y, x + 704, y + 236], 30, fill=INK); d.rounded_rectangle([x + 8, y + 8, x + 696, y + 228], 24, fill=(255, 255, 255))
        d.rounded_rectangle([x + 22, y + 22, x + 170, y + 170], 22, fill=(255, 226, 150)); paste(im, icon(pic, 124), x + 96, y + 96)
        words = idea.split(" "); l1 = ""; l2 = ""
        for w in words:
            if not l2 and d.textlength((l1 + " " + w).strip(), font=font(40)) < 490: l1 = (l1 + " " + w).strip()
            else: l2 = (l2 + " " + w).strip()
        text(d, (x + 190, y + 56), l1, font(40), fill=INK, anchor="lm"); text(d, (x + 190, y + 104), l2, font(40), fill=INK, anchor="lm")
        tag(im, x + 240, y + 190, ver, (150, 110, 200), 26); text(d, (x + 300, y + 190), "Idea from " + who, font(34), fill=(196, 74, 104), anchor="lm")
    btn(im, (20, 908, 420, 986), "OLDER IDEAS", (110, 180, 255), None, 36); text(d, (729, 947), "Page 1 of 3", font(36), fill=SOFT); btn(im, (1038, 908, 1438, 986), "NEWER", None or (190, 184, 196), None, 36, off=True)
    return im
if __name__ == "__main__":
    r, l, t = rally(), leader(), thanks(); r.convert("RGB").save("new_RallyBoard.png"); l.convert("RGB").save("new_Leaderboard.png"); t.convert("RGB").save("new_ThanksBoard.png")
    sh = Image.new("RGB", (3300, 1380), (245, 236, 226)); d = ImageDraw.Draw(sh); text(d, (50, 54), "World boards (#3558)   the faces of the three boards in Town Square, nothing built yet", font(46), fill=INK, anchor="lm")
    old = Image.open("../ug/RallyBoardFace.png").convert("RGB").crop((166, 232, 1166, 632)).resize((1000, 400), Image.LANCZOS)
    def put(im, x, y, w, cap):
        h = int(im.height * w / im.width); im = im.convert("RGB").resize((w, h), Image.LANCZOS); d.rounded_rectangle([x - 14, y - 14, x + w + 14, y + h + 14], 26, fill=(30, 20, 40)); sh.paste(im, (x, y)); text(d, (x + w / 2, y + h + 56), cap, font(40), fill=INK)
    put(old, 60, 150, 1000, "Rescue Rally board today"); put(r, 60, 720, 1300, "1  Rescue Rally board, new"); put(l, 1460, 150, 800, "2  Leaderboard, new (all three boards)"); put(t, 2330, 150, 920, "3  Thank You board, new")
    text(d, (2330, 960), "Names here are made up examples.", font(30), fill=INK, anchor="lm"); text(d, (2330, 1006), "The boards themselves and where they stand do not change.", font(30), fill=INK, anchor="lm")
    text(d, (2330, 1052), "Bigger words, prize pictures and a clear YOU row,", font(30), fill=INK, anchor="lm"); text(d, (2330, 1098), "so they read from a few steps away on a phone.", font(30), fill=INK, anchor="lm")
    sh.save("world-boards-3558.png"); print(sh.size)

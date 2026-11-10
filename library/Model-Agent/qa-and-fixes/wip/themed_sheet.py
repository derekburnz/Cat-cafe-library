import os, sys
from PIL import Image, ImageDraw, ImageFont
ind, out = sys.argv[1], sys.argv[2]
ORDER = [("Siamese", "Nerd Cat", "Nerd glasses, face", "barista"), ("Calico", "Pirate Cat", "Eye patch, face", "waiter"),
         ("MaineCoon", "Bandit Cat", "Bandit mask, face", "barista"), ("Sphynx", "DJ Cat", "Headphones, head", "greeter"),
         ("Void", "Ninja Cat", "Ninja headband, head", "waiter"), ("Midnight", "Wizard Cat", "Wizard hat, head", "barista"),
         ("Bengal", "Explorer Cat", "Safari hat, head", "entertainer"), ("Ragdoll", "Sleepy Cat", "Nightcap, head", "greeter"),
         ("Persian", "Fancy Cat", "Top hat and monocle, head", "waiter"), ("Aurora", "Astro Cat", "Space helmet, head", "entertainer"),
         ("Tortie", "Rocker Cat", "Guitar, back", "entertainer"), ("Blossom", "Fairy Cat", "Fairy wings, back", "barista")]
W, H = Image.open(os.path.join(ind, "Siamese.png")).size
sc = 0.62
w, h = int(W * sc), int(H * sc)
COLS, LBL, PAD = 4, 64, 8
rows = (len(ORDER) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * (w + PAD) + PAD, rows * (h + LBL + PAD) + PAD), (250, 244, 236))
d = ImageDraw.Draw(sheet)
fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
fr = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)
for i, (cat, title, prop, role) in enumerate(ORDER):
    r, c = divmod(i, COLS)
    x, y = PAD + c * (w + PAD), PAD + r * (h + LBL + PAD)
    d.text((x + 6, y + 4), f"{title} ({cat})", fill=(60, 40, 35), font=fb)
    d.text((x + 6, y + 36), f"{prop}; at work: {role}", fill=(110, 90, 80), font=fr)
    sheet.paste(Image.open(os.path.join(ind, f"{cat}.png")).convert("RGB").resize((w, h), Image.LANCZOS), (x, y + LBL))
sheet.save(out)
print(out, sheet.size)

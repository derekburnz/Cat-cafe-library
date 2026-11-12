from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f1=ImageFont.truetype(F,54); f2=ImageFont.truetype(F,34); f3=ImageFont.truetype(F,26)
cats=[("Nebula","Nebula"),("Glitch","Glitch"),("CafeGhost","Cafe Ghost")]
CW,CH=560,420; LW=820
W=60+LW+2*CW+60; H=150+3*(CH+70)+90
im=Image.new("RGB",(W,H),(253,246,232)); d=ImageDraw.Draw(im)
d.text((60,36),"Secret cats as built (in game models)",font=f1,fill=(74,52,40))
for j,(t,x) in enumerate((("Normal, next to a Tabby for size",60),("Gold",60+LW),("Rainbow",60+LW+CW))):
    d.text((x+20,112),t,font=f2,fill=(120,90,70))
for i,(k,n) in enumerate(cats):
    y=160+i*(CH+70)
    dark=(k=="CafeGhost")
    d.rounded_rectangle((40,y-6,W-40,y+CH+50),24,fill=(96,116,150) if dark else (255,252,244),outline=(232,214,190),width=3)
    for j,(s,x,w) in enumerate((("plain",60,LW),("gold",60+LW,CW),("rainbow",60+LW+CW,CW))):
        a=Image.open(f"built/{k}_{s}.png").convert("RGBA"); a=a.crop(a.getbbox())
        if s=="plain": sc=min((w-40)/a.width,(CH-10)/a.height)
        else: sc=min((w-60)/a.width,(CH-10)/a.height)*0.92
        a=a.resize((int(a.width*sc),int(a.height*sc)),Image.LANCZOS)
        im.paste(a,(x+(w-a.width)//2,y+CH-a.height),a)
    d.text((70,y+CH+6),n,font=f2,fill=(255,255,255) if dark else (74,52,40))
d.text((60,H-64),"Cafe Ghost is half see-through in game (eyes, hat and work props stay solid). Its gold version is solid.",font=f3,fill=(120,90,70))
d.text((60,H-32),"Rainbow uses the game's own rule: bands run nose to tail and flow; eyes, nose and mouth keep their colours.",font=f3,fill=(120,90,70))
im.save("/mnt/project-files/Model-Agent/for-derek-2026-11-11/secret-cats-built-3470.png"); im.save("built/sheet.png"); print(im.size)

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f=lambda s,b=True: ImageFont.truetype(F if b else FR,s)
CATS=[("CafeGhost","Cafe Ghost","1 Alleyway","See-through chef who never left",(70,84,120),"in game"),
("LuckyClover","Lucky Clover","2 Park","Glowing clover, coins, pot of gold and rainbow",(26,74,58),"new"),
("Glitch","Glitch","3 Neighbourhood","Breaking into pixels, error sprite",(40,36,70),"in game"),
("Moonstag","Moonstag","4 Woods","Moonlight antlers, crescent moon, fireflies",(22,40,62),"new"),
("Ooze","Ooze","5 Sewer","Glowing slime crown, leaking barrel",(34,52,44),"new"),
("Djinn","Djinn","6 Desert","Jewelled turban, lamp with glowing smoke",(74,40,60),"new"),
("Phoenix","Phoenix","7 Ruins","Flame crest and spread wings of fire",(70,34,30),"new"),
("Nebula","Nebula","8 Snowy Mountain","Its own planets, moon and constellation",(26,24,58),"in game"),
("Abyss","Abyss","9 Water Park","Angler lure, lit sail fin, deep sea glow",(14,30,66),"new"),
("Excalipurr","Excalipurr","10 Castle","Halo crown, glowing sword in the stone",(52,48,84),"new")]
CW,CH,G,M=500,640,24,48
W=M*2+CW*5+G*4; H=190+CH*2+G+120
im=Image.new("RGB",(W,H),(24,22,34)); d=ImageDraw.Draw(im)
d.text((M,40),"The 10 Secret cats",font=f(64),fill=(255,244,176))
d.text((M,118),"One per area, a tier above Mythical. Draft looks for your OK.",font=f(30,False),fill=(214,208,230))
for i,(key,name,area,line,bg,tag) in enumerate(CATS):
    x=M+(i%5)*(CW+G); y=190+(i//5)*(CH+G)
    card=Image.new("RGB",(CW,CH),bg); cd=ImageDraw.Draw(card)
    # soft spotlight
    spot=Image.new("L",(CW,CH),0); ImageDraw.Draw(spot).ellipse((40,60,CW-40,CH-150),fill=90); spot=spot.filter(ImageFilter.GaussianBlur(70))
    card=Image.composite(Image.new("RGB",(CW,CH),tuple(min(255,c+70) for c in bg)),card,spot)
    a=Image.open(f"f_{key}.png").convert("RGBA"); bb=a.getbbox(); a=a.crop(bb)
    s=min((CW-50)/a.width,(CH-190)/a.height); a=a.resize((int(a.width*s),int(a.height*s)),Image.LANCZOS)
    px=(CW-a.width)//2; py=20+(CH-190-a.height)//2+10
    sh=Image.new("L",(CW,CH),0); ImageDraw.Draw(sh).ellipse((px+a.width*0.12,py+a.height-34,px+a.width*0.88,py+a.height+14),fill=120); sh=sh.filter(ImageFilter.GaussianBlur(12))
    card=Image.composite(Image.new("RGB",(CW,CH),(8,8,14)),card,sh)
    card.paste(a,(px,py),a)
    # bloom from the bright parts
    lay=Image.new("RGB",(CW,CH),(0,0,0)); lay.paste(a.convert("RGB"),(px,py),a)
    br=lay.point(lambda v: 0 if v<205 else int((v-205)*5.1))
    mask=ImageChops.darker(ImageChops.darker(br.getchannel(0).point(lambda v:255),br.convert("L").point(lambda v:255 if v>60 else 0)),Image.new("L",(CW,CH),255))
    glow=Image.composite(lay,Image.new("RGB",(CW,CH),(0,0,0)),mask).filter(ImageFilter.GaussianBlur(16))
    k=0.2 if key in ("CafeGhost","Excalipurr") else 0.75
    card=ImageChops.screen(card,glow.point(lambda v:int(v*k)))
    cd=ImageDraw.Draw(card)
    cd.text((24,CH-158),name,font=f(40),fill=(255,255,255))
    cd.text((24,CH-106),area,font=f(26),fill=(255,214,120))
    # wrap line
    words=line.split(); rows=[""]
    for w_ in words:
        t=(rows[-1]+" "+w_).strip()
        if cd.textlength(t,font=f(22,False))>CW-48: rows.append(w_)
        else: rows[-1]=t
    for k,r in enumerate(rows[:2]): cd.text((24,CH-68+k*28),r,font=f(22,False),fill=(226,222,238))
    tw=cd.textlength(tag.upper(),font=f(18)); col=(120,210,160) if tag=="new" else (150,160,190)
    cd.rounded_rectangle((CW-tw-44,18,CW-18,52),12,fill=col); cd.text((CW-tw-31,25),tag.upper(),font=f(18),fill=(20,24,30))
    m=Image.new("L",(CW,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,CW-1,CH-1),28,fill=255)
    im.paste(card,(x,y),m)
d=ImageDraw.Draw(im)
d.text((M,H-100),"Lit parts glow in game. Each also gets Gold and Rainbow versions like the first three.",font=f(26,False),fill=(214,208,230))
d.text((M,H-62),"For your eyes only: in ads, thumbnails and the store these cats stay dark shapes.",font=f(26,False),fill=(255,214,120))
im.save("secret-cats-ten-draft.png"); print(im.size)

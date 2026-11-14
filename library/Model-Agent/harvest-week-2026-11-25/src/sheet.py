from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f=lambda s,b=True: ImageFont.truetype(F if b else FR,s)
W,H=2600,2060; BG=(253,244,228); INK=(74,48,36); SUB=(122,90,70)
im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
d.text((60,44),"Harvest Week concept",font=f(72),fill=INK)
d.text((60,134),"Nov 25 to Dec 1. Autumn and harvest only. Draft looks for your OK.",font=f(32,False),fill=SUB)
def card(x,y,w,h,col=(255,251,242)):
    d.rounded_rectangle((x,y,x+w,y+h),28,fill=col,outline=(232,214,190),width=3)
def put(fn,x,y,w,h):
    a=Image.open(fn).convert("RGBA"); a=a.crop(a.getbbox()); s=min(w/a.width,h/a.height)
    a=a.resize((int(a.width*s),int(a.height*s)),Image.LANCZOS)
    px=int(x+(w-a.width)/2); py=int(y+(h-a.height))
    sh=Image.new("L",im.size,0); ImageDraw.Draw(sh).ellipse((px+a.width*0.1,py+a.height-26,px+a.width*0.9,py+a.height+12),fill=70)
    im.paste((120,90,60),(0,0),sh.filter(ImageFilter.GaussianBlur(10)))
    im.paste(a,(px,py),a)
RAR={"Rare":(95,168,255),"Epic":(192,124,255),"Legendary":(240,170,40)}
d.text((60,200),"3 harvest cats",font=f(40),fill=INK)
cats=[("c_PumpkinSpice.png","Pumpkin Spice","Rare","Whipped cream swirl, cinnamon stick, tiny pumpkin"),
("c_Cranberry.png","Cranberry","Epic","Berry sprig behind the ear, berry garland"),
("c_MapleLeaf.png","Maple Leaf","Legendary","Glowing maple leaf crest and a cape of leaves")]
for i,(fn,n,r,line) in enumerate(cats):
    x=60+i*836; y=260; w=808; h=640
    card(x,y,w,h); put(fn,x+150,y+30,w-300,h-190)
    d=ImageDraw.Draw(im)
    d.text((x+32,y+h-140),n,font=f(44),fill=INK)
    tw=d.textlength(r.upper(),font=f(24)); d.rounded_rectangle((x+w-tw-70,y+h-134,x+w-30,y+h-90),14,fill=RAR[r]); d.text((x+w-tw-50,y+h-126),r.upper(),font=f(24),fill=(255,255,255))
    d.text((x+32,y+h-78),line,font=f(26,False),fill=SUB)
d.text((60,930),"5 outfits from the Harvest Stall (shown on a Tabby)",font=f(40),fill=INK)
outs=[("c_HarvA.png","Acorn Hat"),("c_HarvB.png","Autumn Scarf"),("c_HarvC.png","Pumpkin Hat"),("c_HarvD.png","Feather Cap"),("c_HarvE.png","Leaf Crown")]
for i,(fn,n) in enumerate(outs):
    x=60+i*500; y=990; w=476; h=440
    card(x,y,w,h); put(fn,x+70,y+20,w-140,h-110)
    d=ImageDraw.Draw(im); tw=d.textlength(n,font=f(34)); d.text((x+(w-tw)/2,y+h-72),n,font=f(34),fill=INK)
d.text((60,1460),"Town Square",font=f(40),fill=INK)
card(60,1520,1500,480); put("d_table.png",90,1540,1440,370)
card(1590,1520,950,480); put("d_board.png",1640,1535,560,440)
d=ImageDraw.Draw(im)
d.text((92,1936),"Great Cat Feast table",font=f(34),fill=INK); d.text((520,1942),"appears for the Friday feast hour",font=f(26,False),fill=SUB)
d.text((2190,1600),"Thankful Board",font=f(34),fill=INK)
for k,l in enumerate(("The giant pie fills","as everyone plays.","Full pie: a reward","for everyone.")):
    d.text((2190,1656+k*36),l,font=f(26,False),fill=SUB)
im.save("harvest-week-concept.png"); print(im.size)

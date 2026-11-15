from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=os.path.dirname(os.path.abspath(__file__))+"/"
FD="/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
lg=lambda s: ImageFont.truetype(FD+"LuckiestGuy-Regular.ttf",int(s)); lo=lambda s: ImageFont.truetype(FD+"LilitaOne-Regular.ttf",int(s))
W,H=2600,2560
im=Image.new("RGB",(W,H),(255,238,205)); d=ImageDraw.Draw(im)
d.rectangle((0,0,W,230),fill=(196,81,47))
d.text((60,40),"HARVEST HOLLOW",font=lg(130),fill=(255,244,176),stroke_width=8,stroke_fill=(90,40,20))
d.text((1330,60),"New limited area concept",font=lo(64),fill=(255,255,255))
d.text((1330,140),"Draft for Derek, 2026-11-14",font=lo(44),fill=(255,220,190))
# area
a=Image.open(S+"a_area.png"); a=a.crop(a.getbbox()); k=min(2480/a.width,1330/a.height); a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS)
panel=(40,260,W-40,1640); d.rounded_rectangle(panel,40,fill=(120,170,215))
d.rounded_rectangle((40,1100,W-40,1640),40,fill=(150,190,225))
ax=(W-a.width)//2; ay=270+(1360-a.height)//2; im.paste(a,(ax,ay),a)
src=Image.open(S+"a_area.png"); bb=src.getbbox()
def lab(text,x,y,dx,dy):   # x,y in the 2000 wide preview of the full render
    px=ax+(x*1.2-bb[0])*k; py=ay+(y*1.2-bb[1])*k
    f=lo(40); tw=d.textlength(text,font=f); lx,ly=px+dx,py+dy
    d.line((px,py,lx,ly),fill=(60,35,25),width=5); d.ellipse((px-9,py-9,px+9,py+9),fill=(60,35,25))
    d.rounded_rectangle((lx-tw/2-20,ly-30,lx+tw/2+20,ly+30),24,fill=(255,250,235),outline=(60,35,25),width=4)
    d.text((lx-tw/2,ly-22),text,font=f,fill=(60,35,25))
lab("Red Barn: Harvest Stall",480,640,-170,-260)
lab("Windmill",820,440,-140,-130)
lab("Corn Maze with a hidden prize",1230,440,330,-200)
lab("Thankful Board and the giant Feast Pie",950,600,330,-330)
lab("Great Cat Feast table",1050,780,60,150)
lab("Apple Orchard and Cider Stand",1500,720,300,-60)
lab("Pumpkin Patch and the Giant Pumpkin",640,980,-330,150) if False else lab("Pumpkin Patch and the Giant Pumpkin",640,1000,-260,-120)
lab("Creek and bridge",1100,1090,250,90)
lab("Gate from Town Square",1290,990,330,-20)
# cats
y0=1670
d.text((60,y0),"8 HARVEST CATS",font=lg(76),fill=(196,81,47)); d.text((760,y0+16),"only in Harvest Hollow, back each autumn",font=lo(46),fill=(110,70,50))
CATS=[("HayBale","Hay Bale","Common",(150,150,150)),("Acorn","Acorn","Common",(150,150,150)),("ApplePie","Apple Pie","Uncommon",(80,170,90)),("Cornstalk","Cornstalk","Uncommon",(80,170,90)),
("PumpkinSpice","Pumpkin Spice","Rare",(70,140,230)),("Cranberry","Cranberry","Epic",(160,90,220)),("MapleLeaf","Maple Leaf","Legendary",(240,170,30)),("HarvestMoon","Harvest Moon","Mythical",(230,70,110))]
cw=(W-80)/8
for i,(key,name,rar,col) in enumerate(CATS):
    x=40+i*cw; box=(x+8,y0+100,x+cw-8,y0+520)
    d.rounded_rectangle(box,28,fill=(70,48,58) if key in("HarvestMoon","MapleLeaf") else (255,250,235),outline=col,width=8)
    c=Image.open(S+f"c_{key}.png").convert("RGBA"); c=c.crop(c.getbbox()); kk=min((cw-50)/c.width,290/c.height); c=c.resize((int(c.width*kk),int(c.height*kk)),Image.LANCZOS)
    im.paste(c,(int(x+cw/2-c.width/2),int(y0+405-c.height)),c)
    f=lo(40); tw=d.textlength(name,font=f); d.text((x+cw/2-tw/2,y0+412),name,font=f,fill=(255,255,255) if key in("HarvestMoon","MapleLeaf") else (60,35,25))
    f=lo(32); tw=d.textlength(rar,font=f); d.rounded_rectangle((x+cw/2-tw/2-16,y0+462,x+cw/2+tw/2+16,y0+506),20,fill=col); d.text((x+cw/2-tw/2,y0+466),rar,font=f,fill=(255,255,255))
# outfits + dates
y1=2230
d.text((60,y1),"5 OUTFITS",font=lg(60),fill=(196,81,47)); d.text((60,y1+70),"swapped for pumpkins",font=lo(36),fill=(110,70,50)); d.text((60,y1+112),"fixed prices, no rolls",font=lo(36),fill=(110,70,50))
for i,(key,name) in enumerate((("HarvA","Acorn Hat"),("HarvB","Autumn Scarf"),("HarvC","Pumpkin Hat"),("HarvD","Feather Cap"),("HarvE","Leaf Crown"))):
    x=440+i*210; c=Image.open(S+f"c_{key}.png").convert("RGBA"); c=c.crop(c.getbbox()); kk=min(180/c.width,200/c.height); c=c.resize((int(c.width*kk),int(c.height*kk)),Image.LANCZOS)
    im.paste(c,(int(x+100-c.width/2),int(y1+215-c.height)),c); f=lo(30); tw=d.textlength(name,font=f); d.text((x+100-tw/2,y1+222),name,font=f,fill=(60,35,25))
d.rounded_rectangle((1540,y1-10,W-40,y1+290),36,fill=(196,81,47))
d.text((1580,y1+8),"DATES",font=lg(56),fill=(255,244,176))
for j,t in enumerate(("Opens Wed Nov 25, 3 PM ET","Great Cat Feast Fri Nov 27, 3 PM ET","Ends Sun Dec 6, back next autumn")):
    d.text((1580,y1+84+j*64),t,font=lo(50),fill=(255,255,255))
im.save(S+"harvest-hollow-concept.png"); print(im.size)

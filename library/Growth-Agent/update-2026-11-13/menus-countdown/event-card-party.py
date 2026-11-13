import math
from PIL import Image, ImageDraw, ImageFont
SRC="/mnt/project-files/Model-Agent/store-and-ads/station-menus-update/CatCafe_Event_Draft_StationMenus.png"
F="/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
OUT="/mnt/project-files/Growth-Agent/update-2026-11-13/menus-countdown/event-card-party.png"
W,H=1920,1080
img=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(img)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=(int(255-110*t),int(170-80*t),int(120+80*t),255))
ray=Image.new("RGBA",(W,H),(0,0,0,0)); rd=ImageDraw.Draw(ray)
for i in range(0,24,2):
    a0=i*math.pi/12; a1=(i+1)*math.pi/12
    rd.polygon([(960,620),(960+2200*math.cos(a0),620+2200*math.sin(a0)),(960+2200*math.cos(a1),620+2200*math.sin(a1))],fill=(255,255,255,26))
img.alpha_composite(ray)
src=Image.open(SRC).convert("RGBA")
# keep the menus (everything under the old title block), feathered at its top edge
cut=360
mask=Image.new("L",(W,H),0); md=ImageDraw.Draw(mask)
for y in range(cut,H):
    md.line([(0,y),(W,y)],fill=min(255,int((y-cut)*255/40)))
img.paste(src,(0,0),mask)
d=ImageDraw.Draw(img)
INK=(46,20,72)
def text(xy,s,font,fill=(255,255,255),sw=14):
    d.text(xy,s,font=font,fill=fill,anchor="mm",stroke_width=sw,stroke_fill=INK)
text((960,135),"UPDATE PARTY!",ImageFont.truetype(F+"LuckiestGuy-Regular.ttf",168),sw=18)
# the subtitle on a gold pill
sub="2x MONEY + FREE GIFTS"; f2=ImageFont.truetype(F+"LilitaOne-Regular.ttf",86)
x0,y0,x1,y1=d.textbbox((960,300),sub,font=f2,anchor="mm")
d.rounded_rectangle([x0-48,y0-26,x1+48,y1+30],60,fill=(255,214,70),outline=INK,width=10)
d.text((960,300),sub,font=f2,fill=INK,anchor="mm")
# sparkles
def spark(cx,cy,r,c):
    d.polygon([(cx,cy-r),(cx+r*0.22,cy-r*0.22),(cx+r,cy),(cx+r*0.22,cy+r*0.22),(cx,cy+r),(cx-r*0.22,cy+r*0.22),(cx-r,cy),(cx-r*0.22,cy-r*0.22)],fill=c,outline=INK,width=4)
for cx,cy,r,c in ((150,120,46,(255,255,255)),(1780,110,50,(255,228,110)),(250,320,32,(255,228,110)),(1680,330,36,(255,255,255))):
    spark(cx,cy,r,c)
img.convert("RGB").save(OUT); print("ok")

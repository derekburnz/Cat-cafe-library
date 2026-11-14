import random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f=lambda s: ImageFont.truetype(F,s)
ORDER=["CafeGhost","LuckyClover","Glitch","Moonstag","Ooze","Djinn","Phoenix","Nebula","Abyss","Excalipurr"]
TINT=[(110,130,190),(60,170,110),(240,150,70),(40,130,80),(90,120,170),(220,180,110),(200,120,90),(170,200,240),(70,190,230),(170,120,220)]
RIM=(0xE2,0xD6,0xFF); BG=(0x16,0x16,0x1D)
def make(W,H,rows,name):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    random.seed(7)
    for _ in range(260):
        x,y=random.random()*W,random.random()*H; r=random.choice((1,1,1,2,2,3))
        v=random.randint(70,170); d.ellipse((x-r,y-r,x+r,y+r),fill=(v,v,int(v*1.1) if v<230 else 255))
    top=int(H*0.34) if W>H else int(H*0.27); cols=10//rows
    cw=W/(cols+0.3); ch=(H-top-int(H*0.03))/rows
    glow=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
    cells=[]
    for i,k in enumerate(ORDER):
        cx=W/2+(i%cols-(cols-1)/2)*cw; cy=top+(i//cols+0.5)*ch
        cells.append((cx,cy)); t=TINT[i]; r=min(cw,ch)*0.5
        gd.ellipse((cx-r,cy-r*0.9,cx+r,cy+r*0.9),fill=tuple(int(c*0.42) for c in t))
    im=ImageChops.screen(im,glow.filter(ImageFilter.GaussianBlur(min(cw,ch)*0.16)))
    for i,k in enumerate(ORDER):
        cx,cy=cells[i]
        a=Image.open(f"f_{k}.png").convert("RGBA"); a=a.crop(a.getbbox())
        s=min(cw*0.78/a.width,ch*0.86/a.height); a=a.resize((int(a.width*s),int(a.height*s)),Image.LANCZOS)
        al=a.getchannel("A").point(lambda v:255 if v>40 else 0).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v:255 if v>110 else 0)
        pad=40; m=Image.new("L",(a.width+2*pad,a.height+2*pad),0); m.paste(al,(pad,pad))
        rw=max(3,int(W/480)); rim=m.filter(ImageFilter.MaxFilter(2*rw+1))
        halo=rim.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*0.55))
        x=int(cx-m.width/2); y=int(cy-m.height/2)
        im.paste(Image.new("RGB",m.size,RIM),(x,y),halo)
        im.paste(Image.new("RGB",m.size,RIM),(x,y),rim)
        im.paste(Image.new("RGB",m.size,(8,8,12)),(x,y),m.filter(ImageFilter.GaussianBlur(0.8)))
        d=ImageDraw.Draw(im); q=f(int(min(cw,ch)*0.34)); tw=d.textlength("?",font=q)
        d.text((cx-tw/2,cy-q.size*0.5),"?",font=q,fill=RIM,stroke_width=max(2,rw),stroke_fill=(30,26,48))
    d=ImageDraw.Draw(im)
    ts=int(W*0.086); T=f(ts); title="10 SECRET CATS"
    tw=d.textlength(title,font=T); ty=int(H*0.085) if W>H else int(H*0.075)
    d.text(((W-tw)/2,ty),title,font=T,fill=(255,244,176),stroke_width=int(ts*0.07),stroke_fill=(40,30,70))
    S_=f(int(ts*0.42)); sub="One hides in every area"; sw=d.textlength(sub,font=S_)
    d.text(((W-sw)/2,ty+ts*1.2),sub,font=S_,fill=RIM)
    tg=f(int(ts*0.24)); tag="ADMIN EVENTS"; gw=d.textlength(tag,font=tg); px=int(W*0.014)
    d.rounded_rectangle((W-gw-px*4,px*1.5,W-px*1.5,px*1.5+tg.size*1.9),tg.size*0.5,fill=(255,107,129))
    d.text((W-gw-px*2.75,px*1.5+tg.size*0.38),tag,font=tg,fill=(255,255,255))
    im.save(name); print(name,im.size)
make(1920,1080,2,"CatCafe_Event_10SecretCats_1920x1080.png")
make(1200,1200,2,"CatCafe_Event_10SecretCats_1200x1200.png")
Image.open("CatCafe_Event_10SecretCats_1920x1080.png").resize((300,169),Image.LANCZOS).save("check_300w.png")

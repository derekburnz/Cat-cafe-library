# Final version (2026-11-15, cut-outs from the models on main). Teaser layout (Derek 2026-11-14 16:11 UTC): Phoenix, Moonstag and Excalipurr shown, the other seven stay dark shapes.
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
FD="/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
CUT="/mnt/project-files/Model-Agent/secrets-event-final-2026-11-16/cutouts/"
lg=lambda s: ImageFont.truetype(FD+"LuckiestGuy-Regular.ttf",int(s))
lo=lambda s: ImageFont.truetype(FD+"LilitaOne-Regular.ttf",int(s))
HERO=[("Moonstag",(60,200,140)),("Phoenix",(255,140,60)),("Excalipurr",(190,150,255))]
DARK=["CafeGhost","LuckyClover","Glitch","Ooze","Djinn","Nebula","Abyss"]
RIM=(0xE2,0xD6,0xFF); BG=(0x16,0x16,0x1D)
def cut(k):
    a=Image.open(CUT+f"f_{k}.png").convert("RGBA"); return a.crop(a.getbbox())
def fit(a,w,h):
    s=min(w/a.width,h/a.height); return a.resize((max(1,int(a.width*s)),max(1,int(a.height*s))),Image.LANCZOS)
def make(W,H,name,icon=False):
    wide=W>H
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im); random.seed(7)
    for _ in range(260):
        x,y=random.random()*W,random.random()*H; r=random.choice((1,1,1,2,2,3)); v=random.randint(70,170)
        d.ellipse((x-r,y-r,x+r,y+r),fill=(v,v,min(255,int(v*1.1))))
    ts=W*(0.082 if wide else 0.098); ty=H*(0.045 if wide else 0.095)
    if icon: ts=W*0.118; ty=H*0.04
    # hero band and dark row
    hy0=ty+ts*(1.95 if wide else 1.8)
    dh=H*(0.21 if wide else 0.17); dy0=H-dh-H*0.03
    if icon: hy0=ty+ts*1.05
    hh=dy0-hy0-H*0.02; hw=W/3.25
    glow=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(glow); spots=[]
    for i,(k,t) in enumerate(HERO):
        cx=W/2+(i-1)*hw*(1.04); cy=hy0+hh/2; spots.append((cx,cy))
        r=min(hw,hh)*0.6; gd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=tuple(int(c*0.6) for c in t))
    im=ImageChops.screen(im,glow.filter(ImageFilter.GaussianBlur(min(hw,hh)*0.17)))
    for i,(k,t) in enumerate(HERO):
        cx,cy=spots[i]; big=1.12 if i==1 else 1.0
        a=fit(cut(k),hw*0.98*big,hh*big if i!=1 else hh*1.04)
        x=int(cx-a.width/2); y=int(hy0+hh-a.height) if i!=1 else int(hy0+hh-a.height+H*0.01)
        sh=Image.new("L",im.size,0); sh.paste(a.getchannel("A"),(x,y))
        im.paste(Image.new("RGB",im.size,t),(0,0),sh.filter(ImageFilter.GaussianBlur(W/110)).point(lambda v:int(v*0.5)))
        im.paste(a,(x,y),a)
    cw=W/(len(DARK)+0.4)
    for i,k in enumerate(DARK):
        cx=W/2+(i-(len(DARK)-1)/2)*cw; cy=dy0+dh/2
        a=fit(cut(k),cw*0.8,dh*0.94)
        al=a.getchannel("A").point(lambda v:255 if v>40 else 0).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v:255 if v>110 else 0)
        pad=30; m=Image.new("L",(a.width+2*pad,a.height+2*pad),0); m.paste(al,(pad,pad))
        rw=max(2,int(W/640)); rim=m.filter(ImageFilter.MaxFilter(2*rw+1))
        halo=rim.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.5))
        x=int(cx-m.width/2); y=int(cy-m.height/2)
        im.paste(Image.new("RGB",m.size,RIM),(x,y),halo); im.paste(Image.new("RGB",m.size,RIM),(x,y),rim)
        im.paste(Image.new("RGB",m.size,(8,8,12)),(x,y),m.filter(ImageFilter.GaussianBlur(0.8)))
        d=ImageDraw.Draw(im); q=lg(min(cw,dh)*0.42); tw=d.textlength("?",font=q)
        d.text((cx-tw/2,cy-q.size*0.42),"?",font=q,fill=RIM,stroke_width=max(2,rw),stroke_fill=(30,26,48))
    d=ImageDraw.Draw(im)
    T=lg(ts); title="10 SECRET CATS"; tw=d.textlength(title,font=T)
    d.text(((W-tw)/2,ty),title,font=T,fill=(255,244,176),stroke_width=int(ts*0.08),stroke_fill=(40,30,70))
    S_=lo(ts*0.44); sub="One hides in every area"; sw=d.textlength(sub,font=S_)
    if not icon: d.text(((W-sw)/2,ty+ts*1.12),sub,font=S_,fill=RIM,stroke_width=int(ts*0.03),stroke_fill=(30,26,48))
    tg=lo(ts*0.26); tag="ADMIN EVENTS"; gw=d.textlength(tag,font=tg); px=int(W*0.012)
    if icon: im.save(name); print(name); return
    d.rounded_rectangle((W-gw-px*4,px*1.3,W-px*1.3,px*1.3+tg.size*1.8),tg.size*0.5,fill=(255,107,129))
    d.text((W-gw-px*2.65,px*1.3+tg.size*0.3),tag,font=tg,fill=(255,255,255))
    im.save(name); print(name,im.size)
make(1920,1080,"CatCafe_Event_10SecretCats_Teaser_1920x1080.png")
make(1200,1200,"CatCafe_Event_10SecretCats_Teaser_1200x1200.png")
Image.open("CatCafe_Event_10SecretCats_Teaser_1920x1080.png").resize((300,169),Image.LANCZOS).save("check_teaser_300w.png")
make(1024,1024,"CatCafe_Icon_10SecretCats_1024.png",icon=True)
Image.open("CatCafe_Icon_10SecretCats_1024.png").resize((512,512),Image.LANCZOS).save("CatCafe_Icon_10SecretCats_512.png")
Image.open("CatCafe_Icon_10SecretCats_1024.png").resize((150,150),Image.LANCZOS).save("check_icon_150.png")

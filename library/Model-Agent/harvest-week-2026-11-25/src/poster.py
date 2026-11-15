from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=os.path.dirname(os.path.abspath(__file__))+"/"
FD="/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
lg=lambda s: ImageFont.truetype(FD+"LuckiestGuy-Regular.ttf",int(s)); lo=lambda s: ImageFont.truetype(FD+"LilitaOne-Regular.ttf",int(s))
def make(W,H,name):
    wide=W>H
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line((0,y,W,y),fill=(int(255-40*t),int(196-70*t),int(120-50*t)))
    sun=Image.new("RGB",(W,H),(255,236,170)); m=Image.new("L",(W,H),0); ImageDraw.Draw(m).ellipse((W*0.5-H*0.55,H*0.1,W*0.5+H*0.55,H*1.2),fill=150)
    im.paste(sun,(0,0),m.filter(ImageFilter.GaussianBlur(H*0.12)))
    a=Image.open(S+"a_area.png"); a=a.crop(a.getbbox())
    k=(W*1.02/a.width) if wide else (H*0.74/a.height); a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS)
    ax=(W-a.width)//2; ay=int(H*0.2) if wide else int(H*0.2)
    sh=Image.new("L",(W,H),0); sh.paste(a.getchannel("A"),(ax,ay+12)); im.paste(Image.new("RGB",(W,H),(110,50,30)),(0,0),sh.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*0.5)))
    im.paste(a,(ax,ay),a)
    d=ImageDraw.Draw(im)
    band=Image.new("RGBA",(W,H),(0,0,0,0)); bd=ImageDraw.Draw(band); bd.rectangle((0,0,W,int(H*0.27)),fill=(120,45,25,150)); im.paste(band,(0,0),band.filter(ImageFilter.GaussianBlur(30)))
    d=ImageDraw.Draw(im)
    ts=W*(0.105 if wide else 0.118); T=lg(ts); title="HARVEST HOLLOW"; tw=d.textlength(title,font=T); ty=H*(0.035 if wide else 0.07)
    d.text(((W-tw)/2,ty),title,font=T,fill=(255,244,176),stroke_width=int(ts*0.085),stroke_fill=(90,35,20))
    sub="New limited area"; Sf=lo(ts*0.46); sw=d.textlength(sub,font=Sf)
    d.text(((W-sw)/2,ty+ts*1.08),sub,font=Sf,fill=(255,255,255),stroke_width=int(ts*0.04),stroke_fill=(90,35,20))
    cats=[("PumpkinSpice",0.2),("HarvestMoon",0.27),("MapleLeaf",0.2)] ; xs=(0.1,0.87,0.3) if wide else (0.14,0.84,0.4)
    for (key,hf),xf in zip(cats,xs):
        c=Image.open(S+f"c_{key}.png").convert("RGBA"); c=c.crop(c.getbbox()); kk=H*(hf+ (0.08 if wide else 0.0))/c.height; c=c.resize((int(c.width*kk),int(c.height*kk)),Image.LANCZOS)
        if xf>0.5: c=c
        x=int(W*xf-c.width/2); y=int(H*0.985-c.height)
        sh=Image.new("L",(W,H),0); sh.paste(c.getchannel("A"),(x,y)); im.paste(Image.new("RGB",(W,H),(255,240,190)),(0,0),sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*0.8)))
        im.paste(c,(x,y),c)
    d=ImageDraw.Draw(im)
    f=lo(ts*0.34); t="OPENS NOV 25"; tw=d.textlength(t,font=f); px=W*0.014
    d.rounded_rectangle((W-tw-px*4,px*1.3,W-px*1.3,px*1.3+f.size*1.8),f.size*0.5,fill=(255,107,129)) if False else None
    bx=(W-tw)/2; by=H*0.93
    d.rounded_rectangle((bx-px*2,by-f.size*0.35,bx+tw+px*2,by+f.size*1.3),f.size*0.6,fill=(196,81,47),outline=(255,244,176),width=max(3,int(W/400)))
    d.text((bx,by),t,font=f,fill=(255,255,255))
    im.save(name); print(name)
make(1920,1080,S+"CatCafe_Event_HarvestHollow_1920x1080.png"); make(1200,1200,S+"CatCafe_Event_HarvestHollow_1200x1200.png")
Image.open(S+"CatCafe_Event_HarvestHollow_1920x1080.png").resize((300,169),Image.LANCZOS).save(S+"check_hollow_300w.png")

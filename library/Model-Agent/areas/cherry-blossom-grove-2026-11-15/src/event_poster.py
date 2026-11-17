from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, random, sys
S=os.path.dirname(os.path.abspath(__file__))+"/"; OUT=sys.argv[1]
FD="/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
lg=lambda s: ImageFont.truetype(FD+"LuckiestGuy-Regular.ttf",int(s)); lo=lambda s: ImageFont.truetype(FD+"LilitaOne-Regular.ttf",int(s))
def make(W,H,name):
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line((0,y,W,y),fill=(int(255-22*t),int(214-52*t),int(228-40*t)))
    sun=Image.new("RGB",(W,H),(255,246,236)); m=Image.new("L",(W,H),0); ImageDraw.Draw(m).ellipse((W*0.5-H*0.6,H*0.1,W*0.5+H*0.6,H*1.25),fill=170)
    im.paste(sun,(0,0),m.filter(ImageFilter.GaussianBlur(H*0.12)))
    a=Image.open(S+"a_area.png").convert("RGBA"); a=a.crop(a.getbbox())
    k=H*0.80/a.height; a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS)
    ax=(W-a.width)//2; ay=int(H*0.205)
    sh=Image.new("L",(W,H),0); sh.paste(a.getchannel("A"),(ax,ay+14)); im.paste(Image.new("RGB",(W,H),(150,60,90)),(0,0),sh.filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*0.45)))
    im.paste(a,(ax,ay),a)
    band=Image.new("RGBA",(W,H),(0,0,0,0)); bd=ImageDraw.Draw(band); bd.rectangle((0,0,W,int(H*0.25)),fill=(170,60,100,150)); im.paste(band,(0,0),band.filter(ImageFilter.GaussianBlur(30)))
    random.seed(7); pet=Image.new("RGBA",(W,H),(0,0,0,0))
    for _ in range(70):                                            # drifting petals
        x,y=random.uniform(0,W),random.uniform(H*0.2,H); s=random.uniform(10,26)
        p=Image.new("RGBA",(int(s*2),int(s*2)),(0,0,0,0)); ImageDraw.Draw(p).ellipse((s*0.2,s*0.6,s*1.8,s*1.4),fill=random.choice([(255,190,210,235),(255,214,226,235),(255,160,190,235)]))
        p=p.rotate(random.uniform(0,180),expand=True); pet.alpha_composite(p,(int(min(x,W-p.width)),int(min(y,H-p.height))))
    im.paste(pet,(0,0),pet)
    d=ImageDraw.Draw(im)
    title="CHERRY BLOSSOM GROVE"; ts=W*0.086; T=lg(ts)
    while d.textlength(title,font=T)>W*0.94: ts*=0.98; T=lg(ts)
    tw=d.textlength(title,font=T); ty=H*0.04
    d.text(((W-tw)/2,ty),title,font=T,fill=(255,240,246),stroke_width=int(ts*0.09),stroke_fill=(120,30,70))
    sub="New area"; Sf=lo(ts*0.52); sw=d.textlength(sub,font=Sf)
    d.text(((W-sw)/2,ty+ts*1.12),sub,font=Sf,fill=(255,255,255),stroke_width=int(ts*0.045),stroke_fill=(120,30,70))
    f=lo(ts*0.42); t="COMING SOON"; tw=d.textlength(t,font=f); px=W*0.014; bx=(W-tw)/2; by=H*0.925
    d.rounded_rectangle((bx-px*2,by-f.size*0.35,bx+tw+px*2,by+f.size*1.3),f.size*0.6,fill=(214,72,120),outline=(255,240,246),width=max(3,int(W/400)))
    d.text((bx,by),t,font=f,fill=(255,255,255))
    im.save(name); print(name)
make(1920,1080,OUT+"/CatCafe_Event_CherryBlossomGrove_1920x1080.png")

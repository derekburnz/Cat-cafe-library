import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R="/home/user/Cat-Cafe/docs/growth/store-art/"
FD="/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
LG=FD+"LuckiestGuy-Regular.ttf"; LO=FD+"LilitaOne-Regular.ttf"
INK=(58,36,28)
park=Image.open(R+"2026-11-02-set3/CatCafe_Thumb_N_PlayerCatch_v2.png").convert("RGB").crop((600,300,1900,1050))
cafe=Image.open(R+"2026-11-02/CatCafe_Thumb_G_CatsServe.png").convert("RGB").crop((0,60,1200,960))
cat=Image.open("tabby.png").convert("RGBA"); cat=cat.crop(cat.getbbox())
def rr(size,rad,fill):
    m=Image.new("RGBA",size,(0,0,0,0)); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),rad,fill=fill); return m
def device(screen,w,h,bezel,rad,body=(44,40,52)):
    d=rr((w,h),rad,body+(255,))
    s=screen.copy(); sw,sh=w-2*bezel,h-2*bezel
    k=max(sw/s.width,sh/s.height); s=s.resize((int(s.width*k)+1,int(s.height*k)+1),Image.LANCZOS)
    s=s.crop(((s.width-sw)//2,(s.height-sh)//2,(s.width-sw)//2+sw,(s.height-sh)//2+sh))
    m=Image.new("L",(sw,sh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sw-1,sh-1),max(4,rad-bezel),fill=255)
    d.paste(s,(bezel,bezel),m)
    hl=Image.new("RGBA",(w,h),(0,0,0,0)); ImageDraw.Draw(hl).polygon([(bezel,bezel),(int(w*0.45),bezel),(int(w*0.2),h-bezel),(bezel,h-bezel)],fill=(255,255,255,26))
    return Image.alpha_composite(d,hl)
def gamepad(w):
    h=int(w*0.66); S=4; W,H=w*S,h*S
    g=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
    body=(250,243,228); edge=INK+(255,)
    def blob(fill,grow=0):
        d.rounded_rectangle((W*0.12-grow,H*0.12-grow,W*0.88+grow,H*0.66+grow),H*0.22,fill=fill)
        for sx in (0.2,0.8):
            d.ellipse((W*sx-W*0.17-grow,H*0.3-grow,W*sx+W*0.17+grow,H*0.98+grow),fill=fill)
    blob(edge,W*0.018); blob(body+(255,))
    # d-pad
    cx,cy,a,t=W*0.27,H*0.38,W*0.075,W*0.027
    d.rounded_rectangle((cx-a,cy-t,cx+a,cy+t),t*0.4,fill=(70,62,80,255)); d.rounded_rectangle((cx-t,cy-a,cx+t,cy+a),t*0.4,fill=(70,62,80,255))
    # four plain buttons
    cx,cy,o,r=W*0.73,H*0.38,W*0.062,W*0.034
    for (dx,dy),col in zip(((0,-1),(1,0),(0,1),(-1,0)),((143,211,193),(255,107,129),(242,193,78),(95,168,255))):
        d.ellipse((cx+dx*o-r,cy+dy*o-r,cx+dx*o+r,cy+dy*o+r),fill=col+(255,),outline=edge,width=int(W*0.006))
    for sx,sy in ((0.4,0.58),(0.6,0.58)):                                    # sticks
        r=W*0.06; d.ellipse((W*sx-r,H*sy-r,W*sx+r,H*sy+r),fill=(70,62,80,255)); r*=0.62; d.ellipse((W*sx-r,H*sy-r,W*sx+r,H*sy+r),fill=(110,100,124,255))
    for sx in (0.455,0.545):
        d.rounded_rectangle((W*sx-W*0.022,H*0.3,W*sx+W*0.022,H*0.335),H*0.02,fill=(200,186,170,255))
    return g.resize((w,h),Image.LANCZOS)
def shadowed(base,layer,pos,blur=18,off=(0,16),alpha=110):
    sh=Image.new("RGBA",base.size,(0,0,0,0)); a=layer.getchannel("A").point(lambda v:int(v*alpha/255))
    sh.paste((40,24,20,255),(pos[0]+off[0],pos[1]+off[1]),a); sh=sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh); base.alpha_composite(layer,pos)
def text(img,s,font,size,cx,y,fill,sw,stroke=INK):
    f=ImageFont.truetype(font,size); d=ImageDraw.Draw(img); w=d.textlength(s,font=f)
    d.text((cx-w/2,y+max(4,size//12)),s,font=f,fill=stroke,stroke_width=sw,stroke_fill=stroke)
    d.text((cx-w/2,y),s,font=f,fill=fill,stroke_width=sw,stroke_fill=stroke)
def make(W,H,name):
    im=Image.new("RGBA",(W,H),(143,211,193,255)); d=ImageDraw.Draw(im)
    cx,cy=W/2,H*0.62
    for k in range(24):                                                      # sunburst
        if k%2==0:
            a0,a1=2*math.pi*k/24,2*math.pi*(k+1)/24; Rr=W*1.5
            d.polygon([(cx,cy),(cx+Rr*math.cos(a0),cy+Rr*math.sin(a0)),(cx+Rr*math.cos(a1),cy+Rr*math.sin(a1))],fill=(160,222,205,255))
    glow=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(glow).ellipse((cx-W*0.3,cy-W*0.3,cx+W*0.3,cy+W*0.3),fill=(255,249,226,210))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(W*0.05)))
    wide=W>H
    u=W/1920 if wide else W/1200
    if wide:
        tab=device(cafe,int(600*u),int(440*u),int(22*u),int(40*u)).rotate(7,expand=True,resample=Image.BICUBIC)
        ph=device(park,int(520*u),int(250*u),int(14*u),int(34*u)).rotate(-8,expand=True,resample=Image.BICUBIC)
        gp=gamepad(int(470*u)).rotate(6,expand=True,resample=Image.BICUBIC)
        shadowed(im,tab,(int(40*u),int(430*u))); shadowed(im,ph,(int(1330*u),int(400*u))); shadowed(im,gp,(int(1370*u),int(690*u)))
        c=cat.resize((int(cat.width*640*u/cat.height),int(640*u)),Image.LANCZOS); shadowed(im,c,(int(cx-c.width/2),int(H-c.height-30*u)),blur=22,off=(0,20))
        text(im,"BETTER ON EVERY DEVICE",LG,int(136*u),W/2,int(104*u),(255,244,176),int(12*u))
        text(im,"Phone, iPad and Controller",LO,int(84*u),W/2,int(262*u),(255,255,255),int(8*u))
    else:
        tab=device(cafe,int(470*u),int(350*u),int(18*u),int(32*u)).rotate(7,expand=True,resample=Image.BICUBIC)
        ph=device(park,int(400*u),int(196*u),int(12*u),int(28*u)).rotate(-8,expand=True,resample=Image.BICUBIC)
        gp=gamepad(int(360*u)).rotate(6,expand=True,resample=Image.BICUBIC)
        shadowed(im,tab,(int(20*u),int(470*u))); shadowed(im,ph,(int(760*u),int(480*u))); shadowed(im,gp,(int(800*u),int(800*u)))
        c=cat.resize((int(cat.width*600*u/cat.height),int(600*u)),Image.LANCZOS); shadowed(im,c,(int(cx-c.width/2),int(H-c.height-40*u)),blur=22,off=(0,20))
        text(im,"BETTER ON",LG,int(150*u),W/2,int(110*u),(255,244,176),int(12*u))
        text(im,"EVERY DEVICE",LG,int(150*u),W/2,int(245*u),(255,244,176),int(12*u))
        text(im,"Phone, iPad and Controller",LO,int(72*u),W/2,int(398*u),(255,255,255),int(7*u))
    f=ImageFont.truetype(LO,int(40*u)); d=ImageDraw.Draw(im); tag="ADMIN EVENTS"; tw=d.textlength(tag,font=f); p=int(18*u)
    d.rounded_rectangle((W-tw-p*3.2,p,W-p,p+int(64*u)),int(22*u),fill=(255,107,129,255),outline=INK,width=max(3,int(5*u)))
    d.text((W-tw-p*2.1,p+int(10*u)),tag,font=f,fill=(255,255,255))
    im.convert("RGB").save(name); print(name)
make(1920,1080,"CatCafe_Event_BetterOnEveryDevice_1920x1080.png")
make(1200,1200,"CatCafe_Event_BetterOnEveryDevice_1200x1200.png")
Image.open("CatCafe_Event_BetterOnEveryDevice_1920x1080.png").resize((300,169),Image.LANCZOS).save("check_300w.png")

from PIL import Image, ImageDraw, ImageFont
import textwrap
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; Rg="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F=lambda s,b=True: ImageFont.truetype(B if b else Rg,s)
P="/mnt/project-files/"
INK=(74,52,40); SUB=(120,90,70); GREEN=(38,140,84)
items=[
 (1,"Look at the Rare Cats tab in Studio","Before 3 PM Toronto (step 5b)",[P+"Gameplay-Engineer/for-derek-2026-11-12/rare-cats-chat-tab-new-rules-3053.png"],None),
 (2,"Keep the PC ready for launch","Leave it on until after 6 PM",[],["PC on, Studio open, Chrome signed in","to Roblox.","","Play only in your own Studio window","or in the live game."]),
 (3,"After launch: two PowerShell pastes","Paste both when asked",[],["1. Delete 101 merged branches.","2. Fix the hourly usage check.","","You get the two lines to paste","after the launch."]),
 (4,"A real console run","When you have time (#2871)",[],["Play the game once on a real console","and say what feels off.","","Not needed for today's launch."]),
]
TW,TH,PIC=1180,620,620; M=30; cols=2; rows=(len(items)+1)//2
W=M+cols*(TW+M); H=130+rows*(TH+M)+10
im=Image.new("RGB",(W,H),(253,246,232)); d=ImageDraw.Draw(im)
d.text((M,30),"Still needed from you",font=F(64),fill=INK)
d.text((M+900,56),"Four things, in order. Green says when.",font=F(28,False),fill=SUB)
for n,(num,cap,rec,pics,text) in enumerate(items):
    x=M+(n%cols)*(TW+M); y=130+(n//cols)*(TH+M)
    d.rounded_rectangle((x,y,x+TW,y+TH),28,fill=(255,252,244),outline=(232,214,190),width=4)
    d.ellipse((x+20,y+18,x+140,y+138),fill=(255,140,60)); d.text((x+80,y+78),str(num),font=F(84),fill="white",anchor="mm")
    d.text((x+165,y+28),cap,font=F(44),fill=INK)
    d.text((x+165,y+88),rec,font=F(34),fill=GREEN)
    ax,ay,aw,ah=x+24,y+160,TW-48,TH-184
    if pics:
        h_each=(ah-(len(pics)-1)*14)//len(pics)
        for i,p in enumerate(pics):
            a=Image.open(p).convert("RGB"); k=min(aw/a.width,h_each/a.height)
            a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS)
            px=ax+(aw-a.width)//2; py=ay+i*(h_each+14)+(h_each-a.height)//2
            im.paste(a,(px,py)); d.rectangle((px,py,px+a.width,py+a.height),outline=(232,214,190),width=2)
    else:
        d.rounded_rectangle((ax,ay,ax+aw,ay+ah),18,fill=(248,238,220))
        for i,l in enumerate(text): d.text((ax+40,ay+50+i*62),l,font=F(40,False),fill=INK)
im.save("/mnt/project-files/Model-Agent/for-derek-2026-11-12/waiting-on-derek.png",optimize=True); print(im.size)

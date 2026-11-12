from PIL import Image, ImageDraw, ImageFont
import textwrap
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; Rg="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F=lambda s,b=True: ImageFont.truetype(B if b else Rg,s)
P="/mnt/project-files/"
INK=(74,52,40); SUB=(120,90,70); GREEN=(38,140,84)
items=[
 (1,"Secret cats on after launch","Yes",[P+"Model-Agent/for-derek-2026-11-11/secret-cats-built-3470.png"],None),
 (2,"Secret cats in ads: which look","Dark shape (top right ad)",[P+"Model-Agent/for-derek-2026-11-11/secret-cats-lucky-charm-drafts.png"],None),
 (3,"Rare Cats chat tab for launch","Keep off for launch",[P+"Gameplay-Engineer/for-derek-2026-11-12/rare-cats-chat-tab-3053.png"],None),
 (4,"Opening cutscene off after launch","Yes",[],["New players skip the opening cutscene","and loading screen and go straight to","the first tutorial step.","","One switch. Easy to turn back on","if 2 minute and 5 minute play time drops."]),
 (5,"Away notification text","Yes",[],["Sent once a day, 12 hours after leaving:","","\"Your cats earned {amount} while","you were away!\" (with a paw)"]),
 (6,"Saturday update picture and contents","Yes",[P+"Model-Agent/for-derek-2026-11-11/saturday-update-picture-draft.png"],None),
 (7,"Golden Pond pass and fish trading","A: accept it, with a 24 hour wait",[],["The R$99 Golden Pond pass makes 2x golden","fish. With fish trading on, an owner could","pass fish to other accounts.","","A: Accept it. 250 fish a day cap, and no fish","    trades for 24 hours after buying the pass.","B: Pond fish can never be traded (more code)."]),
 (8,"First rescue call-out and pointer","Yes",[P+"Motion-FX-Agent/for-derek-2026-11-12/stuck-cat-call-sketch-2912.png",P+"Gameplay-Engineer/for-derek-2026-11-12/stuck-cat-goal-card-2912.png"],None),
]
TW,TH,PIC=1180,860,620; M=30; cols=2; rows=(len(items)+1)//2
W=M+cols*(TW+M); H=130+rows*(TH+M)+10
im=Image.new("RGB",(W,H),(253,246,232)); d=ImageDraw.Draw(im)
d.text((M,30),"Waiting on your OK",font=F(64),fill=INK)
d.text((M+760,56),"Reply with the number and yes, no or the option. Green is the recommended pick.",font=F(28,False),fill=SUB)
for n,(num,cap,rec,pics,text) in enumerate(items):
    x=M+(n%cols)*(TW+M); y=130+(n//cols)*(TH+M)
    d.rounded_rectangle((x,y,x+TW,y+TH),28,fill=(255,252,244),outline=(232,214,190),width=4)
    d.ellipse((x+20,y+18,x+140,y+138),fill=(255,140,60)); d.text((x+80,y+78),str(num),font=F(84),fill="white",anchor="mm")
    d.text((x+165,y+28),cap,font=F(44),fill=INK)
    d.text((x+165,y+88),"Recommended: "+rec,font=F(34),fill=GREEN)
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
im.save("/mnt/project-files/Model-Agent/for-derek-2026-11-12/waiting-on-derek.png",optimize=True); im.save("sheet.png"); print(im.size)

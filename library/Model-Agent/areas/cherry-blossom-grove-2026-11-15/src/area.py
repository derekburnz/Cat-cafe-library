"""Cherry Blossom Grove: concept model of a future area (a player's idea, saved by Derek 2026-11-14). Stand-alone, concept only."""
import math, os, sys, random
HERE='/tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/wt-harea/assets/cat-cafe/blender'
sys.path.insert(0, HERE)
import bpy
import common, palette, rbx_export, areakit
from common import Builder
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rbx')
common.reset_scene()
png=os.path.join(OUT,'pal.png'); palette.write_palette_png(png); mat=common.palette_material(png)
rz=lambda d: (math.radians(d),"Z"); rx=lambda d:(math.radians(d),"X"); ry=lambda d:(math.radians(d),"Y")
random.seed(7)
b,g,wt=Builder(),Builder(),Builder()
W,D=150.0,120.0
PINK=("blush","fur_rose","fur_bubblegum","apron_pink","fur_strawberry")
RED="bowl_red"; ROOF="fur_slate"; WOODD="dark_wood"; STONE="fur_pewter"

def cherry(x,y,h=None):
    h=h or random.uniform(10,15); r=h*0.36
    b.cyl_base((x,y,0.3),0.7,h*0.55,"fur_bramble",segments=8,bevel=False,radius2=0.45)
    b.box((x+r*0.35,y,0.3+h*0.5),(r*0.9,0.4,0.4),"fur_bramble",bevel=False,rot=ry(-35))
    b.box((x-r*0.35,y,0.3+h*0.5),(r*0.9,0.4,0.4),"fur_bramble",bevel=False,rot=ry(35))
    c=random.sample(PINK,3)
    b.ico((x,y,0.3+h*0.78),r,c[0]); b.ico((x+r*0.75,y-r*0.2,0.3+h*0.66),r*0.68,c[1]); b.ico((x-r*0.7,y+r*0.25,0.3+h*0.68),r*0.7,c[2])
    b.ico((x+r*0.1,y+r*0.6,0.3+h*0.9),r*0.55,"offwhite" if random.random()<0.3 else c[1])
    for _ in range(7):
        a=random.uniform(0,6.28); d=random.uniform(1,r*1.5)
        b.box((x+d*math.cos(a),y+d*math.sin(a),0.36),(0.7,0.7,0.05),random.choice(PINK),bevel=False,rot=rz(random.uniform(0,90)))
def lantern(x,y,s=1.0):
    b.box_base((x,y,0.3),(1.6*s,1.6*s,0.4*s),STONE,bevel=False); b.box_base((x,y,0.7*s),(0.7*s,0.7*s,2.2*s),STONE,bevel=False)
    b.box_base((x,y,2.9*s),(1.5*s,1.5*s,0.3*s),STONE,bevel=False); g.box_base((x,y,3.2*s),(1.0*s,1.0*s,1.0*s),"lamp_warm",bevel=False)
    b.cyl_base((x,y,4.2*s),1.3*s,0.8*s,"fur_gunmetal",segments=4,bevel=False,radius2=0.2*s); 
def roof(x,y,z,w,d,h=1.6,col=ROOF):
    """a flared tier: wide thin slab, a smaller one over it, upturned corner tips"""
    b.box_base((x,y,z),(w,d,0.35),col,bevel=False); b.box_base((x,y,z+0.35),(w*0.78,d*0.78,h*0.45),col,bevel=False); b.box_base((x,y,z+0.35+h*0.45),(w*0.5,d*0.5,h*0.45),col,bevel=False)
    for sx in (-1,1):
        for sy in (-1,1):
            b.box((x+sx*(w/2-0.2),y+sy*(d/2-0.2),z+0.55),(1.3,1.3,0.35),"gold_mid",bevel=False,rot=rz(45))
def torii(x,y,w=12,h=11,yaw=0):
    for sx in (-1,1):
        b.cyl_base((x+sx*w/2,y,0.3),0.75,h,RED,segments=10,bevel=False,radius2=0.6); b.box_base((x+sx*w/2,y,0.3),(1.9,1.9,0.7),"fur_ink",bevel=False)
    b.box((x,y,h-1.6),(w+2.5,0.7,0.8),RED,bevel=False); b.box((x,y,h+0.6),(w+5,1.1,0.9),RED,bevel=False); b.box((x,y,h+1.3),(w+6.4,1.4,0.5),"fur_ink",bevel=False)
    b.box((x,y,h-0.5),(0.7,0.6,1.5),RED,bevel=False)
def bamboo(x,y):
    for _ in range(6):
        dx,dy=random.uniform(-1.6,1.6),random.uniform(-1.6,1.6); h=random.uniform(9,14)
        b.cyl_base((x+dx,y+dy,0.3),0.28,h,"fur_fern",segments=6,bevel=False); b.ico((x+dx,y+dy,h+0.2),1.1,"leaf_green",scale=(1,1,0.6))

# ground: grass, a low cliff along the back, paths of pale paving
b.box_base((0,0,-1),(W,D,1.3),"leaf_green",bevel=False)
for seg in ((0,-40,8,38,0),(0,-6,8,34,0),(-24,14,30,6,-20),(26,10,30,6,20)):
    x,y,w,d,r=seg; b.box_base((x,y,0.3),(w,d,0.05),"paving_light",bevel=False,rot=rz(r))
b.cyl_base((0,-22,0.3),13,0.07,"paving_sand",segments=24,bevel=False)
# cliff and the waterfalls, back left
for k in range(9):
    x=-70+k*8.5; h=18-abs(k-3)*1.6+random.uniform(-1,1)
    b.box_base((x,52-(k%2)*2,0.3),(9.5,12,h),STONE if k%2 else "fur_slate",bevel=False)
    b.box_base((x,52-(k%2)*2,0.3+h),(9.5,12,0.6),"fur_moss",bevel=False)
    if k in (1,6): cherry(x,52,9)
for x,wd,h in ((-53,6,17),(-36,8,18.5),(-19,5,16)):
    wt.box_base((x,44.6,0.4),(wd,0.5,h),"fish_blue",bevel=False); wt.box_base((x-wd*0.2,44.3,0.4),(wd*0.25,0.4,h),"fish_belly",bevel=False)
    g.ico((x,43,0.9),wd*0.55,"offwhite",scale=(1,0.7,0.4))
# the pond with koi, lily pads, rocks and stepping stones
PX,PY=-34,22
pond=[(PX,PY,22,15),(PX+14,PY-6,13,10),(PX-10,PY+10,14,10)]
for x,y,rx_,ry_ in pond:
    b.cyl_base((x,y,0.24),1,0.08,"paving_sand",segments=24,bevel=False,scale=(rx_+1.4,ry_+1.4,1))
    wt.cyl_base((x,y,0.3),1,0.16,"fish_blue",segments=24,bevel=False,scale=(rx_,ry_,1))
for _ in range(9):
    x,y=PX+random.uniform(-16,14),PY+random.uniform(-8,10); a=random.uniform(0,180)
    g.box((x,y,0.5),(1.6,0.6,0.05),random.choice(("fur_marmalade","offwhite","gold_mid","bowl_red")),bevel=False,rot=rz(a))
for _ in range(10):
    x,y=PX+random.uniform(-17,15),PY+random.uniform(-9,11)
    b.cyl_base((x,y,0.47),1.0,0.05,"leaf_dark",segments=8,bevel=False)
    if random.random()<0.5: b.ico((x,y,0.68),0.4,"blush")
for k in range(7):
    b.cyl_base((PX+16-k*0.4,PY-15+k*2.6+0,0.3),1.3,0.35,STONE,segments=8,bevel=False) if False else None
for x,y,r in ((PX-22,PY-4,2.6),(PX+22,PY+6,2.2),(PX+6,PY+16,2.8),(PX-4,PY-15,2.0)):
    b.ico((x,y,0.8),r,STONE,scale=(1,1,0.7)); b.ico((x+r*0.8,y+0.5,0.5),r*0.55,"fur_slate",scale=(1,1,0.7))
# the red arched bridge over the pond's narrow part
bx,by=PX+3,PY+1
for k in range(11):
    t=(k-5)/5; b.box_base((bx+t*9.5,by,0.9+2.6*(1-t*t)),(2.2,5.0,0.45),RED,bevel=False,rot=ry(t*24))
for sy in (-1,1):
    for t in (-1,-0.5,0,0.5,1):
        b.box_base((bx+t*9.5,by+sy*2.4,0.9+2.6*(1-t*t)),(0.45,0.45,2.2),RED,bevel=False)
        g.ico((bx+t*9.5,by+sy*2.4,3.3+2.6*(1-t*t)),0.36,"gold_light") if abs(t)==1 or t==0 else None
    for k in range(10):
        t=(k-4.5)/5; b.box((bx+t*9.5,by+sy*2.4,2.7+2.6*(1-t*t)),(2.2,0.3,0.3),RED,bevel=False,rot=ry(t*24))
# the great torii at the gate, a row of small ones up the path
torii(0,-50,14,13)
for k in range(5): torii(0,-38+k*4.2,8.5,7.5)
# the pagoda, back middle on a stone base
gx,gy=6,40
b.box_base((gx,gy,0.3),(24,24,1.6),STONE,bevel=False); b.box_base((gx,gy-13,0.3),(8,3,0.8),STONE,bevel=False)
z=1.9
for i,(w,hh) in enumerate(((16,6.5),(13,5.5),(10,5),(7,4.5))):
    b.box_base((gx,gy,z),(w,w,hh),"fur_vanilla",bevel=False)
    for sx in (-1,1):
        for sy in (-1,1): b.box_base((gx+sx*(w/2-0.3),gy+sy*(w/2-0.3),z),(0.8,0.8,hh),RED,bevel=False)
    b.box_base((gx,gy,z+hh-0.9),(w+0.3,w+0.3,0.6),RED,bevel=False)
    g.box((gx,gy-w/2-0.05,z+hh*0.5),(w*0.4,0.2,hh*0.42),"lamp_warm",bevel=False)
    for dx in (-1,1): g.box((gx+dx*w*0.36,gy-w/2-0.05,z+hh*0.5),(w*0.14,0.2,hh*0.3),"lamp_warm",bevel=False)
    roof(gx,gy,z+hh,w+7,w+7,1.8); z+=hh+1.9
b.cyl_base((gx,gy,z),0.35,5,"gold_mid",segments=6,bevel=False); 
for k in range(3): b.cyl_base((gx,gy,z+1+k*1.2),0.9-k*0.2,0.3,"gold_light",segments=8,bevel=False)
b.box_base((gx,gy-8.2,1.9),(4,0.5,5),"dark_wood",bevel=False)
# the tea house on stilts, right, with a deck and paper screens
tx,ty=46,22
for dx in (-8,0,8):
    for dy in (-5,5): b.box_base((tx+dx,ty+dy,0.3),(0.8,0.8,2.2),WOODD,bevel=False)
b.box_base((tx,ty-1,2.5),(22,15,0.5),"caramel_wood",bevel=False)
b.box_base((tx,ty+1,3.0),(18,9,6.5),"fur_vanilla",bevel=False)
for dx in (-6,-2,2,6): g.box((tx+dx,ty-3.55,6.0),(3.2,0.2,4.4),"pearl",bevel=False); b.box((tx+dx,ty-3.65,6.0),(0.25,0.2,4.4),WOODD,bevel=False); b.box((tx+dx,ty-3.65,6.0),(3.2,0.2,0.25),WOODD,bevel=False)
for dx in (-9,9): b.box_base((tx+dx,ty-3.4,3.0),(0.7,0.7,6.5),WOODD,bevel=False)
roof(tx,ty+1,9.5,25,15,2.4)
for k in range(4): b.box_base((tx-12.5-k*1.2,ty-4,0.3+ (3-k)*0.55),(1.3,5,0.55),"caramel_wood",bevel=False)
for dx in (-5,5): g.cyl((tx+dx,ty-7.5,7.2),0.9,1.6,"bowl_red",segments=8,bevel=False); b.box((tx+dx,ty-7.5,8.6),(0.15,0.15,1.2),WOODD,bevel=False)
b.box_base((tx-3,ty-6,3.0),(3.2,3.2,0.9),"dark_wood",bevel=False); b.cyl_base((tx-3,ty-6,3.9),0.5,0.5,"offwhite",segments=8,bevel=False)
# the zen sand garden, front right: raked sand, three rocks, a bamboo fence
zx,zy=42,-22
b.box_base((zx,zy,0.3),(34,24,0.12),"fur_vanilla",bevel=False)
for k in range(11): b.box_base((zx,zy-10.5+k*2.1,0.42),(32,0.35,0.04),"fur_oat",bevel=False)
for x,y,r in ((zx-8,zy+3,2.6),(zx+6,zy-4,2.0),(zx+10,zy+6,1.5)):
    b.cyl_base((x,y,0.43),r*1.9,0.04,"fur_oat",segments=16,bevel=False); b.cyl_base((x,y,0.47),r*1.45,0.04,"fur_vanilla",segments=16,bevel=False)
    b.ico((x,y,0.9),r,"fur_slate",scale=(1,0.85,0.9)); b.box_base((x,y,0.9+r*0.7),(r*0.9,r*0.8,0.2),"fur_moss",bevel=False)
for sx,sy,w,d in ((0,-12.3,34.6,0.5),(0,12.3,34.6,0.5),(17.3,0,0.5,24.6)):
    b.box_base((zx+sx,zy+sy,0.3),(w,d,0.5),"dark_wood",bevel=False)
# front left: the wishing tree, the biggest cherry, with a rope and paper charms, benches round it
wx,wy=-40,-24
b.cyl_base((wx,wy,0.3),7,0.5,STONE,segments=12,bevel=False); b.cyl_base((wx,wy,0.8),6,0.2,"fur_moss",segments=12,bevel=False)
b.cyl_base((wx,wy,1.0),1.8,10,"fur_bramble",segments=10,bevel=False,radius2=1.1)
b.cyl_base((wx,wy,4.2),1.75,0.5,"offwhite",segments=10,bevel=False)
for k in range(6): g.box((wx+1.8*math.cos(k*1.05),wy+1.8*math.sin(k*1.05),3.6),(0.5,0.1,0.9),"offwhite",bevel=False,rot=rz(math.degrees(k*1.05)+90))
for (dx,dy,dz,r,c) in ((0,0,15,7.5,"blush"),(5,-1,12.5,5.2,"fur_rose"),(-5,2,13,5.4,"fur_bubblegum"),(1,4.5,17,4.6,"offwhite"),(-1,-4.5,13.5,4.8,"apron_pink")):
    b.ico((wx+dx,wy+dy,dz),r,c)
for a in (30,150,270):
    x,y=wx+10*math.cos(math.radians(a)),wy+10*math.sin(math.radians(a))
    b.box_base((x,y,0.9),(4,1.4,0.3),"caramel_wood",bevel=False,rot=rz(a+90)); b.box_base((x,y,0.3),(3,1,0.6),STONE,bevel=False,rot=rz(a+90))
# trees, bamboo, lanterns, petals
for k in range(14):
    x=-W/2+8+k*10.3
    if abs(x)>10: cherry(x+random.uniform(-1,1),-D/2+7+random.uniform(-1,2))
for k in range(8):
    for sx in (-1,1): cherry(sx*(W/2-7)+random.uniform(-1,1),-D/2+16+k*12.5+random.uniform(-2,2))
for x,y in ((-14,-12),(14,-12),(-20,-40),(20,-40),(22,26),(-8,22),(26,44),(62,44),(70,-2),(-66,-6),(-60,-44),(24,-2)):
    cherry(x,y)
for x,y in ((60,48),(66,40),(-70,30),(-66,38),(70,-44),(64,-48)): bamboo(x,y)
for x,y in ((-6,-34),(6,-34),(-6,-10),(6,-10),(-14,6),(18,2),(30,14),(-12,34),(24,30),(-52,-12),(-28,-16),(26,-22)):
    lantern(x,y)
for x,y in ((-9,-22),(9,-22)): lantern(x,y,1.5)
for _ in range(150):
    x,y=random.uniform(-W/2+4,W/2-4),random.uniform(-D/2+4,40)
    b.box((x,y,0.37),(0.7,0.7,0.05),random.choice(PINK),bevel=False,rot=rz(random.uniform(0,90)))
# low wall all round with tiled caps, open at the gate
for k in range(int(W/6)):
    x=-W/2+3+k*6
    if abs(x)>9: b.box_base((x,-D/2+1.2,0.3),(6,1.2,3.4),"fur_vanilla",bevel=False); b.box_base((x,-D/2+1.2,3.7),(6.2,2.2,0.6),ROOF,bevel=False)
for k in range(int(D/6)):
    y=-D/2+3+k*6
    for sx in (-1,1): b.box_base((sx*(W/2-1.2),y,0.3),(1.2,6,3.4),"fur_vanilla",bevel=False); b.box_base((sx*(W/2-1.2),y,3.7),(2.2,6.2,0.6),ROOF,bevel=False)
objs=[b.finalize("CatCafe_Cherry_Area",mat), g.finalize("CatCafe_Cherry_Area_Glow",mat), wt.finalize("CatCafe_Cherry_Area_Water",mat)]
rbx_export.write_model(objs,"CatCafe_Cherry_Area",OUT); print("wrote area")

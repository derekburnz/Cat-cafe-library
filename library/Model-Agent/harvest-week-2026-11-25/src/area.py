"""Harvest Hollow: concept model of a limited Harvest area (Derek 2026-11-14 16:13 UTC). Stand-alone, concept only."""
import math, os, sys, random
HERE='/tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/wt-harvest/assets/cat-cafe/blender'
sys.path.insert(0, HERE)
import bpy
import common, palette, rbx_export, areakit
from common import Builder
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rbx')
common.reset_scene()
png=os.path.join(OUT,'pal.png'); palette.write_palette_png(png); mat=common.palette_material(png)
rz=lambda d: (math.radians(d),"Z"); rx=lambda d:(math.radians(d),"X"); ry=lambda d:(math.radians(d),"Y")
random.seed(11)
AUT=("fur_marmalade","bowl_red","fur_golden","fur_ginger","fur_rust_red","eye_amber")
b,g=Builder(),Builder()
W,D=150.0,120.0

def pumpkin(c,r,sw="fur_marmalade"):
    x,y,z=c
    for k in range(6):
        a=math.radians(60*k)
        b.ico((x+0.42*r*math.cos(a),y+0.42*r*math.sin(a),z+r*0.6),r*0.68,sw,scale=(1,1,0.85))
    b.box((x,y,z+r*1.3),(r*0.25,r*0.25,r*0.4),"leaf_dark",bevel=False)
def tree(x,y,h=None,sw=None):
    h=h or random.uniform(9,13); areakit.tree_round(b,x,y,0.3,h,h*0.36,sw or random.choice(AUT),"fur_bramble")
def bale(x,y,z=0.3,rot=0):
    b.box_base((x,y,z),(3.2,2.0,1.8),"fur_sand",bevel=False,rot=rz(rot)); b.box_base((x,y,z+0.6),(3.26,0.2,0.12),"fur_toffee",bevel=False,rot=rz(rot)) if rot==0 else None
def lamp(x,y,h=7):
    b.cyl_base((x,y,0.3),0.3,h,"dark_wood",segments=8,bevel=False); g.ico((x,y,h+0.8),0.8,"lamp_warm")

# ground
b.box_base((0,0,-1),(W,D,1.3),"fur_sand",bevel=False)
b.box_base((0,0,0.3),(W-6,D-6,0.02),"fur_oat",bevel=False) if False else None
b.cyl_base((0,2,0.3),24,0.06,"fur_oat",segments=28,bevel=False)                    # the feast plaza
b.cyl_base((0,2,0.36),20,0.04,"fur_vanilla",segments=28,bevel=False)
b.box_base((0,-40,0.3),(9,40,0.05),"fur_oat",bevel=False)                          # path from the gate
b.box_base((-28,14,0.3),(26,6,0.05),"fur_oat",bevel=False,rot=rz(-25))             # to the barn
b.box_base((28,14,0.3),(26,6,0.05),"fur_oat",bevel=False,rot=rz(25))               # to the maze
b.box_base((-28,-12,0.3),(26,6,0.05),"fur_oat",bevel=False,rot=rz(25))             # to the patch
b.box_base((28,-12,0.3),(26,6,0.05),"fur_oat",bevel=False,rot=rz(-25))             # to the orchard
# fence all round, gap at the gate
for k in range(int(W/5)):
    x=-W/2+2.5+k*5
    for y in (-D/2+1.5,D/2-1.5):
        if y<0 and abs(x)<8: continue
        b.box_base((x,y,0.3),(0.5,0.5,3.2),"dark_wood",bevel=False)
        b.box_base((x+2.5,y,1.4),(5,0.25,0.4),"caramel_wood",bevel=False); b.box_base((x+2.5,y,2.5),(5,0.25,0.4),"caramel_wood",bevel=False)
for k in range(int(D/5)):
    y=-D/2+2.5+k*5
    for x in (-W/2+1.5,W/2-1.5):
        b.box_base((x,y,0.3),(0.5,0.5,3.2),"dark_wood",bevel=False)
        b.box_base((x,y+2.5,1.4),(0.25,5,0.4),"caramel_wood",bevel=False); b.box_base((x,y+2.5,2.5),(0.25,5,0.4),"caramel_wood",bevel=False)
# border trees
for k in range(15):
    tree(-W/2+7+k*9.7+random.uniform(-1,1), D/2-6+random.uniform(-1,1), random.uniform(12,17))
for k in range(9):
    for sx in (-1,1):
        y=-D/2+8+k*12
        if abs(y-28)<14 and sx<0: continue
        tree(sx*(W/2-6)+random.uniform(-1,1), y+random.uniform(-2,2))
for x in (-60,-48,-34,-20,20,34,48,60):
    tree(x,-D/2+6,random.uniform(8,11))
# the gate arch: two posts, a beam, a leaf garland, pumpkins
for sx in (-1,1):
    b.box_base((sx*7,-D/2+1.5,0.3),(1.6,1.6,11),"dark_wood",bevel=False); pumpkin((sx*10,-D/2+3,0.3),1.8); pumpkin((sx*12.5,-D/2+4,0.3),1.1,"fur_custard")
b.box_base((0,-D/2+1.5,11.3),(18,1.8,1.6),"caramel_wood",bevel=False)
b.box_base((0,-D/2+1.2,13),(13,0.6,3.2),"fur_vanilla",bevel=False)
for k in range(19):
    x=-8.5+k*0.94
    b.box((x,-D/2+0.5,10.8-1.0*abs(math.sin(k*math.pi/6))),(1.0,0.2,1.0),AUT[k%6],bevel=False,rot=ry(45))
pumpkin((0,-D/2+1.2,14.6),1.3)
# the barn (Harvest Stall), left back
bx,by=-46,30
b.box_base((bx,by,0.3),(28,20,13),"fur_rust_red",bevel=False)
areakit.gable(b,bx,by,13.3,28,20,9,"fur_rust_red","fur_seal",over=1.2,thick=0.8)
b.box_base((bx,by-10.1,0.3),(10,0.4,9),"fur_russet",bevel=False)
for s in (-1,1):
    b.box((bx,by-10.4,4.8),(13,0.25,0.7),"milk",bevel=False,rot=ry(s*42))
for dx,w,h,z in ((-5.2,0.7,9,0.3),(5.2,0.7,9,0.3)):
    b.box_base((bx+dx,by-10.4,z),(w,0.3,h),"milk",bevel=False)
b.box_base((bx,by-10.4,9.3),(11.1,0.3,0.7),"milk",bevel=False)
b.box((bx,by-10.3,17.5),(4.2,0.4,4.2),"milk",bevel=False); g.box((bx,by-10.5,17.5),(3.2,0.3,3.2),"lamp_warm",bevel=False)
for dx in (-10.5,10.5):
    b.box((bx+dx,by-10.3,7),(3.6,0.4,4.2),"milk",bevel=False); g.box((bx+dx,by-10.5,7),(2.8,0.3,3.4),"lamp_warm",bevel=False)
# stall counter in front of the barn with an awning and goods
b.box_base((bx+17,by-14,0.3),(10,4,3),"caramel_wood",bevel=False)
for k in range(5):
    b.box_base((bx+13+k*2,by-14.6,7.6),(2,5.6,0.4),("bowl_red","fur_vanilla")[k%2],bevel=False,rot=rx(-12))
for dx in (-4.6,4.6):
    b.box_base((bx+17+dx,by-12.3,0.3),(0.4,0.4,7.6),"dark_wood",bevel=False)
pumpkin((bx+14.5,by-14,3.3),0.9); pumpkin((bx+17,by-14,3.3),0.7,"fur_custard"); b.ico((bx+19.6,by-14,3.9),0.7,"bowl_red"); b.ico((bx+20.6,by-13.6,3.8),0.6,"leaf_green")
for (x,y,z) in ((bx-17,by-13,0.3),(bx-13.6,by-13,0.3),(bx-15.3,by-13,2.1),(bx-17,by-9,0.3)):
    bale(x,y,z)
# silo beside the barn
b.cyl_base((bx-19,by+4,0.3),5,20,"fur_pewter",segments=14,bevel=False); b.cyl_base((bx-19,by+4,20.3),5.3,3.5,"fur_rust_red",segments=14,bevel=False,radius2=0.6)
# the corn maze, right back
mx,my=46,30
MAZE=["#########.####","#....#.......#","#.##.#.###.#.#","#.#....#...#.#","#.#.####.###.#","#...#......#.#","###.#.####.#.#","#...#....#...#","#.######.#.###","#............#","######.#######"]
for r_,row in enumerate(MAZE):
    for c_,ch in enumerate(row):
        if ch=="#":
            x=mx-19.5+c_*3; y=my+15-r_*3; h=7+((r_*5+c_*3)%4)*0.5
            b.box_base((x,y,0.3),(2.7,2.7,h),"leaf_dark" if (r_+c_)%2 else "leaf_green",bevel=False)
            b.box_base((x,y,0.3+h),(2.2,2.2,1.1),"fur_golden",bevel=False)
b.box_base((mx,my,0.28),(44,35,0.06),"fur_toffee",bevel=False)
b.box_base((mx-3,my+15,10),(0.5,0.5,5),"dark_wood",bevel=False); g.box((mx-3,my+14.6,15.2),(9,0.5,3),"eye_amber",bevel=False)   # the maze sign
g.star((mx,my,9.5),2.4,1.1,0.8,"rarity_legend",rot=rx(90)); b.box_base((mx+0.0,my,0.3),(0.5,0.5,8),"dark_wood",bevel=False)        # the prize in the middle
# scarecrow by the maze
sx_,sy_=22,36
b.box_base((sx_,sy_,0.3),(0.5,0.5,8),"dark_wood",bevel=False); b.box((sx_,sy_,6.2),(7,0.5,0.5),"dark_wood",bevel=False)
b.box((sx_,sy_,5.4),(3,1.4,3.2),"fish_blue",bevel=False); b.ico((sx_,sy_,8.6),1.5,"fur_oat"); b.cyl_base((sx_,sy_,9.4),2.4,0.3,"fur_sand",segments=12,bevel=False); b.cyl_base((sx_,sy_,9.6),1.3,1.6,"fur_sand",segments=10,bevel=False,radius2=0.9)
# the pumpkin patch, left front, with the Giant Pumpkin
px,py=-46,-26
b.box_base((px,py,0.28),(40,30,0.08),"fur_toffee",bevel=False)
for r_ in range(5):
    y=py-12+r_*6
    b.box_base((px,y,0.34),(38,2.2,0.3),"fur_bramble",bevel=False)
    for c_ in range(8):
        x=px-17+c_*4.9+random.uniform(-0.6,0.6)
        if abs(x-(px-6))<8 and abs(y-(py+2))<8: continue
        pumpkin((x,y,0.6),random.uniform(0.8,1.7),random.choice(("fur_marmalade","fur_marmalade","fur_ginger","fur_custard")))
        b.box((x+1.2,y+0.6,0.8),(1.2,0.9,0.15),"leaf_green",bevel=False,rot=rz(30))
gx,gy=px-6,py+2
for k in range(8):
    a=math.radians(45*k)
    b.ico((gx+3.2*math.cos(a),gy+3.2*math.sin(a),5.2),5.4,"fur_marmalade" if k%2 else "fur_ginger",scale=(1,1,0.95))
b.box((gx,gy,11.2),(1.6,1.6,2.6),"leaf_dark",bevel=False,rot=ry(12)); b.box((gx+2.4,gy,11.0),(3.6,2.2,0.3),"leaf_green",bevel=False,rot=ry(-15))
b.box_base((gx,gy-8.0,0.3),(3.4,0.8,5.2),"fur_seal",bevel=False); g.box((gx,gy-8.3,2.8),(2.4,0.4,4.4),"lamp_warm",bevel=False)   # its door
for dx in (-4.4,4.4):
    g.box((gx+dx,gy-7.0,6.4),(1.8,0.5,1.8),"lamp_warm",bevel=False,rot=ry(45))                                               # two lit windows
# wheelbarrow of pumpkins
b.box_base((px+17,py+12,1.2),(4.5,3,1.6),"caramel_wood",bevel=False); b.cyl((px+19.6,py+12,1.0),1.0,0.5,"dark_wood",segments=10,bevel=False,rot=rx(90))
pumpkin((px+16.2,py+12,2.8),1.0); pumpkin((px+18,py+12.3,2.8),0.8,"fur_custard")
# the orchard and cider stand, right front
ox,oy=46,-26
for r_ in range(2):
    for c_ in range(4):
        x=ox-15+c_*10; y=oy-8+r_*14
        areakit.tree_round(b,x,y,0.3,10,3.9,"leaf_green","fur_bramble")
        for k in range(7):
            a=k*0.9+c_; b.ico((x+3.4*math.cos(a),y+3.4*math.sin(a)*0.9-0.6,6.2+1.6*math.sin(k*2.1)),0.6,"bowl_red")
        b.box_base((x+3,y-3,0.3),(1.8,1.8,1.3),"caramel_wood",bevel=False)
        for k in range(3): b.ico((x+2.6+k*0.5,y-3+0.3*(k%2),1.9),0.5,"bowl_red")
cx,cy=ox-22,oy-2
b.box_base((cx,cy,0.3),(8,5,3.2),"caramel_wood",bevel=False)
for dx in (-3.6,3.6):
    b.box_base((cx+dx,cy+2,0.3),(0.4,0.4,8),"dark_wood",bevel=False)
b.box_base((cx,cy,8.1),(9.4,6.4,0.5),"fur_rust_red",bevel=False,rot=rx(-10)); 
b.cyl((cx-2,cy,4.6),1.3,2.6,"fur_acorn",segments=10,bevel=False,rot=ry(90)); b.cyl_base((cx+1.4,cy-1,3.5),0.5,1.0,"fur_vanilla",segments=8,bevel=False); b.cyl_base((cx+2.8,cy-1,3.5),0.5,1.0,"fur_vanilla",segments=8,bevel=False)
# the hay wagon by the path
wx,wy=14,-40
b.box_base((wx,wy,1.8),(11,5.4,0.5),"caramel_wood",bevel=False)
for dx in (-3.6,3.6):
    for dy in (-3,3):
        b.cyl((wx+dx,wy+dy,1.7),1.7,0.5,"dark_wood",segments=12,bevel=False,rot=rx(90))
for dx,z in ((-3.4,2.3),(0,2.3),(3.4,2.3),(-1.7,4.1),(1.7,4.1)):
    b.box_base((wx+dx,wy,z),(3.2,4.4,1.8),"fur_sand",bevel=False)
pumpkin((wx+1.7,wy,5.9),1.2); b.box((wx-7.5,wy,2.0),(4.5,0.4,0.4),"dark_wood",bevel=False)
# the creek across the front, and the bridge on the gate path
for k in range(50):
    x=-W/2+1.5+k*3; y=-47+3.2*math.sin(x/11.0)
    b.box_base((x,y,0.2),(3.4,7.5,0.16),"fur_bramble",bevel=False)
    g.box_base((x,y,0.3),(3.4,5.4,0.12),"fish_blue",bevel=False)
    if k%7==3: b.ico((x,y+3.4,0.5),0.9,"fur_pewter",scale=(1,1,0.6))
    if k%9==5: g.box_base((x,y+0.8,0.43),(1.4,0.5,0.03),"fish_belly",bevel=False)
for k in range(9):
    t=(k-4)/4; b.box_base((0,-47+t*5.2,1.2+1.5*(1-t*t)),(8.5,1.4,0.5),"caramel_wood",bevel=False,rot=rx(-t*22))
for sx in (-1,1):
    for t in (-1,0,1):
        b.box_base((sx*4.1,-47+t*4.6,1.0),(0.5,0.5,3.6+1.3*(1-t*t)),"dark_wood",bevel=False)
    b.box((sx*4.1,-47,5.4),(0.35,9.6,0.4),"dark_wood",bevel=False)
# the windmill, back middle
vx,vy=0,44
b.cyl_base((vx,vy,0.3),6,22,"fur_vanilla",segments=10,bevel=False,radius2=3.8); b.cyl_base((vx,vy,22.3),4.6,5,"fur_rust_red",segments=10,bevel=False,radius2=0.8)
b.box_base((vx,vy-6.0,0.3),(3,0.6,5),"fur_seal",bevel=False); g.box((vx,vy-4.9,12),(2,0.5,2.6),"lamp_warm",bevel=False)
b.cyl((vx,vy-5.6,19.5),0.8,2.5,"dark_wood",segments=8,bevel=False,rot=rx(90))
for k in range(4):
    a=20+90*k
    b.box((vx+7*math.cos(math.radians(a)),vy-6.6,19.5+7*math.sin(math.radians(a))),(13,0.3,2.6),"fur_oat",bevel=False,rot=ry(-a))
    b.box((vx+7*math.cos(math.radians(a)),vy-6.3,19.5+7*math.sin(math.radians(a))),(13.6,0.3,0.5),"dark_wood",bevel=False,rot=ry(-a))
# lamps round the plaza with string lights, bales and leaf piles
N=10
for k in range(N):
    a=2*math.pi*(k+0.5)/N; x,y=24*math.cos(a),2+24*math.sin(a); lamp(x,y)
    a2=2*math.pi*(k+1.5)/N; x2,y2=24*math.cos(a2),2+24*math.sin(a2)
    for j in range(1,5):
        t=j/5; g.ico((x+(x2-x)*t,y+(y2-y)*t,7.2-1.6*math.sin(t*math.pi)),0.32,("lamp_warm","eye_amber","bowl_red")[j%3])
for x,y,sw in ((-14,-22,"fur_marmalade"),(13,-20,"bowl_red"),(-22,22,"fur_golden"),(24,-30,"fur_ginger"),(-30,-40,"eye_amber"),(34,6,"fur_rust_red")):
    b.ico((x,y,0.6),2.6,sw,scale=(1,1,0.4)); b.ico((x+1.6,y+0.8,0.6),1.7,AUT[(int(x)+3)%6],scale=(1,1,0.45))
for x,y in ((-10,-38),(-13,-36),(30,48),(-22,50)):
    bale(x,y)
for _ in range(70):                                                        # fallen leaves
    x,y=random.uniform(-W/2+5,W/2-5),random.uniform(-D/2+5,D/2-5)
    b.box((x,y,0.36),(0.8,0.8,0.06),random.choice(AUT),bevel=False,rot=rz(random.uniform(0,90)))
objs=[b.finalize("CatCafe_Harvest_Area",mat), g.finalize("CatCafe_Harvest_Area_Glow",mat)]
rbx_export.write_model(objs,"CatCafe_Harvest_Area",OUT); print("wrote area")

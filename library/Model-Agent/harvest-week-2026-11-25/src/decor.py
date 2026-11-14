import math, os, sys
HERE='/tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/wt-harvest/assets/cat-cafe/blender'
sys.path.insert(0, HERE)
import bpy
from mathutils import Matrix, Vector
import common, palette, rbx_export
from common import Builder
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rbx')
common.reset_scene()
png=os.path.join(OUT,'pal.png'); palette.write_palette_png(png); mat=common.palette_material(png)
rz=lambda d: (math.radians(d),"Z"); rx=lambda d:(math.radians(d),"X"); ry=lambda d:(math.radians(d),"Y")

def pumpkin(b,c,r,sw="fur_marmalade"):
    x,y,z=c
    for k in range(6):
        a=math.radians(60*k)
        b.ico((x+0.42*r*math.cos(a),y+0.42*r*math.sin(a),z+r*0.6),r*0.68,sw,scale=(1,1,0.85))
    b.box((x,y,z+r*1.3),(r*0.25,r*0.25,r*0.4),"leaf_dark",bevel=False)

def pie(b,c,r,fill="fur_marmalade",h=0.3):
    x,y,z=c
    b.cyl_base((x,y,z),r,h,"metal",segments=14,bevel=False,radius2=r*1.12)
    b.cyl_base((x,y,z+h),r*1.14,h*0.35,"fur_croissant",segments=14,bevel=False)
    b.cyl_base((x,y,z+h*1.1),r*0.95,h*0.3,fill,segments=14,bevel=False)

def table():
    b,g=Builder(),Builder()
    L,D,H=13.0,3.4,2.3
    b.box_base((0,0,H-0.3),(L,D,0.3),"caramel_wood",bevel=False)
    for sx in (-1,1):
        for sy in (-1,1):
            b.box_base((sx*(L/2-0.6),sy*(D/2-0.5),0),(0.5,0.5,H-0.3),"dark_wood",bevel=False)
    b.box_base((0,0,H),(L-0.6,1.5,0.05),"fur_rust_red",bevel=False)                    # the runner
    for k in range(13):
        b.box_base((-L/2+0.8+k*0.95,0,H+0.05),(0.12,1.5,0.012),"fur_custard",bevel=False)
    for sy in (-1,1):                                                                   # benches
        b.box_base((0,sy*(D/2+1.2),1.05),(L-1.0,1.0,0.22),"caramel_wood",bevel=False)
        for sx in (-1,0,1):
            b.box_base((sx*(L/2-1.2),sy*(D/2+1.2),0),(0.4,0.8,1.05),"dark_wood",bevel=False)
    top=H+0.06
    pie(b,(-4.6,0.1,top),0.75); pie(b,(4.2,-0.2,top),0.7,"royal_berry"); pie(b,(1.2,0.5,top),0.55,"bowl_red",0.24)
    pumpkin(b,(-2.6,-0.2,top),0.62); pumpkin(b,(-1.7,0.5,top),0.36,"fur_custard"); pumpkin(b,(5.6,0.4,top),0.42)
    # the horn of plenty, in the middle
    for k in range(6):
        r=0.85-0.12*k
        b.cyl((0.2-0.42*k,-0.1+0.05*k*k*0.3,top+0.75-0.03*k),r,0.46,"fur_toffee",segments=10,bevel=False,rot=ry(90-6*k))
    for x,y,z,r,sw in ((0.9,-0.3,0.35,0.3,"bowl_red"),(1.1,0.25,0.3,0.26,"fur_golden"),(1.45,-0.1,0.28,0.26,"leaf_green"),(0.75,0.2,0.65,0.24,"royal_berry"),(1.7,0.4,0.2,0.2,"bowl_red"),(1.3,-0.5,0.22,0.2,"fur_marmalade")):
        b.ico((x,y,top+z),r,sw)
    for x in (-5.9,-3.6,2.6,3.2):                                                       # corn cobs and loaves
        b.cyl((x,-0.9,top+0.16),0.16,0.9,"fur_golden",segments=8,bevel=False,rot=ry(90))
        b.box((x-0.55,-0.9,top+0.16),(0.5,0.3,0.1),"leaf_green",bevel=False)
    for x in (-0.9,2.2):
        b.ico((x,1.0,top+0.25),0.42,"fur_croissant",scale=(1.6,0.9,0.7))
    for x in (-5.9,-3.4,-0.6,2.9,5.8):                                                  # candles
        b.cyl_base((x,0.95 if x<0 else -0.95,top),0.1,0.55,"cream",segments=8,bevel=False)
        g.ico((x,0.95 if x<0 else -0.95,top+0.7),0.11,"eye_amber",scale=(1,1,1.5))
    cols=("bowl_red","fur_ginger","eye_amber","fur_rust_red","rarity_legend")
    for k in range(26):                                                                 # the leaf garland on the front edge
        x=-L/2+0.25+k*0.5
        b.box((x,-D/2-0.04,H-0.25-0.22*abs(math.sin(k*math.pi/5))),(0.34,0.06,0.34),cols[k%5],bevel=False,rot=ry(45))
    for sx in (-1,1):                                                                   # hay bales and big pumpkins at the ends
        b.box_base((sx*(L/2+1.5),0.3,0),(1.8,1.2,1.0),"fur_sand",bevel=False)
        b.box_base((sx*(L/2+1.5),0.3,0.3),(1.84,0.14,0.08),"fur_toffee",bevel=False)
        pumpkin(b,(sx*(L/2+1.4),0.2,1.0),0.6)
        pumpkin(b,(sx*(L/2+1.6),-1.1,0),0.8,"fur_ginger")
    return [b.finalize("CatCafe_Harvest_FeastTable",mat), g.finalize("CatCafe_Harvest_FeastTable_Glow",mat)]

def board():
    b,g=Builder(),Builder()
    # the stand
    b.cyl_base((0,0,0),2.2,0.4,"dark_wood",segments=14,bevel=False)
    b.cyl_base((0,0,0.4),0.5,1.3,"caramel_wood",segments=10,bevel=False)
    b.cyl_base((0,0,1.7),2.9,0.25,"caramel_wood",segments=16,bevel=False)
    # the giant pie
    b.cyl_base((0,0,1.95),2.5,0.9,"metal",segments=18,bevel=False,radius2=2.9)
    b.cyl_base((0,0,2.85),3.0,0.35,"fur_croissant",segments=18,bevel=False)
    g.cyl_base((0,0,2.95),2.55,0.3,"fur_marmalade",segments=18,bevel=False)            # the filling: rises as the goal fills
    for k in range(5):                                                                  # lattice
        o=-2.0+k*1.0; w=math.sqrt(max(0.1,2.6**2-o*o))*2
        b.box((o,0,3.31),(0.36,w,0.1),"fur_croissant_dark",bevel=False)
        b.box((0,o,3.36),(w,0.36,0.1),"fur_croissant",bevel=False)
    for k in range(14):
        a=2*math.pi*k/14
        b.ico((2.95*math.cos(a),2.95*math.sin(a),3.25),0.3,"fur_croissant",scale=(1,1,0.7))
    b.ico((0,0,3.75),0.75,"milk",scale=(1,1,0.6)); b.ico((0,0,4.2),0.42,"milk"); b.ico((0,0,4.55),0.2,"bowl_red")
    for x,y in ((0.9,-0.6),(-0.7,0.8),(0.2,1.2)):
        g.box((x,y,5.4),(0.12,0.12,0.7),"lamp_warm",bevel=False,rot=rz(20))            # steam
    # the board behind it
    for sx in (-1,1):
        b.box_base((sx*2.6,3.6,0),(0.4,0.4,7.2),"dark_wood",bevel=False)
    b.box_base((0,3.6,4.0),(6.0,0.3,3.0),"caramel_wood",bevel=False)
    b.box_base((0,3.42,4.15),(5.6,0.1,2.7),"cream",bevel=False)
    g.box((0,3.34,6.05),(0.9,0.1,0.9),"bowl_red",bevel=False,rot=ry(45))                # a heart
    g.ico((-0.32,3.34,6.4),0.42,"bowl_red",scale=(1,0.25,1)); g.ico((0.32,3.34,6.4),0.42,"bowl_red",scale=(1,0.25,1))
    b.box((0,3.34,4.75),(4.8,0.1,0.5),"dark_wood",bevel=False)                          # the goal bar
    g.box((-0.75,3.3,4.75),(3.1,0.1,0.36),"eye_amber",bevel=False)
    for k,sw in enumerate(("bowl_red","eye_amber","fur_ginger","rarity_legend","fur_rust_red","eye_amber")):
        b.box((-2.5+k*1.0,3.34,7.3+0.15*(k%2)),(0.6,0.1,0.6),sw,bevel=False,rot=ry(45))
    for sx in (-1,1):
        pumpkin(b,(sx*3.6,1.2,0),0.9); pumpkin(b,(sx*4.3,2.6,0),0.55,"fur_custard")
    return [b.finalize("CatCafe_Harvest_ThankfulBoard",mat), g.finalize("CatCafe_Harvest_ThankfulBoard_Glow",mat)]

for fn,name in ((table,"CatCafe_Harvest_FeastTable"),(board,"CatCafe_Harvest_ThankfulBoard")):
    objs=fn(); rbx_export.write_model(objs,name,OUT); print("wrote",name)

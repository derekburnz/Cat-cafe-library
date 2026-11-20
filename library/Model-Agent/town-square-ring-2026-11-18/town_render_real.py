"""Town Square v2 render (#5224): 108 x 165, stalls on an oval ring facing the cannon. Blender X east, Y north."""
import math, os, sys, json
HERE='/home/user/Cat-Cafe/assets/cat-cafe/blender'; RBX='/home/user/Cat-Cafe/assets/cat-cafe/rbx'
sys.path.insert(0,HERE)
import bpy
from mathutils import Euler, Matrix, Vector
import common, rbx_preview
OUT=os.path.abspath(sys.argv[1]); W=int(sys.argv[2]); H=int(sys.argv[3])
AZ=float(os.environ.get("AZ","0")); EL=float(os.environ.get("EL","42")); LENS=float(os.environ.get("LENS","32")); DIST=float(os.environ.get("DIST","150"))
LABELS=os.environ.get("LABELS","")
common.reset_scene()
def mat(rgb,rough=0.8,emit=0):
    m=bpy.data.materials.new("m"); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    lin=tuple(c**2.2 for c in rgb); b.inputs["Base Color"].default_value=(*lin,1); b.inputs["Roughness"].default_value=rough
    if emit: b.inputs["Emission Color"].default_value=(*lin,1); b.inputs["Emission Strength"].default_value=emit
    return m
def box(c,s,m,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=(0,0,math.radians(rz))); o=bpy.context.object; o.scale=s
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); return o
def cyl(c,r,h,m,v=40):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=c); o=bpy.context.object; o.data.materials.append(m); return o
NX,NZ=54,82.5
REAL=os.environ.get("REAL")=="1"
if not REAL:
    grass=mat((0.50,0.72,0.38),0.95); tan=mat((0.90,0.80,0.62)); street=mat((0.96,0.91,0.80)); brick=mat((0.66,0.36,0.28)); ringm=mat((0.80,0.66,0.50))
    box((0,0,-0.5),(600,600,1),grass)
    box((0,0,0.05),(2*NX,2*NZ,0.1),tan)
    box((0,0,0.12),(16,2*NZ,0.06),street)
    box((0,0,0.12),(16,600,0.04),street)
    for sx in (-1,1):
        box((sx*(NX+0.75),0,0.35),(1.5,2*NZ+3,0.7),brick)
    for sz in (-1,1):
        for sx in (-1,1):
            box((sx*(NX+8)/2+sx*0.0, sz*(NZ+0.75),0.35),((NX-8),1.5,0.7),brick)
    # oval walk ring (paving band where players walk in front of stalls)
    A,B,N=45,74,2.6
    def ring(t,a=A,b=B):
        c,s=math.cos(t),math.sin(t)
        return (a*math.copysign(abs(c)**(2/N),c), b*math.copysign(abs(s)**(2/N),s))
    import bmesh
    me=bpy.data.meshes.new("ring"); bm=bmesh.new(); K=200; vi=[];vo=[]
    for i in range(K):
        t=2*math.pi*i/K; x0,y0=ring(t,A-9.5,B-9.5); x1,y1=ring(t,A-4.5,B-4.5)
        vi.append(bm.verts.new((x0,y0,0.17))); vo.append(bm.verts.new((x1,y1,0.17)))
    for i in range(K):
        j=(i+1)%K; bm.faces.new((vi[i],vo[i],vo[j],vi[j]))
    bm.to_mesh(me); ro=bpy.data.objects.new("ring",me); bpy.context.scene.collection.objects.link(ro); me.materials.append(ringm)

else:
    box((0,0,-0.5),(600,600,1),mat((0.50,0.72,0.38),0.95))
A,B,N=45,74,2.6
def ring(t,a=A,b=B):
    c,s_=math.cos(t),math.sin(t)
    return (a*math.copysign(abs(c)**(2/N),c), b*math.copysign(abs(s_)**(2/N),s_))
objs=[]
def load(name):
    got=rbx_preview.build(os.path.join(RBX,name+".model.json"),name+str(len(objs)))
    lo=Vector((1e9,)*3); hi=-lo
    for o in got:
        for v in o.data.vertices:
            w=o.matrix_world@v.co; lo=Vector(map(min,lo,w)); hi=Vector(map(max,hi,w))
    return got,lo,hi
def place(name,x,y,yaw,scale=1.0,dz=0):
    got,lo,hi=load(name)
    c=Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))
    M=Matrix.Translation(Vector((x,y,dz)))@Matrix.Rotation(math.radians(yaw),4,"Z")@Matrix.Scale(scale,4)@Matrix.Translation(-c)
    for o in got:
        o.matrix_world=M@o.matrix_world
        bs=o.data.materials[0].node_tree.nodes.get("Principled BSDF") if o.data.materials else None
        if bs and bs.inputs["Alpha"].default_value<0.99: o.hide_render=True
    objs.extend(got); return hi-lo
gap_path=0.26; gap=0.13; MID=0.34
def fill(t_hi,t_lo,items):
    tot=sum(w for _,w in items); usable=(t_hi-t_lo)-gap*(len(items)+1); out=[]; t=t_hi-gap
    for lab,w in items:
        L=usable*w/tot; out.append((t,t-L,lab)); t=t-L-gap
    return out
def side(sign,north,mid,south,midc=0.0,midw=MID):
    top=math.pi/2-gap_path/2; bot=-math.pi/2+gap_path/2
    segs=fill(top,midc+midw/2,north)+[(midc+midw/2,midc-midw/2,mid)]+fill(midc-midw/2,bot,south)
    if sign<0: segs=[(math.pi-t0,math.pi-t1,l) for t0,t1,l in segs]
    return segs
M={"Day Cart":["CatCafe_Town_DayCart"],"Fish Market + Decor Stand":["CatCafe_Street_FishMarket","CatCafe_Square_DecorStand"],
   "Mystic Pool + Night Cart":["CatCafe_Camp_Park_MysticPool","CatCafe_Street_DealerCart"],"Leaderboards":["CatCafe_Town_LeaderboardRow"],
   "What's New":["CatCafe_Square_UpdatePoster"],"Feedback + Thank You":["CatCafe_Town_FeedbackStand","CatCafe_Street_ThanksBoard"],
   "Arcade":["CatCafe_Town_ArcadeCabinet"],"Pity Sign":["CatCafe_Square_PitySign"],"Codes Cat":["CatCafe_Street_CodesCat"],
   "Bellhop":["CatCafe_Street_BellhopStand"],"Spin Wheel":["CatCafe_Street_SpinWheel"],"Mystery Market + Sign":["CatCafe_Square_MysteryCart","CatCafe_Square_MysterySign"]}
segs=side(1,[("Day Cart",1.0),("Fish Market + Decor Stand",1.25),("Bellhop",0.75)],"Leaderboards",[("What's New",0.7),("Feedback + Thank You",1.0)],midc=-0.2)
segs+=side(-1,[("Pity Sign",0.7),("Arcade",0.45),("Codes Cat",0.9)],"Mystic Pool + Night Cart",[("Spin Wheel",1.0),("Mystery Market + Sign",1.0)],midw=0.38)
spots=[]
for t0,t1,lab in segs:
    names=M[lab]; n=len(names)
    for i,nm in enumerate(names):
        t=t0+(t1-t0)*(i+0.5)/n; x,y=ring(t); yaw=math.degrees(math.atan2(-x,y))
        TS={'CatCafe_Street_FishMarket':-0.11,'CatCafe_Square_DecorStand':-0.11,'CatCafe_Street_BellhopStand':-0.09}
        if nm in TS: t+=TS[nm]; x,y=ring(t); yaw=math.degrees(math.atan2(-x,y))
        if nm=='CatCafe_Town_LeaderboardRow': x,y,yaw=44.0,-17.0,-90.0
        if nm in ('CatCafe_Street_FishMarket','CatCafe_Square_DecorStand'): yaw=yaw*0.6-90*0.4
        sz=place(nm,x,y,yaw); spots.append((lab,nm,round(x,2),round(y,2),round(yaw,1),tuple(round(v,1) for v in sz)))
def place_raw(name,X,Z,r):
    got=rbx_preview.build(os.path.join(RBX,name+".model.json"),name+str(len(objs)))
    M=Matrix.Translation(Vector((-X,Z,0.1)))@Matrix.Rotation(math.radians(r),4,"Z")
    for o in got:
        o.matrix_world=M@o.matrix_world
        bs=o.data.materials[0].node_tree.nodes.get("Principled BSDF") if o.data.materials else None
        if bs and bs.inputs["Alpha"].default_value<0.99: o.hide_render=True
    objs.extend(got)
if REAL:
    import square
    for n,X,Z,r in square.PLACEMENTS:
        if n=="CatCafe_Square_Fountain": continue
        place_raw(n,X,Z,r)
    place_raw("CatCafe_Square_LandingPad",0,-18,0)
place("CatCafe_Square_Cannon",0,0,180)
for sy in (() if REAL else (-1,1)):
    place("CatCafe_Square_SignArch",0,sy*NZ,0 if sy<0 else 180)
for x,y in (() if REAL else ((-NX+3,-NZ+3),(NX-3,-NZ+3),(-NX+3,NZ-3),(NX-3,NZ-3),(-10,-NZ+4),(10,-NZ+4),(-10,NZ-4),(10,NZ-4))):
    place("CatCafe_Square_Lamp",x,y,0)
json.dump(spots,open(os.path.splitext(OUT)[0]+"_spots.json","w"),indent=1)
for s in spots: print("SPOT",s)
sc=bpy.context.scene
for o in list(bpy.data.objects):
    if o.type=="LIGHT": bpy.data.objects.remove(o,do_unlink=True)
az,el=math.radians(AZ),math.radians(EL)
d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))
tgt=Vector((0,float(os.environ.get("TY","6")),0))
cam=bpy.data.objects.new("C",bpy.data.cameras.new("C")); sc.collection.objects.link(cam); sc.camera=cam
cam.data.lens=LENS; cam.data.clip_end=5000; cam.location=tgt+d*DIST
cam.rotation_euler=(tgt-cam.location).to_track_quat("-Z","Y").to_euler()
L=bpy.data.lights.new("S","SUN"); L.energy=3.2; L.color=(1,0.97,0.92); L.angle=0.08
so=bpy.data.objects.new("S",L); so.rotation_euler=Euler((math.radians(42),0,math.radians(-30)),"XYZ"); sc.collection.objects.link(so)
w=sc.world or bpy.data.worlds.new("W"); sc.world=w; w.use_nodes=True
w.node_tree.nodes["Background"].inputs[0].default_value=(0.62,0.78,0.98,1); w.node_tree.nodes["Background"].inputs[1].default_value=0.9
sc.render.engine="CYCLES"; sc.cycles.device="CPU"; sc.cycles.samples=int(os.environ.get("S","24")); sc.cycles.use_denoising=True
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100
sc.view_settings.view_transform="Standard"; sc.render.filepath=OUT
# project spot label points to screen for the overlay
bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view
lab={}
for t0,t1,l in segs:
    x,y=ring((t0+t1)/2); p=world_to_camera_view(sc,cam,Vector((x,y,9)))
    lab[l]=(p.x*W,(1-p.y)*H)
json.dump(lab,open(os.path.splitext(OUT)[0]+"_labels.json","w"))
bpy.ops.render.render(write_still=True); print("wrote",OUT)

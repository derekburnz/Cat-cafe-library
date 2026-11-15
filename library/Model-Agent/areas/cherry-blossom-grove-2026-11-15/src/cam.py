import math, os, sys
HERE='/tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/wt-harea/assets/cat-cafe/blender'
sys.path.insert(0, HERE)
import bpy
from mathutils import Vector, Matrix
import common, rbx_preview
RBX=os.path.join(HERE,'..','rbx'); OWN=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rbx')
common.reset_scene(); objs=[]
def load(d,name,at=(0,0,0),yaw=0):
    got=rbx_preview.build(os.path.join(d,name+'.model.json'),name)
    M=Matrix.Translation(Vector(at)) @ Matrix.Rotation(math.radians(yaw),4,'Z')
    for ob in got: ob.matrix_world = M @ ob.matrix_world
    objs.extend(got)
load(OWN,'CatCafe_Cherry_Area')
CATS=[('Tabby',(-3,-44,0.3),200),('Calico',(4,-26,0.37),150),('Tabby_Sit',(-37,-12,0.3),170),('Siamese',(-31,23,3.9),100),('Tabby',(40,-30,0.42),160),('Calico',(36,15,3.0),180),('Tabby_Sit',(8,24,0.3),190),('Siamese',(-10,-6,0.35),220),('Tabby',(18,-14,0.3),140)]
for n,at,yaw in CATS:
    p=os.path.join(RBX,'CatCafe_Cat_'+n+'.model.json')
    if os.path.exists(p): load(RBX,'CatCafe_Cat_'+n,at,yaw)
for ob in objs:
    bs = ob.data.materials[0].node_tree.nodes.get("Principled BSDF") if ob.data.materials else None
    if bs and bs.inputs["Alpha"].default_value < 0.5: ob.hide_render=True
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'
w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
w.node_tree.nodes['Background'].inputs[0].default_value=(0.80,0.88,1.0,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.0
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); sun.data.energy=3.2; sun.data.color=(1,0.93,0.86); sun.rotation_euler=(math.radians(50),0,math.radians(-35)); sc.collection.objects.link(sun)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
sc.render.resolution_x=1600; sc.render.resolution_y=900; sc.cycles.samples=int(os.environ.get('SMP','16')); sc.cycles.use_denoising=False
sc.view_settings.view_transform='Standard'
CAMS={'over':((0,-150,115),(0,-2,0),35),'arrive':((0,-66,8),(0,0,9),26),'pond':((-8,-8,13),(-36,26,2),30),'zen':((40,-49,13),(42,-20,0),22),'wish':((-25,-31,6),(-41,-23,10),18),'tea':((13,3,8),(30,30,8),22)}
only=os.environ.get('ONLY')
for k,(pos,look,lens) in CAMS.items():
    if only and k not in only.split(','): continue
    cam.location=pos; d=Vector(look)-Vector(pos); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cam.data.lens=lens; cam.data.clip_end=1000
    sc.render.filepath=sys.argv[-1]+'_'+k+'.png'; bpy.ops.render.render(write_still=True)

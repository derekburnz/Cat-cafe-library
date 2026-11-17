import math, os, sys
HERE=sys.argv[-2]; sys.path.insert(0, HERE)
import bpy
from mathutils import Vector, Matrix
import common, rbx_preview
RBX=os.path.join(HERE,'..','rbx')
common.reset_scene(); objs=[]
def load(name,at=(0,0,0),yaw=0):
    got=rbx_preview.build(os.path.join(RBX,name+'.model.json'),name)
    M=Matrix.Translation(Vector(at)) @ Matrix.Rotation(math.radians(yaw),4,'Z')
    for ob in got: ob.matrix_world = M @ ob.matrix_world
    objs.extend(got)
load('CatCafe_Cherry_Set')
for ob in objs:
    bs = ob.data.materials[0].node_tree.nodes.get("Principled BSDF") if ob.data.materials else None
    if bs and bs.inputs["Alpha"].default_value < 0.5: ob.hide_render=True
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.render.film_transparent=True
w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
w.node_tree.nodes['Background'].inputs[0].default_value=(1.0,0.90,0.93,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.0
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); sun.data.energy=3.2; sun.data.color=(1,0.93,0.88); sun.data.angle=math.radians(3); sun.rotation_euler=(math.radians(50),0,math.radians(-35)); sc.collection.objects.link(sun)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
sc.render.resolution_x=int(os.environ.get('RX','2400')); sc.render.resolution_y=int(os.environ.get('RY','1500')); sc.cycles.samples=int(os.environ.get('SMP','48')); sc.cycles.use_denoising=True
sc.view_settings.view_transform='Standard'
pos=eval(os.environ.get('POS','(-95,-150,120)')); look=eval(os.environ.get('LOOK','(0,-4,0)'))
cam.location=pos; d=Vector(look)-Vector(pos); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cam.data.lens=float(os.environ.get('LENS','40')); cam.data.clip_end=2000
sc.render.filepath=sys.argv[-1]; bpy.ops.render.render(write_still=True)

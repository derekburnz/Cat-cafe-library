import bpy, sys, math, os
from mathutils import Vector
glb, out = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
lo=Vector((1e9,)*3); hi=Vector((-1e9,)*3)
for o in objs:
    for c in o.bound_box:
        w=o.matrix_world@Vector(c); lo=Vector(map(min,lo,w)); hi=Vector(map(max,hi,w))
ctr=(lo+hi)/2; size=max(hi-lo)
sc=bpy.context.scene
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=size*1.35
# glTF: -Y forward? cat front faces -Y in Blender after import (+Z up). three-quarter from front-right
d=Vector((0.55,-1.0,0.45)).normalized()
cam.location=ctr+d*size*4
cam.rotation_euler=(ctr-cam.location).to_track_quat('-Z','Y').to_euler()
for i,(e,rot,en) in enumerate([((math.radians(50),0,math.radians(30)),None,4.0),((math.radians(60),0,math.radians(-140)),None,1.5)]):
    l=bpy.data.objects.new(f'l{i}',bpy.data.lights.new(f'l{i}','SUN')); l.data.energy=en; l.rotation_euler=e; sc.collection.objects.link(l)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=0.6
sc.render.engine='CYCLES'; sc.cycles.samples=32; sc.cycles.device='CPU'
sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=768
sc.view_settings.view_transform='Standard'
sc.render.filepath=out; bpy.ops.render.render(write_still=True)

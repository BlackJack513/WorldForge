"""Check the complete turntable in the saved .blend, before rendering."""
import bpy
import numpy as np
from math import pi
s=bpy.context.scene
cam=s.camera
assert (s.frame_start,s.frame_end,s.render.fps)==(1,600,30)
points=[]
for ob in s.objects:
    if ob.type!='MESH' or ob.get('skip_web') or ob.hide_render: continue
    pos=np.empty(3*len(ob.data.vertices),dtype=np.float32)
    ob.data.vertices.foreach_get('co',pos)
    world=np.array(ob.matrix_world)
    points.append(pos.reshape(-1,3) @ world[:3,:3].T + world[:3,3])
points=np.concatenate(points,axis=0)
width=cam.data.ortho_scale
height=width*s.render.resolution_y/s.render.resolution_x
margin=1
for frame in range(1,602):
    s.frame_set(frame)
    m=np.array(cam.matrix_world.inverted())
    if frame==1: first=m
    assert abs(cam.parent.rotation_euler.z-(frame-1)*pi/300)<.0001
    for row,size in [(m[0],width),(m[1],height)]:
        distance=points[:,0]*row[0]+points[:,1]*row[1]+points[:,2]*row[2]+row[3]
        margin=min(margin,.5-max(abs(distance.min()),abs(distance.max()))/size)
assert np.allclose(first,m,atol=.00001)
print(f'Camera loop OK. Minimum margin {margin:.2%}')
assert margin>.035
s.frame_set(1)

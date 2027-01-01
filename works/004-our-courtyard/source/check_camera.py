"""Check cut timing, transforms and camera clearance in the saved .blend."""
import sys,bpy,math
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(Path(__file__).parent))
from v21.story import shots,starts
sc=bpy.context.scene
assert len(sc.timeline_markers)==len(shots)
assert sc.frame_end==sum(s[1] for s in shots)*30
sc.frame_set(1)
verts=[];faces=[]
for o in sc.objects:
    if o.type!='MESH' or o.name.startswith('ROOF'):continue
    base=len(verts)
    verts.extend(o.matrix_world @ v.co for v in o.data.vertices)
    faces.extend([base+i for i in p.vertices] for p in o.data.polygons)
tree=BVHTree.FromPolygons(verts,faces)
start=1
for name,duration,fov,a,b,c,d,plan in shots:
    for t in [0,.25,.5,.75,1]:
        n=duration*30-1;k=round(n*t);f=k/n
        u=f*.62+.38*f*f*(3-2*f)
        sc.frame_set(start+k)
        eye=sc.camera.location
        assert (eye-Vector(a).lerp(Vector(c),u)).length<.009,(name,k,list(eye))
        assert all(o.hide_render==bool(plan) for o in sc.objects if o.name.startswith('ROOF'))
        aim=Vector(b).lerp(Vector(d),u)
        direction=sc.camera.rotation_quaternion @ Vector((0,0,-1))
        assert direction.angle(aim-eye)<.004
    clear=min(tree.find_nearest(Vector(a).lerp(Vector(c),i/80))[-1] for i in range(81))
    print(name,round(clear,3))
    assert clear>.055,(name,clear)
    start+=duration*30
sc.frame_set(1)
print('Camera shots and paths OK')


for key in ('L','R'):
    pages=[o for o in sc.objects if o.name.startswith('我们的家 · '+key)]
    assert len(pages)==7 and all(o.get('skip_web') and o.data.uv_layers.active for o in pages)
    a=next(o for o in pages if o.name.endswith('扉页'))
    assert a.rotation_euler.x<.01
    sc.frame_set((starts['家书']+2)*30+1)
    assert a.rotation_euler.x>3.13
    sc.frame_set(1)
assert any(img.packed_file and img.name.startswith('folio') for img in bpy.data.images)
print('Packed book verified')



"""Relief band on the waists of the two dragon pieces. Run on scene.blend.
Drawn in unwrapped arc-length and height, then swept on the lacquer cylinder.
"""
from math import sin,cos,pi,tau,hypot
from pathlib import Path
import bpy,runpy
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
Mesh=runpy.run_path(str(root/'source'/'geometry.py'))['Mesh']
scene=bpy.context.scene
m=bpy.data.materials
gold=m['花丝 | 赤金']
bright=m['棋字 | 香槟金']
edge=m['边口 | 旧金']
COUNT=9
R=806
STEP=R*tau/COUNT

def cubic(points,n):
    assert len(points)%3==1
    for i in range(0,len(points)-1,3):
        for j in range(n):
            t=j/n
            u=1-t
            yield tuple(a*u**3+3*b*t*u*u+3*c*t*t*u+d*t**3
                        for a,b,c,d in zip(*points[i:i+4]))
    yield points[-1]

def swept(g,angle,curve,mat=gold,n=8):
    # Stroke stations specify the half-width. Rounded gold wire with a deep
    # shoulder meets the cylinder along the whole line, including tapered tips.
    path=list(cubic(curve,n))
    base=len(g.verts)
    sides=8
    for i,(x,y,w) in enumerate(path):
        p=path[max(0,i-1)]
        q=path[min(len(path)-1,i+1)]
        dx,dy=q[0]-p[0],q[1]-p[1]
        ln=hypot(dx,dy)
        for k in range(sides):
            phase=k*tau/sides
            v=w*cos(phase)
            a=angle+(x+v*dy/ln)/R
            z=234+y-v*dx/ln
            r=R+.4+(.81*w+1.4)*sin(phase)
            g.verts.append((r*cos(a)*.001,r*sin(a)*.001,z*.001))
    g.join(base,len(path),sides,False,mat)
    g.face(tuple(range(base,base+sides)),mat)
    g.face(tuple(reversed(range(len(g.verts)-sides,len(g.verts)))),mat)

def clouds(parent):
    g=Mesh()
    for i in range(COUNT):
        angle=-pi/2+i*tau/COUNT
        # Ruyi crown. The outer line turns through the two side lobes;
        # the right lobe opens into a long rising tail.
        swept(g,angle,[(-97,-12,2),(-79,5,7),(-109,24,9),(-123,-1,8),
            (-145,-40,10),(-73,-74,10),(-52,-30,9)],bright)
        swept(g,angle,[(-126,-42,1),(-201,7,7),(-137,61,14),(-78,40,10),
            (-48,100,14),(29,88,13),(55,48,11),
            (94,73,8),(143,45,12),(129,11,9),
            (124,-10,9),(105,-18,8),(88,-13,7),
            (61,-4,9),(87,28,7),(101,10,1)],gold,11)
        # A curling inner cloud head whose lower stroke sweeps into the next bank.
        swept(g,angle,[(5,21,2),(3,48,7),(-42,45,10),(-42,14,10),
             (-42,-21,11),(7,-30,13),(42,4,9),
             (78,42,10),(33,73,8),(13,77,1)],bright,11)
        swept(g,angle,[(-83,9,1),(-66,-47,10),(-10,-70,13),(60,-45,10),
            (160,-8,11),(184,70,7),(293,42,1)],gold,16)
        # Offset fine lines form the flowing wake of the cloud.
        swept(g,angle,[(-104,-61,1),(-50,-63,9),(-37,-88,9),(42,-70,7),
            (116,-53,8),(141,8,9),(221,0,6),
            (275,-9,5),(321,-73,6),(373,-49,1)],bright,13)
        swept(g,angle,[(98,-72,.6),(174,-58,11),(171,1,12),(274,-51,.4)],gold,13)
        swept(g,angle,[(225,20,1),(301,44,14),(328,-30,11),(403,-12,1)],gold,12)
        swept(g,angle,[(305,60,.6),(364,34,9),(362,5,8),(415,21,.5)],bright,10)
    o=g.finish('腰纹 · 九朵流云',parent)
    o['dragon']=True
    o['祥云朵数']=COUNT

def camera():
    cam=next((o for o in scene.objects if o.type=='CAMERA' and o.name.startswith('06 ·')),None)
    if not cam:
        cam=bpy.data.objects.new('06 · 云托双龙',bpy.data.cameras.new('云托双龙'))
        scene.camera.users_collection[0].objects.link(cam)
    cam.location=(1.58,-9.05,3.5)
    cam.rotation_euler=(Vector((.92,.92,.3))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=91
    return cam

def update():
    pieces=[p for p in scene.objects if p.get('纹样')=='双龙拱珠']
    assert len(pieces)==2
    for p in pieces:
        for o in list(p.children):
            if o.name.startswith(('腰纹 · 卷云','腰纹 · 海水','腰纹 · 九朵流云')):
                bpy.data.objects.remove(o,do_unlink=True)
        clouds(p)
    camera()
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)

if __name__=='__main__':
    update()

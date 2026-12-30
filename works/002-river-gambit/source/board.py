"""Inlay the frame and add a ferry to the miniature river. Run after opening.py."""
from pathlib import Path
from math import sin,pi
import bpy,runpy
root=Path(__file__).resolve().parents[1]
Mesh=runpy.run_path(str(root/'source/geometry.py'))['Mesh']
s=bpy.context.scene
brass,ink,gold=[bpy.data.materials[n] for n in ('棋路 | 哑铜','远山 | 泥金','边口 | 旧金')]
def finish(g,name):
    old=s.objects.get(name)
    if old and old.get('inlay'):bpy.data.objects.remove(old,do_unlink=True)
    o=g.finish(name)
    o['inlay']=True
    s.objects['紫檀围框'].users_collection[0].objects.link(o)
    s.collection.objects.unlink(o)

g=Mesh()
def wire(pts,w=.012,m=gold):
    g.line([(x,y,-.033) for x,y in pts],w,m,s=10,depth=.44)
for a in (1,-1):
    wire([(a*8.441,-8.79),(a*8.441,8.79)])
    wire([(-7.87,a*9.361),(7.87,a*9.361)])
    for b in (1,-1):
        for flip in (0,1):
            def at(u,v):return (a*(8.44-(v if flip else u)),b*(9.36-(u if flip else v)))
            wire([at(x,y) for x,y in ((.72,.063),(.37,.063),(.30,0),(.19,0),(.19,.075),(.262,.075),(.262,.046))],.012,brass)
            wire([at(x,y) for x,y in ((.57,0),(.404,0),(.316,-.079),(-.079,-.079))],.015)
        wire([(a*(8.44+x),b*(9.36+y)) for x,y in ((0,.04),(.04,0),(0,-.04),(-.04,0),(0,.04))],.013,brass)
finish(g,'错金 · 折角回纹')
g=Mesh()
def brush(pts,w,m=ink,z=.006):
    g.line([(x,y,z) for x,y in pts],lambda t:w*(.12+.88*sin(pi*t)**.64),m,s=8,depth=.23)
def arc(A,B,C):
    return [tuple((1-t)**2*x+2*t*(1-t)*y+t*t*z for x,y,z in zip(A,B,C)) for t in [i/26 for i in range(27)]]
# A single roofed skiff, dipping oar and reflected sun. All strokes remain in the river.
brush(arc((-.93,-.389),(-.65,-.516),(-.302,-.376)),.024)
brush(arc((-.876,-.391),(-.612,-.449),(-.34,-.388)),.012)
brush(arc((-.79,-.427),(-.705,-.207),(-.598,-.427)),.013)
brush(arc((-.72,-.343),(-.58,-.294),(-.527,-.417)),.014)
brush([(-.536,-.414),(-.509,-.281),(-.483,-.391)],.014)
g.bead((-.508,-.256,.007),.023,.005,ink,16)
brush([(-.581,-.298),(-.438,-.393),(-.213,-.54)],.009)
for x,y,l in [(-.85,-.495,.246),(-.636,-.531,.20),(-1.16,-.43,.151),(-.244,-.56,.091),(.06,-.14,.16),(-.035,-.192,.22),(.082,-.24,.11),(-.044,-.29,.15),(.02,-.38,.09),(.088,-.43,.064)]:
    brush([(x-l,y),(x,y+.002),(x+l,y)],.009,brass)
finish(g,'河心 · 一叶乌篷')
camera=runpy.run_path(str(root/'source/opening.py'))['camera']
camera('54','江上归舟',(-.16,-.04,0),(0,-5,10),69)
camera('55','回纹收角',(-7.82,-8.87,.05),(-2.1,-4.3,5.6),72)
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)

"""Validate real mattress meshes, linked section placement and room addresses."""
import bpy, math
from mathutils import Vector
from collections import Counter
scene=bpy.context.scene
assert scene.camera
checked=set()
ids=set()
spots=set()
for ob in scene.objects:
    if not ob.name.startswith('BED_'): continue
    tag,section,pattern=ob.name.split('_')
    s,r,b,j,i=map(int,section)
    assert int(pattern)==(3*s+r+b+2*j+i)%4
    if ob.data not in checked:
        # A mattress has eight distinct corners at these two elevations.
        vertices=Counter(tuple(round(t,3) for t in v.co) for v in ob.data.vertices)
        for f in range(5):
            for u in range(10):
                for a in [-1,1]:
                    for l in [-1,1]:
                        for h in [-1,1]:
                            corner=(round(2.4*(u-4.5)+a*1.1,3),l*.525,round(2.6*f+.61+h*.105,3))
                            assert vertices[corner]==1,(ob.name,corner)
        checked.add(ob.data)
    for f in range(5):
        for u in range(10):
            p=ob.matrix_world @ Vector((2.4*(u-4.5),0,2.6*f+.61))
            idx=1+25000*s+5000*r+2500*b+(j*5+f)*50+i*10+u
            x=(i*10+u-24.5)*2.4*(-1)**b
            y=63+r*6.4-.61*(-1)**b
            a=s*math.pi/2
            target=Vector((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),(j*5+f)*2.6+.61))
            assert (p-target).length<.001,(idx,p,target)
            spots.add(tuple(round(t,2) for t in p))
            ids.add(idx)
assert len(spots)==100000 and ids==set(range(1,100001))
print('Verified',len(checked),'mesh designs and',len(spots),'distinct mattresses at beds 1-100000')


# Count eight-corner seat pads and tabletops in the saved meshes, not the metadata.
import itertools
chairs=set()
ids=set()
tables=Counter()
centers=[]
templates={}
for o in scene.objects:
    if not o.name.startswith('B1_TABLE_'):continue
    assert o.type=='MESH' and not o.hide_render and o.visible_get()
    group=o.name.split('_')[2]
    tables[group]+=1
    if o.data not in templates:
        points=Counter(tuple(round(t,4) for t in v.co) for v in o.data.vertices)
        def solid(x,y,z,w,d,h):
            return all(points[(round(x+i*w/2,4),round(y+j*d/2,4),round(z+k*h/2,4))] for i,j,k in itertools.product((-1,1),repeat=3))
        assert solid(0,0,.755,3.82,1.08,.086)
        pads=[]
        for i in range(-2,3):
            for j in [-1,1]:
                x=i*.746;y=j*.79
                assert solid(x,y,.435,.484,.442,.08) and solid(x,y,.234,.084,.084,.383)
                pads.append(Vector((x,y,.435)))
        templates[o.data]=pads
    centers.append(o.location.copy())
    for i,pad in enumerate(templates[o.data]):
        p=o.matrix_world@pad
        assert abs(p.z+33.546)<.001
        chairs.add((round(p.x,3),round(p.y,3)))
        ids.add(o['first_seat']+i)
assert tables==Counter({l+str(i):50 for l in 'ABCD' for i in range(1,6)}),tables
assert ids==set(range(1,10001)) and len(chairs)==10000
# Check occupied footprints including the backrests and the accessible cross aisles.
for a,b in itertools.combinations(centers,2):
    assert abs(a.x-b.x)>=5.399 or abs(a.y-b.y)>=2.799,(a,b)
for a in centers:
    assert abs(a.x)>=17 and abs(a.x)<=67.61 and abs(a.y)<=83.11
    assert abs(a.x+35.23)>8.7 or abs(a.y-37.85)>4.1
assert sum(o.name.startswith('B1_STALL_') for o in scene.objects)==64
print('B1 verified: 20 groups of 50 tables, 10000 distinct seat pads, 64 serving windows.')


# Both occupancy modes share the table transform. Test head corners at every chair.
from functools import lru_cache
@lru_cache(None)
def heads(m):
    corners=set(tuple(round(t,4) for t in v.co) for v in m.vertices)
    result=set()
    for i in range(-2,3):
        for s in [-1,1]:
            x,y=.746*i,s*.766
            if all((round(x+a*.175,4),round(y+b*.1595,4),round(1.195+c*.165,4)) in corners
                   for a,b,c in itertools.product([-1,1],repeat=3)):
                result.add((i,s))
    return result
base=peak=0
for t in scene.objects:
    if not t.name.startswith('B1_TABLE_'):continue
    p=scene.objects[t.name.replace('_TABLE_','_RUSH_')]
    assert p.matrix_world==t.matrix_world and not p.hide_render and p.visible_get()
    u,v=heads(t.data),heads(p.data)
    assert not u.intersection(v) and len(u|v)==10 and len(u)==t['diners']
    base+=len(u)
    peak+=len(u|v)
assert peak==10000
print('Seated diners in normal / peak mode:',base,peak)


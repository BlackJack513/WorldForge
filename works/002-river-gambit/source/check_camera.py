"""Checks on the saved model prior to running the offline viewer tests."""
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

s = bpy.context.scene
bpy.context.view_layer.update()
pieces = [o for o in bpy.context.visible_objects if o.type=='EMPTY' and '纹样' in o]
import numpy as np
from collections import Counter
originals = [p for p in pieces if not p.get('opening_copy')]
assert len(originals)==22
assert len(pieces)==32 and sum(p['纹样']=='双龙拱珠' for p in pieces)==2
for glyph in ('兵','卒'):
    group=[p for p in pieces if p.get('infantry')==glyph]
    assert len(group)==5 and {p['阵位'] for p in group}==set(range(1,6))
    assert len({o.data for p in group for o in p.children if o.get('甲士')})==5
assert {p['纹样'] for p in pieces if p.get('guard_study')}=={'丹阙','玄关'}
river_pair=sorted([p for p in originals if p.get('river_study')],key=lambda p:p.name.startswith('墨'))
assert [p['纹样'] for p in river_pair]==['锦绣山河','神象镇岳']
mouths=[]
for p in river_pair:
    water=next(o for o in p.children if o.get('panorama')=='一江两岸')
    tip=max((v.co for v in water.data.vertices),key=lambda q:abs(q.x))
    mouths.append(water.matrix_local@tip + Vector((.84 if p.name.startswith("墨") else -.84,0,0)))
assert .035<mouths[1].x-mouths[0].x<.064 and (mouths[1].yz-mouths[0].yz).length<.0002
assert sum(bool(p.get('wheel_study')) for p in pieces)==4
assert sum(bool(p.get('cannon_study')) for p in pieces)==4
assert {p['纹样'] for p in pieces if p.get('horse_study')}=={'赤兔','乌骓'}
assert s.camera.name.startswith('50')
rows = {0:'车马相仕帅仕相马车',2:'·炮·····炮·',3:'兵·兵·兵·兵·兵',
        9:'车马象士将士象马车',7:'·炮·····炮·',6:'卒·卒·卒·卒·卒'}
expected = {(x,y):glyph for y,row in rows.items() for x,glyph in enumerate(row) if glyph!='·'}
cam=s.camera
for p in pieces:
    x = round(p.location.x/1.84+4)
    y = round(p.location.y/1.84+4.5)
    assert (p.location - Vector(((x-4)*1.84,(y-4.5)*1.84,0))).length<.00001
    assert p['开局位置']=='abcdefghi'[x]+str(y)
    ch = expected.pop((x,y))
    assert p.name.startswith(('朱' if y<5 else '墨')+' · '+ch)
    assert next(o for o in p.children if o.name.startswith('新魏')).name.startswith('新魏 · '+ch)
    assert (p.matrix_world.to_3x3()@Vector((0,1,0))-Vector((0,1 if y<5 else -1,0))).length<.00001
    assert all((p.location-q.location).length>1.839 for q in pieces if q!=p)
    if p.get('opening_copy'):
        original=s.objects[p['opening_copy']]
        assert abs(p.location.x+original.location.x)<.001 and p.location.y==original.location.y
        assert Counter(o.data for o in original.children)==Counter(o.data for o in p.children)
    horse=p.get('horse_study')
    bands=[o for o in p.children if o.name.startswith('腰纹')]
    assert len(bands)==1
    # The two bounding wires have centre heights .131 and .335, vertical radius .006.
    assert all(.131+.006<v.co.z<.335-.006 and .79<v.co.xy.length<.822
               for v in bands[0].data.vertices)
    for obj in p.children:
        xyz=np.empty((len(obj.data.vertices),3),dtype=np.float32)
        obj.data.vertices.foreach_get('co',xyz.ravel())
        local=np.array(obj.matrix_local)
        xy=xyz@local[:2,:3].T+local[:2,3]
        assert (xy**2).sum(axis=1).max()<.9**2,obj.name
        for v in obj.data.vertices[:][::90]:
            pt = world_to_camera_view(s,cam,obj.matrix_world @ v.co)
            assert pt.z>0 and 0<pt.x<1 and 0<pt.y<1, (obj.name,tuple(pt))
    mesh = next(o for o in p.children if o.name.startswith('新魏'))
    if p.get('infantry'):
        assert mesh.name.startswith('新魏 · '+p['infantry'])
        coords=[mesh.matrix_local @ v.co for v in mesh.data.vertices]
        assert max(v.xy.length for v in coords)<.444
        assert all(abs(max(v[i] for v in coords)+min(v[i] for v in coords))<.001 for i in (0,1))
        assert bands[0].get('甲士')==20 and bands[0]['阵位']==p['阵位']
        parts=[o for o in p.children if o.get('战阵') and not o.get('甲士')]
        assert len(parts)==3
        for obj in parts:
            rr=[v.co.xy.length for v in obj.data.vertices]
            assert min(rr)>.445 and max(rr)<.747,(obj.name,min(rr),max(rr))
        continue
    if p.get('guard_study'):
        assert mesh.name.startswith('新魏 · '+('仕' if p['纹样']=='丹阙' else '士'))
        coords=[mesh.matrix_local @ v.co for v in mesh.data.vertices]
        assert all(abs(max(v[i] for v in coords)+min(v[i] for v in coords))<.001 for i in (0,1))
        assert max(v.xy.length for v in coords)<.44
        assert bands[0].get('城楼')==8 and sum(o.get('四隅',0) for o in p.children)==4
        assert sum(o.get('狮首',0) for o in p.children)==2
        assert sum(bool(o.get('禁卫')) for o in p.children)==5
        assert all((p.location-other.location).length>1.78 for other in pieces if other!=p)
        gate=next(o for o in p.children if o.get('门钉')==62)
        heights=[v.co.z for v in gate.data.vertices]
        assert min(heights)<.10 and max(heights)>.54
        for obj in p.children:
            if obj.get('禁卫'):
                rr=[v.co.xy.length for v in obj.data.vertices]
                assert min(rr)>.445 and max(rr)<.89,(obj.name,min(rr),max(rr))
        continue
    if p.get('river_study'):
        assert bands[0].get('山组')==10
        assert mesh.name.startswith('新魏 · '+('相' if p.name.startswith('朱') else '象'))
        coords=[mesh.matrix_local @ v.co for v in mesh.data.vertices]
        assert all(abs(max(v[i] for v in coords)+min(v[i] for v in coords))<.001 for i in (0,1))
        assert max(v.xy.length for v in coords)<.434
        assert sum(o.get('玉饰',0) for o in p.children)==4
        for o in p.children:
            if not o.get('panorama'):continue
            r=[v.co.xy.length for v in o.data.vertices]
            assert max(r)<(.821 if o.get('水口') else .747),(o.name,max(r))
            if o.get('panorama')=='宝塔金鞍与象身':
                assert min(v.co.y for v in o.data.vertices)>max(v.y for v in coords)+.012
            else:assert min(r)>.44,(o.name,min(r))
        continue
    if p.get('wheel_study'):
        assert bands[0].name.startswith('腰纹 · 车甲')
        assert bands[0].get('主甲片')==bands[0].get('副甲片')==12
        assert mesh.name.startswith('新魏 · 车')
        coords=[mesh.matrix_local @ v.co for v in mesh.data.vertices]
        assert all(abs(max(v[i] for v in coords)+min(v[i] for v in coords))<.001 for i in (0,1))
        assert max(v.xy.length for v in coords)<.433
        motif=[o for o in p.children if o.get('wheel')]
        assert len(motif)==4
        assert sum(o.get('轮辐数',0) for o in motif)==12
        assert sum(o.get('正向宝钉',0) for o in motif)==4
        for o in motif:
            r=[v.co.xy.length for v in o.data.vertices]
            assert .445<min(r) and max(r)<.748,(o.name,min(r),max(r))
        continue
    if p.get('cannon_study'):
        assert bands[0].name.startswith('腰纹 · 方雷')
        coords=[mesh.matrix_local @ v.co for v in mesh.data.vertices]
        assert all(abs(max(v[i] for v in coords)+min(v[i] for v in coords))<.001 for i in (0,1))
        assert max(v.xy.length for v in coords)<.433,max(v.xy.length for v in coords)
        motif=[o for o in p.children if o.get('thunder')]
        assert len(motif)==7
        assert any(o.name.startswith('镇关 · 锁链穿关楼') for o in motif)
        # Wheel and bed intentionally straddle the inner wire. Use the
        # actual outline of the letter to check the gap in face projection.
        def clear_of_type(obj):
            for slope in (0,.2,.4,.6,.8):
                limit=max(v.y-slope*v.x for v in coords)
                if min(v.co.y-slope*v.co.x for v in obj.data.vertices)>limit+.026:
                    return True
            return False
        for o in motif:
            r=[v.co.xy.length for v in o.data.vertices]
            assert max(r)<.748,(o.name,max(r))
            if o.name.startswith(('镇关 · 披甲炮床','镇关 · 护轴辐轮','镇关 · 厚壁铜炮','镇关 · 雷纹与提耳')):
                assert min(r)>.355 and clear_of_type(o),(o.name,min(r))
            else:
                assert min(r)>.471,(o.name,min(r))
        continue
    if horse:
        assert bands[0].name.startswith('腰纹 · 回风')
        assert sum(o.get('落点数',0) for o in p.children)==8
        assert sum(bool(o.get('scenery')) for o in p.children)==6
        assert not any('宝珠' in o.name for o in p.children)
        coords=[mesh.matrix_local @ v.co for v in mesh.data.vertices]
        assert all(abs(max(p[i] for p in coords)+min(p[i] for p in coords))<.001 for i in (0,1))
        rad=max(v.xy.length for v in coords)
        assert .34<rad<.43, (mesh.name,rad)
        assert sum('马首' in o.name for o in p.children)==1
        for o in p.children:
            if o.name.startswith(('漆胎','字心','新魏')):continue
            r=min(v.co.xy.length for v in o.data.vertices)
            assert r>.431, (o.name,r)
            if o.get('horse_relief') or o.get('scenery'):
                assert r>.472 and max(v.co.xy.length for v in o.data.vertices)<.743,(o.name,r,max(v.co.xy.length for v in o.data.vertices))
        continue
    assert len([o for o in p.children if o.get('dragon')])==7
    assert bands[0].get('祥云朵数')==9
    assert max((mesh.matrix_local @ v.co).xy.length for v in mesh.data.vertices)<.43, mesh.name
    limbs=[o for o in p.children if '鳞甲与爪' in o.name]
    assert len(limbs)==2
    for o in limbs:
        # Moon-gold claw tips occupy the inner side of the annulus on both pieces.
        slot=o.data.materials.find('龙牙 | 月白金')
        tips={i for f in o.data.polygons if f.material_index==slot for i in f.vertices}
        assert tips and max(o.data.vertices[i].co.xy.length for i in tips)<.61, o.name
    for o in p.children:
        if '龙 ·' in o.name:
            r = [v.co.xy.length for v in o.data.vertices]
            assert min(r)>.45 and max(r)<.78,(o.name,min(r),max(r))
# The two palettes must describe identical geometry, including the waists.
import numpy as np
def horse_parts(piece):
    parts={}
    for o in piece.children:
        v=np.empty(len(o.data.vertices)*3,dtype='f')
        o.data.vertices.foreach_get('co',v)
        key=o.name.split('.')[0]
        parts.setdefault(key,[]).append((tuple(o.location),v.tobytes()))
    return {k:sorted(values) for k,values in parts.items()}
red,black=[horse_parts(p) for p in originals if p.get('horse_study')]
assert red.keys()==black.keys(),(red.keys(),black.keys())
for key in red:assert red[key]==black[key],key
red,black=[horse_parts(p) for p in originals if p.get('wheel_study')]
assert red==black,'Chariot geometries differ'
red,black=[horse_parts(p) for p in originals if p.get('cannon_study')]
assert red.keys()==black.keys()
for key in red:assert red[key]==black[key],key
lines = bpy.data.objects['棋路 · 九宫与星位']
assert all(abs(v.co.x)<8.305 and abs(v.co.y)<9.225 for v in lines.data.vertices), 'Trim crosses the playing surface'
assert all(i.packed_file for i in bpy.data.images if i.source=='FILE')
assert not expected
print('32 pieces on all starting squares, ten infantry bands, palace gates, river, lettering, framing and textures checked.')


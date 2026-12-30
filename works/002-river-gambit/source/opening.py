"""Place the approved pieces on the original board, in world units."""
from pathlib import Path
from math import pi
import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
s = bpy.context.scene
step = 1.84

def twin(p):
    name = p.name+' · 另翼'
    c = bpy.data.collections.new(name)
    s.collection.children.link(c)
    q = p.copy()
    q.name = name
    q['opening_copy'] = p.name
    c.objects.link(q)
    for o in p.children:
        detail = o.copy()
        c.objects.link(detail)
        detail.parent = q
    return q

def arrange():
    pieces = [o for o in bpy.context.visible_objects if o.type=='EMPTY' and '纹样' in o]
    assert len(pieces) in (22,32)
    twins = {o['opening_copy']:o for o in pieces if o.get('opening_copy')}
    files = dict(车=4,马=3,相=2,象=2,仕=1,士=1,帅=0,将=0,炮=3)
    for p in pieces:
        if p.get('opening_copy'):continue
        sign = 1 if p.name.startswith('朱') else -1
        glyph = p.name.split(' |')[0][-1]
        rank = 1.5 if p.get('infantry') else 2.5 if glyph=='炮' else 4.5
        if p.get('infantry'):
            group = [(p, (p['阵位']-3)*2)]
        else:
            file = files[glyph]
            group = [(p,-file)]
            if file: group.append((twins.get(p.name) or twin(p),file))
        for piece,x in group:
            piece.location = (sign*x*step, -sign*rank*step, 0)
            piece.rotation_euler = (0,0,0 if sign==1 else pi)
            piece['开局位置'] = 'abcdefghi'[4+sign*x]+str(int(4.5-sign*rank))
    bpy.context.view_layer.update()

def camera(code,title,target,offset,lens,ortho=None):
    cam = next((o for o in s.objects if o.type=='CAMERA' and o.name.startswith(code)),None)
    if cam is None:
        cam = bpy.data.objects.new(code+' · '+title,bpy.data.cameras.new(title))
        s.camera.users_collection[0].objects.link(cam)
    cam.location = Vector(target)+Vector(offset)
    cam.rotation_euler = (-Vector(offset)).to_track_quat('-Z','Y').to_euler()
    cam.data.lens = lens
    if ortho:
        cam.data.type='ORTHO'
        cam.data.ortho_scale=ortho
    return cam

def studio():
    s.camera = camera('50','楚河金错 · 开局',(0,-.77,.02),(0,-20,41),80)
    camera('51','九路十横',(0,0,0),(0,0,40),70,20.7).rotation_euler = (0,0,0)
    camera('52','朱阵',(-2.6,-8,.27),(-6.3,-10,8),63)
    camera('53','墨阵',(2.6,8,.27),(6.3,10,8),63)
    for side,y in [('朱',-1),('墨',1)]:
        name = side+'阵 | 横窗'
        o = s.objects.get(name)
        if o is None:
            o = bpy.data.objects.new(name,bpy.data.lights.new(name,'AREA'))
            s.camera.users_collection[0].objects.link(o)
        o.location = (-1,10.5*y,7)
        o.rotation_euler = (Vector((0,7*y,0))-o.location).to_track_quat('-Z','Y').to_euler()
        o.data.shape = 'RECTANGLE'
        o.data.size, o.data.size_y = 14,4
        o.data.energy = 1200
        o.data.color = (1,.88,.72) if y<0 else (.86,.92,1)
    # Light lacquer diffusely from above. Let the curved metal edges pick
    # up two long reflections outside the files, clear of the lettering.
    for lamp in s.objects:
        if lamp.type=='LIGHT':lamp.visible_glossy=False
    for x in (-13,13):
        name = ('西' if x<0 else '东')+'窗 | 描金'
        o = s.objects.get(name)
        if o is None:
            o = bpy.data.objects.new(name,bpy.data.lights.new(name,'AREA'))
            s.camera.users_collection[0].objects.link(o)
        o.visible_glossy=True
        o.location=(x,0,6)
        o.rotation_euler=(-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
        o.data.shape='RECTANGLE'
        o.data.size,o.data.size_y=20,3
        o.data.energy=1450
        o.data.color=(1,.88,.71) if x<0 else (.89,.94,1)
    s.render.resolution_x=s.render.resolution_y=2160
    s.render.filepath='//cover.png'
    bpy.context.view_layer.update()

if __name__=='__main__':
    arrange()
    studio()
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)

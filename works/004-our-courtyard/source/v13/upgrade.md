# 第 13 版几何建模摘录

这些函数和布局参数供研究尺寸与动画时参考。它们最初在前一版的 Blender 场景中执行。当前可编辑模型见 [scene.blend](../../scene.blend)。

```python
code=(src/'model.py').read_text('utf8')
exec(code[code.index('R=random.uniform'):code.index('def partition(')].replace('bpy.ops.wm.read_factory_settings(use_empty=True)',''))
materials.update({m.name:m for m in bpy.data.materials})
sc.frame_set(1)
def get(k):return next(o for o in sc.objects if o.name.startswith(k))
def pivot(o,xyz):
    p=Vector(xyz)
    o.data.transform(Matrix.Translation(o.location-p))
    o.location=p
def remove_vertices(o,start,end):
    bm=bmesh.new();bm.from_mesh(o.data)
    bmesh.ops.delete(bm,geom=list(bm.verts)[start:end],context='VERTS')
    bm.to_mesh(o.data);bm.free()
# Retain the entrance lintel and first pane. Window track remains operable.
o=get('北立面')
assert len(o.data.vertices)==72
for i,v in enumerate(o.data.vertices):
    x=(o.matrix_world@v.co).x
    if i>=16 and x>2.4:v.co.x+=2.4-x if i<24 or i>=56 else 2.4-2.466667
remove_vertices(o,40,56)
o=get('轨道 FOYER')
o.data.transform(Matrix.Diagonal((1.165/3.745,1,1,1)));o.location.x=1.8
for tag in 'AB':
    o=get('DRAPE_FOYER'+tag)
    o.location.x=1.8+(-1 if tag=='A' else 1)*.5825
    for fc in o.animation_data.action.fcurves:
        if fc.array_index or fc.data_path not in ('location','scale'):continue
        for pt in fc.keyframe_points:
            pt.co.y=o.location.x if fc.data_path=='location' else 1+(pt.co.y-1)*(.385/2.965)
# Replant to the north, beyond the future gym. Clear the threshold.
for i,x,y in [(11,8.1,18.9),(12,1.4,19.24),(13,4.52,19.62)]:
    o=get('庭树.%03d'%i)
    o.location+=Vector((x-o.location.x,y-o.location.y,0))
o=get('绿篱与地灯.001')
for v in o.data.vertices:
    p=o.matrix_world@v.co
    if p.x<3:v.co+=Vector((-.035,1.127,.015))
o=get('门前踏步')
for v in o.data.vertices[:32]:
    if (o.matrix_world@v.co).x>2.4:v.co.x-=.17
# Split the west cabinet face without changing the built-in washer.
o=next(o for o in sc.objects if o.name.startswith('通廊家政') and o.location.x<0)
assert all(-12.2<(o.matrix_world@v.co).x<-12.09 for v in o.data.vertices[24:56])
remove_vertices(o,24,56)
pine='P234c44';fern='P34695c';linen='f4e7d3';brass='Mdfb06a';milk='f9f5e7';cedar='Wac7046'
coal='P202a2c';copper='Mb96036';sea='P539587';amber='Leea45b';clay='Fce6542';jade='Fa1bfad';blue='F267b88'
font=bpy.data.fonts.load('C:/Windows/Fonts/msyhbd.ttc')
def label(text,x,y,z,w,h,c,angle=0):
    # Convert type to embedded outlines. Front is south, east wall faces west.
    cu=bpy.data.curves.new('铭牌','FONT');cu.body=text;cu.font=font
    cu.align_x='CENTER';cu.align_y='CENTER';cu.resolution_u=3
    ob=bpy.data.objects.new('字样',cu);col.objects.link(ob)
    me=bpy.data.meshes.new_from_object(ob)
    pts=[v.co.copy() for v in me.vertices]
    assert pts,text
    a,b=[(min(t),max(t)) for t in list(zip(*pts))[:2]]
    scale=min(w/(a[1]-a[0]),h/(b[1]-b[0]))
    start=len(vs)
    for p in pts:
        u=(p.x-sum(a)/2)*scale
        vs.append((x+u*cos(angle),y+u*sin(angle),z+(p.y-sum(b)/2)*scale))
    for p in me.polygons:face(tuple(start+i for i in p.vertices),c)
    bpy.data.objects.remove(ob,do_unlink=True);bpy.data.meshes.remove(me);bpy.data.curves.remove(cu)
def east(text,x,y,z,w,h,c):label(text,x,y,z,w,h,c,-pi/2)
def disk(x,y,z,r,d,c):rod((x-d/2,y,z),(x+d/2,y,z),r,c,48)
def loop(x,y,z,r,t,c):ring(x,y,z,r,t,c,(1,0,0))
def rail(x,y,z,w,r,c):rod((x,y-w/2,z),(x,y+w/2,z),r,c,16)
def bar(x,y,z,w,r,c):rod((x-w/2,y,z),(x+w/2,y,z),r,c,16)

```

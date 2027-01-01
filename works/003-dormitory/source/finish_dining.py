"""Final fittings, applied to the dining expansion only."""
import bmesh
# Lift the serving numbers onto the front of the awnings to leave sightlines clear.
for side in '北西南东':
    m=bpy.data.objects['B1_美食街 '+side].data
    for v in m.vertices:
        if 86.15 < v.co.y < 86.41 and 2.29 < v.co.z < 3.37:
            v.co.z+=.66
            v.co.y-=.31
    m.update()
# Separate the chopsticks in the front elevation.
m=bpy.data.objects['B1_巨碗地标 · 环形热餐岛'].data
bm=bmesh.new()
bm.from_mesh(m)
seen=set()
for v in bm.verts:
    if v in seen:continue
    part={v}; stack=[v]
    while stack:
        t=stack.pop()
        for e in t.link_edges:
            n=e.other_vert(t)
            if n not in part:part.add(n);stack.append(n)
    seen.update(part)
    if min(t.co.z for t in part)>19 and max(t.co.x for t in part)>8 and v.co.y<0:
        for t in part:
            t.co.z-=(t.co.x+.95)*.172
bm.to_mesh(m)
bm.free()
# Cap the posts and hang the lantern cords from the transverse beams.
col=bpy.data.collections['17 | B1 · 大跨桁架和餐区导向']
for s in (-1,1):
    for x in (13.92,42.3,71.5):
        box(s*x,0,27.13,.77,182,.57,steel)
    for j in range(4):
        box(0,s*(12.4+20*j),27.57,156,.26,.37,sea)
finish('B1_ROOF_吊杆承梁',(0,0,-34))
cam=bpy.data.objects['B1 · 万人食堂']
cam.location=(0,-44,-17)
cam.rotation_euler=(Vector((0,0,-25))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.lens=17

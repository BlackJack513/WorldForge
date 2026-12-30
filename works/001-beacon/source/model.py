"""North Shoal / 北屿灯塔. Run with Blender 4.5 in background mode."""
import bpy
from mathutils import Vector, Euler
from math import pi, tau, sin, cos, atan2, sqrt, radians
from random import Random
from pathlib import Path

root = Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
rng = Random(17)
uniform, choice = rng.uniform, rng.choice
materials = {}
parts = {}
def srgb(c):
    return tuple(((int(c[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4)) + (1,)

lamp, light = 'ffdc77','ffb454'
def material(c):
    if c not in materials:
        m = bpy.data.materials.new('#'+c)
        m.diffuse_color = srgb(c)
        m.use_nodes = True
        shader = m.node_tree.nodes.get("Principled BSDF")
        shader.inputs['Base Color'].default_value = srgb(c)
        shader.inputs['Roughness'].default_value = .78
        if c in (lamp,light):
            shader.inputs['Emission Color'].default_value = srgb(c)
            shader.inputs['Emission Strength'].default_value = 2 if c==lamp else .6
        materials[c] = m
    return materials[c]

def part(name):
    global v,f,colors
    v,f,colors = parts.setdefault(name,([],[],[]))

def mesh(points, faces, color):
    off=len(v)
    v.extend(points)
    f.extend([tuple(i+off for i in face) for face in faces])
    colors.extend([color]*len(faces) if isinstance(color,str) else color)

def stack(rows, c, caps=True):
    n=len(rows[0])
    faces=[]
    for j in range(len(rows)-1):
        for i in range(n):
            a,b=j*n+i,j*n+(i+1)%n
            faces.append((a,b,b+n,a+n))
    if caps:
        faces += [tuple(reversed(range(n))),tuple(range(len(rows)*n-n,len(rows)*n))]
    mesh(sum(rows,[]),faces,c)

def box(p,d,c,rot=(0,0,0)):
    mat=Euler(rot).to_matrix()
    x,y,z=[s/2 for s in d]
    stack([[Vector(p)+mat@Vector((a,b,h)) for a,b in [(-x,-y),(x,-y),(x,y),(-x,y)]] for h in (-z,z)],c)

def tube(a,b,r,c,n=10,r2=None):
    a,b=Vector(a),Vector(b)
    rot=(b-a).to_track_quat('Z','Y')
    stack([[p+rot@Vector((cos(t*tau/n)*s,sin(t*tau/n)*s,0)) for t in range(n)]
           for p,s in [(a,r),(b,r if r2 is None else r2)]],c)

def cyl(x,y,z,h,r,c,n=24,r2=None):
    tube((x,y,z),(x,y,z+h),r,c,n,r2)

def ring(x,y,z,r,w,c,n=32):
    for i in range(n):
        a,b=tau*i/n,tau*(i+1)/n
        tube((x+r*cos(a),y+r*sin(a),z),(x+r*cos(b),y+r*sin(b),z),w,c,7)

cream='fff2cd'
red='e24329'
scarlet='b72f24'
navy='213647'
iron='355067'
brass='efaa47'
wood='905043'
plank='d88a52'
pearl='edfff7'
slates=['425569','51657a','697987','3c5265','556275']
greens=['357555','438557','76a44f','91b84e']
part('01 • Ocean / 海面')
cyl(0,0,-.66,.15,5.12,navy,96,5.26)
cyl(0,0,-.51,.045,5.26,brass,96)
cyl(0,0,-.465,.36,5.26,'126181',96)
cyl(0,0,-.105,.105,5.26,'188ba2',96)
# Triangulated water with a turquoise shelf and a deeper rim.
rows=[[(0,0,.015)]]
for j in range(1,17):
    count=j*7
    row=[]
    for i in range(count):
        a=(i+uniform(-.21,.21))*tau/count
        r=5.26*j/16+(uniform(-.096,.096) if j<16 else 0)
        row.append((r*cos(a),r*sin(a),uniform(.008,.06) if j<16 else 0))
    i=k=0
    old=rows[-1]
    while i<len(old) or k<count:
        if (i+1)*count < (k+1)*len(old) or k==count:
            tri=[old[i%len(old)],row[k%count],old[(i+1)%len(old)]]
            i+=1
            if len(old)==1: continue
        else:
            tri=[old[i%len(old)],row[k%count],row[(k+1)%count]]
            k+=1
        pal=['46c8bc','5fd1be','3dc0bb'] if j<11 else ['23afb4','28b5b6','35bdb8'] if j<14 else ['1798ad','1c9fb3','1fa6b8']
        mesh(tri,[(0,1,2)],choice(pal))
    rows.append(row)
for _ in range(190):
    a=uniform(0,tau)
    r=uniform(2.15,5.04)
    x,y=r*cos(a),r*sin(a)
    box((x,y,.065),(uniform(.07,.38),uniform(.012,.041),.009),choice([pearl,'8deade','72ddd0']),(0,0,uniform(-.18,.18)))

def rock(x,y,z,rx,ry,grass=False):
    n=rng.randint(6,9)
    ang=uniform(0,1)
    pts=[(cos(ang+tau*i/n)*rx*uniform(.85,1.13),sin(ang+tau*i/n)*ry*uniform(.85,1.13)) for i in range(n)]
    rows=[[(x+u*s,y+w*s,h) for u,w in pts] for s,h in [(1.12,-.04),(1,z*.68),(.86,z)]]
    stack(rows,choice(slates))
    if grass:
        stack([rows[-1],[(x+u*.81,y+w*.81,z+.085) for u,w in pts]],choice(greens[2:]))
    if z>.36:
        stack([[(x+u*s,y+w*s,h) for u,w in pts] for s,h in [(1.13,.072),(1.27,.071)]],'b6f6e3',False)

part('02 • Basalt / 礁石')
for i in range(32):
    a=tau*i/32
    x,y=2.63*cos(a),.38+2.03*sin(a)
    if y<0 and -.72<x<1.12: continue
    rock(x,y,uniform(.72,1.54),uniform(.45,.81),uniform(.42,.72),True)
    for j in range(2):
        s=uniform(1.09,1.42)
        rock(x*s,y*s,uniform(.14,.68),uniform(.19,.54),uniform(.18,.43))
for x,y in [(-3,-2.2),(-3.9,-1.5),(3.6,1.8),(2.4,3.4),(-2,3.3),(-3.3,2.4),(3.86,-.95)]:
    rock(x,y,.62,.48,.43)
    rock(x+.35,y-.32,.26,.25,.26)
part('03 • Meadow / 草坡')
def plateau(rx,ry,z,h,c):
    stack([[(s*rx*cos(i*tau/30),.38+s*ry*sin(i*tau/30),zz) for i in range(30)]
           for s,zz in [(1,z),(.97,z+h)]],c)
plateau(2.87,2.26,0,1.58,'696575')
plateau(2.86,2.25,1.57,.14,'698945')
plateau(2.83,2.22,1.7,.08,'a8bb57')
for i in range(90):
    a=uniform(0,tau)
    x,y=2.49*cos(a),.38+1.88*sin(a)
    if y<-.8 and -.37<x<.65: continue
    for j in range(3):
        u,w=x+uniform(-.1,.1),y+uniform(-.1,.1)
        tube((u,w,1.76),(u+uniform(-.076,.076),w,uniform(1.86,2.04)),.048,choice(greens+['f6c647']),5,.005)
for i in range(8):
    x=.15-.16*i
    y=-1.67+.17*i
    box((x,y,1.794),(.48,.14,.035),choice(['eed19b','f9dfa8']),(0,0,.28))
for i in range(5):
    box((.44+i*.19,-1.32+i*.17,1.796),(.2,.33,.036),'f4d59b',(0,0,.4))

part('04 • Lighthouse / 塔身')
X,Y=-.91,.36
def lathe(z,h,r,c,end=None,n=40): cyl(X,Y,z,h,r,c,n,end)
lathe(1.77,.21,1,iron)
lathe(1.98,.13,.94,cream)
for i,c in enumerate([cream,red,cream,red,cream]):
    lathe(2.11+i*.65,.65,.89-i*.053,c,.89-(i+1)*.053)
for z,r,c in [(2.16,.91,'ddc799'),(3.41,.8,'f5deaf'),(4.71,.695,'f5deaf'),(5.27,.675,iron)]:
    lathe(z,.046,r,c)
for a,z in [(0,3.74),(pi/2,3.74),(-pi/2,3.74),(pi,3.74),(.45,5.01),(pi+.45,5.01)]:
    r=.89-(z-2.11)*.0815
    for extra,w,h,c in [(.014,.24,.41,iron),(.031,.152,.313,light),(.05,.19,.031,navy)]:
        box((X+(r+extra)*sin(a),Y-(r+extra)*cos(a),z),(w,.068,h),c,(-.081,0,a))
    box((X+(r+.06)*sin(a),Y-(r+.06)*cos(a),z-.217),(.31,.15,.055),cream,(0,0,a))
for y,w,h,c in [(-.48,.55,.83,navy),(-.53,.435,.735,'347685')]:
    box((X,y,2.08+h/2),(w,.095,h),c)
box((X,-.62,2.91),(.69,.4,.075),scarlet,(.18,0,0))
tube((X,-.6,2.6),(X,-.63,2.6),.098,brass,16)
tube((X,-.63,2.6),(X,-.64,2.6),.067,lamp,16)
for i in range(3):
    box((X,-.57-i*.16,2.03-i*.1),(.73,.21,.11),'bab4a1')

part('05 • Lantern / 灯室')
lathe(5.36,.22,.67,navy,1.04)
lathe(5.58,.085,1.065,scarlet)
lathe(5.665,.045,1.05,brass)
lathe(5.71,.18,.64,iron)
lathe(5.89,.065,.645,brass)
lathe(5.955,.72,.508,lamp,n=16)
for i in range(12):
    a=tau*i/12
    for rad,z,h,w in [(.99,5.71,.41,.021),(.57,5.93,.8,.032)]:
        cyl(X+rad*cos(a),Y+rad*sin(a),z,h,w,navy,8)
    if i%2==0:
        tube((X+.67*cos(a),Y+.67*sin(a),5.14),(X+cos(a),Y+sin(a),5.575),.033,iron)
for z,r,w,c in [(5.91,.99,.013,iron),(6.12,.99,.029,navy),(6.31,.57,.02,brass)]:
    ring(X,Y,z,r,w,c,24)
lathe(6.67,.095,.68,navy)
lathe(6.765,.07,.795,scarlet)
lathe(6.835,.44,.79,red,.13,16)
for i in range(8):
    a=tau*i/8
    tube((X+.775*cos(a),Y+.775*sin(a),6.84),(X+.126*cos(a),Y+.126*sin(a),7.28),.013,scarlet)
lathe(7.27,.135,.135,brass,.08)
lathe(7.405,.76,.029,navy)
lathe(8.16,.084,.06,brass,.026)
mesh([(X,Y,8.065),(X,Y,7.69),(X+.48,Y-.11,7.71),(X+.48,Y-.11,8.02),(X+1.06,Y+.085,7.85)],[(0,1,2,3),(3,2,4)],'ff5427')

part('06 • Keeper’s house / 守塔人小屋')
x,y=1.24,.32
box((x,y,1.9),(1.64,1.56,.25),iron)
box((x,y,2.416),(1.53,1.45,1.02),'ffe0a1')
for side in [-1,1]:
    mesh([(x-.765,y+side*.725,2.92),(x+.765,y+side*.725,2.92),(x,y+side*.725,3.6)],[(0,1,2) if side<0 else (2,1,0)],cream)
    slope=side*.72
    box((x+side*.46,y,3.245),(1.25,1.86,.115),scarlet,(0,slope,0))
    for i in range(13):
        box((x+side*.46,y-.84+.14*i,3.279),(1.24,.11,.104),choice([red,'e85831','cd4026']),(0,slope,0))
    for s in [-1,1]:
        box((x+side*.46,y+.934*s,3.245),(1.29,.072,.145),cream,(0,slope,0))
    for oy in [-.31,.31]:
        for w,h,e,c in [(.365,.48,0,navy),(.28,.39,.02,light),(.032,.43,.04,cream)]:
            box((x+side*(.78+e),y+oy,2.43),(.045,w,h),c)
        box((x+side*.832,y+oy,2.4),(.05,.35,.032),cream)
for side in [-1,1]:
    for dx in [-.54,.54]:
        box((x+dx,y+.74*side,2.42),(.296,.056,.45),iron)
        box((x+dx,y+.77*side,2.42),(.213,.038,.346),light)
        box((x+dx,y+.8*side,2.42),(.24,.024,.035),cream)
    box((x,y+.75*side,2.27),(.485,.09,.8),'286779')
    box((x,y+.8*side,2.5),(.32,.03,.23),light)
    box((x,y+.85*side,1.87),(.68,.32,.17),'d3b58e')
    tube((x,y+.73*side,3.12),(x,y+.77*side,3.12),.12,navy,16)
    tube((x,y+.77*side,3.12),(x,y+.79*side,3.12),.08,lamp,16)
box((x+.46,y+.39,3.53),(.26,.28,.8),wood)
box((x+.46,y+.39,3.94),(.34,.36,.096),cream)
tube((x,y-.95,3.68),(x,y+.95,3.68),.073,red)

part('07 • Spruces / 云杉林')
for x,y,h in [(-2.13,.67,1.9),(-2.15,-.18,1.38),(-1.86,1.46,1.45),(-1.28,1.86,1.2),(-.27,1.96,2.05),(.45,1.86,1.35),(1.52,1.52,1.37),(2.21,1,1.68),(2.36,.28,1.16),(2.12,-.46,.92)]:
    cyl(x,y,1.76,h*.55,h*.055,wood,8)
    for j,c in enumerate(choice([['154758','196455','34855b'],['1b5256','287262','4d985c'],['214c52','386a55','69984e']])):
        cyl(x,y,1.78+h*(.17+j*.195),.45*h,(.255-j*.04)*h,c,8,.008)

part('08 • Pier / 栈桥')
# Carve a clear stairway by starting the stairs over the edge of the cliff.
for i in range(13):
    y=-1.71-i*.153
    z=1.74-i*.114
    box((.15,y,z),(.91,.162,.106),choice([plank,'efb26f','c17a4b']))
    if i%3==0:
        for x in [-.265,.565]:
            cyl(x,y,.035,z+.36,.043,wood,8)
            cyl(x,y,z+.397,.045,.05,cream)
for x in [-.265,.565]:
    tube((x,-1.71,2.15),(x,-3.55,.78),.026,wood)
    tube((x,-1.71,1.6),(x,-3.55,.235),.057,wood)
for i in range(15):
    box((-.87+i*.146,-3.952,.317),(.139,.87,.09),choice([plank,'efb26f','c17a4b']))
for x in [-.86,.144,1.16]:
    for y in [-3.59,-4.31]:
        cyl(x,y,-.02,.62,.069,wood,9)
        cyl(x,y,.48,.074,.078,'e1c392',9)
for y in [-3.74,-4.16]:
    box((.15,y,.21),(2.2,.094,.14),wood)
for x,y in [(-.56,-3.9),(-.3,-4.06)]:
    cyl(x,y,.362,.323,.141,wood,12)
    for z in [.412,.618]: cyl(x,y,z,.038,.149,navy,12)
    cyl(x,y,.68,.011,.128,plank,12)
part('09 • Dinghy / 小艇')
x,y=1.91,-3.19
outline=[(-.39,-.61),(-.23,-.85),(.23,-.85),(.39,-.61),(.42,.19),(.31,.61),(0,1),(-.31,.61),(-.42,.19)]
def hull(s,z):
    return [(x+u*s,y+w*s,z+.09*max(w,0)**2) for u,w in outline]
stack([hull(.74,.035),hull(.99,.277)],red,False)
stack([hull(.99,.277),hull(1,.356),hull(.84,.356)],cream,False)
stack([hull(.84,.356),hull(.73,.115)],wood,False)
mesh(hull(.73,.115),[tuple(range(9))],plank)
for dy in [-.47,.05,.45]:
    box((x,y+dy,.298),(.66 if dy<.4 else .59,.14,.056),cream)
tube((x-.15,y-.87,.29),(x+.25,y+.64,.43),.023,wood)
box((x-.158,y-.876,.295),(.11,.32,.036),plank,(.1,0,-.26))
part('10 • Gulls / 海鸥')
for x,y,z,s,r in [(1.51,.42,5.57,.97,.21),(2.57,-.25,5.2,.7,-.23),(-3.21,-.45,4.19,.7,.27),(-2.52,1.73,4.71,.81,-.62)]:
    for side in [-1,1]:
        pts=[(0,-.09,0),(.21,-.07,.155),(.55,.045,.185),(.24,.11,.064),(0,.14,0),(.66,.106,.139)]
        pts=[Vector((x,y,z))+Euler((.13,r*.45,r)).to_matrix()@Vector((a*side,b,c))*s for a,b,c in pts]
        mesh(pts,[(0,1,3),(1,2,3),(0,3,4),(2,5,3)],[pearl,cream,pearl,navy])
    tube((x,y-.12*s,z),(x,y+.19*s,z),.064*s,cream,8,.017)

for name,(points,faces,colors) in parts.items():
    geo=bpy.data.meshes.new(name)
    geo.from_pydata(points,[],faces)
    slots=list(dict.fromkeys(colors))
    for c in slots: geo.materials.append(material(c))
    geo.polygons.foreach_set("material_index",[slots.index(c) for c in colors])
    geo.update()
    obj=bpy.data.objects.new(name,geo)
    scene.collection.objects.link(obj)
    obj.select_set(True)
    bpy.context.view_layer.objects.active=obj
bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS')
bpy.ops.export_scene.gltf(filepath=str(root/'model.glb'),export_format='GLB',use_selection=True,
                          export_animations=False,export_texcoords=False,export_yup=True)
bpy.ops.object.select_all(action='DESELECT')

# The last displayed frame is one step before the first pose repeats.
scene.frame_start,scene.frame_end=1,600
scene.render.fps=30
scene.render.resolution_x,scene.render.resolution_y=1920,1080
scene.render.resolution_percentage=100
scene.render.engine='CYCLES'
scene.cycles.samples=24
scene.cycles.use_denoising=True
scene.cycles.max_bounces=4
scene.render.image_settings.file_format='PNG'
scene.render.filepath='//renders/frame_'
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
world=bpy.data.worlds.new("Sea mist")
scene.world=world
world.use_nodes=True
bg=world.node_tree.nodes.get("Background")
bg.inputs[0].default_value=srgb('d3edff')
bg.inputs[1].default_value=.72
def link(name,data):
    ob=bpy.data.objects.new(name,data)
    scene.collection.objects.link(ob)
    return ob
target=Vector((0,0,2.75))
pivot=link("Orbit • 20s",None)
pivot.location=target
pivot.empty_display_size=.35
cam=link("Camera • 16x9",bpy.data.cameras.new("Orbit"))
cam.data.type='ORTHO'
cam.data.ortho_scale=12.35*16/9
cam.parent=pivot
cam.location=(8,-20,10.4)
cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler()
scene.camera=cam
for frame,angle in [(1,0),(601,tau)]:
    pivot.rotation_euler.z=angle
    pivot.keyframe_insert(data_path='rotation_euler',index=2,frame=frame)
for curve in pivot.animation_data.action.fcurves:
    for k in curve.keyframe_points: k.interpolation='LINEAR'
scene.frame_set(1)
sun=link("Sunset",bpy.data.lights.new("Sunset",'SUN'))
sun.location=(-6,-7,12)
sun.rotation_euler=(-sun.location).to_track_quat('-Z','Y').to_euler()
sun.data.energy=3.25
sun.data.color=(1,.81,.59)
sun.data.angle=.15
bulb=link("Beacon",bpy.data.lights.new("Beacon",'POINT'))
bulb.location=(X,Y-.61,6.31)
bulb.data.energy=22
bulb.data.color=(1,.51,.12)
bulb.data.shadow_soft_size=.38
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.67))
floor=bpy.context.object
floor.name='Studio • 背景'
floor['skip_web']=True
floor.data.materials.append(material('b3d4db'))
floor.hide_select=True
bpy.ops.object.select_all(action='DESELECT')
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        space=area.spaces.active
        space.overlay.show_overlays=False
        space.shading.type='SOLID'
        space.shading.color_type='MATERIAL'
        space.shading.show_cavity=True
        space.shading.cavity_type='WORLD'
        rv=space.region_3d
        rv.view_rotation=cam.rotation_euler.to_quaternion()
        rv.view_location=target
        rv.view_distance=13
        rv.view_perspective='CAMERA'
bpy.context.preferences.filepaths.save_version=1
bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'))

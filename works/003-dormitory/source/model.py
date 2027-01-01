"""十万人宿舍 | metric, Z up. Linked 10-bay x 5-storey sections."""
import bpy, random, numpy as np
from pathlib import Path
from math import pi,tau,cos,sin,atan2,hypot
from mathutils import Vector,Matrix
from functools import lru_cache
from contextlib import contextmanager
ROOT=Path(__file__).resolve().parents[1]
updating=bool(globals().get('update_dining'))
if not updating:
    bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
R=random.Random(301)
choice=R.choice
D=pi/2
ink='132333'; steel='305067'; navy='213b51'; blue='307fa6'; air='83cdd7'; ice='bdf6f4'
paper='fff3d9'; white='fffdf1'; mint='24c7ae'; sea='157e83'; leaf='57ac73'; lime='b9d960'
red='ef4d32'; orange='ff802b'; gold='ffbf34'; sun='ffe789'; rose='f56387'; grape='6954ad'
wood='c7814a'; tan='eeb578'; skin='f4ac78'; fog='95b1ba'; ash='587587'; light='d7e0d7'
colors=[orange,mint,rose,blue,gold,grape,leaf,red]
def group(name):
    global col
    col=bpy.data.collections.new(name)
    scene.collection.children.link(col)
def put(name,data,loc=(0,0,0),a=0):
    o=bpy.data.objects.new(name,data)
    col.objects.link(o)
    o.location=loc
    o.rotation_euler.z=a
    return o
if updating:
    mat=bpy.data.materials['漆面 · 模块顶点色']
else:
    mat=bpy.data.materials.new('漆面 · 模块顶点色')
    mat.use_nodes=True
    tree=mat.node_tree
    shader=tree.nodes.get('Principled BSDF')
    shader.inputs['Roughness'].default_value=.78
    attr=tree.nodes.new('ShaderNodeVertexColor')
    attr.layer_name='Paint'
    tree.links.new(attr.outputs[0],shader.inputs['Base Color'])
@lru_cache(None)
def rgb(c):
    x=np.array(list(bytes.fromhex(c)))/255
    return (*np.where(x<.04045,x/12.92,((x+.055)/1.055)**2.4),1.)
V=[]; F=[]; C=[]
X=Y=Z=S=0
K=1
@contextmanager
def at(x,y,z=0,a=0):
    global X,Y,Z,S,K
    old=X,Y,Z,S,K
    X,Y,Z=X+x*K-y*S,Y+x*S+y*K,Z+z
    K,S=K*cos(a)-S*sin(a),S*cos(a)+K*sin(a)
    yield
    X,Y,Z,S,K=old
def geo(v,f,c):
    n=len(V)
    V.extend((X+x*K-y*S,Y+y*K+x*S,Z+z) for x,y,z in v)
    F.extend(tuple(i+n for i in face) for face in f)
    C.extend([rgb(c)]*len(v))
def mesh(name):
    m=bpy.data.meshes.new(name)
    m.from_pydata(V,[],F)
    m.color_attributes.new(name='Paint',type='FLOAT_COLOR',domain='POINT').data.foreach_set('color',np.asarray(C,dtype=np.float32).ravel())
    m.materials.append(mat)
    m.update()
    V.clear(); F.clear(); C.clear()
    return m
def finish(name,loc=(0,0,0),a=0):
    return put(name,mesh(name),loc,a)
cube=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(x,y,z,w,d,h,c):
    w/=2; d/=2; h/=2
    geo([(x+i*w,y+j*d,z+k*h) for k in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],cube,c)
def tube(p,q,r,c,n=8,r2=None):
    p=Vector(p); q=Vector(q)
    a=(q-p).normalized()
    u=a.orthogonal().normalized()
    v=a.cross(u)
    ring=[u*cos(i*tau/n)+v*sin(i*tau/n) for i in range(n)]
    geo([p+t*r for t in ring]+[q+t*(r if r2==None else r2) for t in ring],
        [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],c)
def cyl(x,y,z,r,h,c,n=12,r2=None):
    tube((x,y,z-h/2),(x,y,z+h/2),r,c,n,r2)
def hoop(x,y,z,r,w,h,c,n=64,start=0,span=tau):
    v=[];f=[]
    for i in range(n+1):
        a=start+i*span/n
        for t,b in ((-1,-1),(1,-1),(1,1),(-1,1)):
            v.append((x+cos(a)*(r+t*w/2),y+sin(a)*(r+t*w/2),z+b*h/2))
        if i:
            for j in range(4):
                k=(i-1)*4+j
                l=(i-1)*4+(j+1)%4
                f.append((k,k+4,l+4,l))
    geo(v,f,c)
font=bpy.data.fonts.load('C:/Windows/Fonts/msyhbd.ttc')
@lru_cache(None)
def letters(t):
    data=bpy.data.curves.new('sign','FONT')
    data.body=t; data.font=font
    data.resolution_u=3
    ob=put('type',data)
    m=ob.to_mesh()
    v=np.array([tuple(p.co) for p in m.vertices])
    f=[tuple(p.vertices) for p in m.polygons]
    ob.to_mesh_clear()
    bpy.data.objects.remove(ob,do_unlink=True)
    bpy.data.curves.remove(data)
    return (v-(v.max(0)+v.min(0))/2)/np.ptp(v[:,0]),f
def label(x,y,z,t,w,c=white,flat=False):
    v,f=letters(t)
    geo([(x+i*w,y+(j*w if flat else 0),z+(0 if flat else j*w)) for i,j,_ in v],f,c)
def sign(x,y,z,t,w,h,c=ink,fg=white):
    box(x,y,z,w,.22,h,c)
    v,_=letters(t)
    label(x,y-.116,z,t,min(w*.83,h*.8/np.ptp(v[:,1])),fg)
def human(x,y,z=0,role=None,a=0):
    if role==None: role=R.randrange(8)
    outfit=[blue,ice,rose,gold,red,sea,grape,paper][role]
    hair=[ink,wood,grape,navy,ink,wood,ink,red][role]
    with at(x,y,z,a):
        cyl(0,0,.012,.32,.02,ash,8)
        for i in [-1,1]:
            box(i*.113,0,.36,.16,.19,.59,navy)
            box(i*.113,-.055,.076,.19,.31,.13,ink)
            box(i*.286,0,1,.12,.23,.35,outfit)
            box(i*.286,-.035,.765,.116,.18,.16,skin)
        box(0,0,.93,.46,.32,.62,outfit)
        box(0,-.168,1.132,.12,.02,.12,white if role!=1 else red)
        box(0,0,1.45,.42,.39,.43,skin)
        box(0,0,1.65,.46,.43,.144,hair)
        box(0,.17,1.48,.46,.105,.24,hair)
        for i in [-1,1]:
            box(i*.093,-.2,1.48,.038,.018,.058,ink)
        if role==1:
            box(0,0,1.748,.41,.36,.125,white)
            box(0,-.19,1.755,.12,.018,.035,red);box(0,-.19,1.755,.034,.018,.10,red)
        if role in (0,3):
            box(0,-.065,1.7,.49,.58,.065,outfit)
            box(0,0,1.78,.45,.39,.13,outfit)
            if role==3:
                box(0,.35,1,.55,.41,.54,gold);box(0,.35,1.18,.57,.43,.05,ink)
            else: box(0,-.208,1.482,.43,.04,.105,ink)
        if role==2:
            for i in [-1,1]:
                box(i*.252,.08,1.367,.123,.23,.65,hair)
                box(i*.26,-.074,1.48,.12,.18,.22,rose)
            box(0,0,1.75,.49,.095,.078,rose)
            box(0,0,.693,.54,.42,.19,ink)
def bed(x,z,role):
    c=[blue,mint,rose,gold][role]
    with at(x,0,z):
        box(0,.57,1.28,2.38,.07,2.56,navy)
        box(-1.15,0,1.28,.10,1.16,2.56,steel)
        box(0,0,.26,2.23,1.09,.48,wood)
        for i in [-.54,.54]:
            box(i,-.56,.27,1.04,.055,.35,tan)
            box(i,-.599,.31,.27,.035,.037,navy)
        box(0,0,.61,2.20,1.05,.21,paper)
        box(-.78,0,.795,.44,.86,.16,white)
        box(.39,-.01,.79,1.35,1.065,.15,c)
        box(.39,-.53,.688,1.35,.07,.36,c)
        box(-.185,-.048,.875,.14,1.086,.04,white)
        box(-.185,-.576,.69,.14,.022,.36,white)
        box(0,.32,1.69,2.16,.4,.076,wood)
        for i in range(5):
            h=R.uniform(.19,.37)
            box(.53+i*.095,.34,1.73+h/2,.076,.24,h,choice(colors))
        box(-.64,.28,1.60,.71,.15,.079,sun)
        box(-.63,.513,1.27,.68,.04,.46,paper)
        box(-.63,.48,1.27,.59,.032,.36,choice([air,leaf,orange,rose]))
        box(.088,.48,1.35,.39,.07,.38,fog)
        box(.088,.435,1.35,.31,.031,.31,white)
        for j in range(3):
            for i in range(4):
                box(.009+i*.051,.413,1.276+.051*j,.028,.013,.026,red if not i else ash)
        box(.09,.409,1.451,.295,.015,.063,red)
        box(-.756,.46,1.226,.22,.019,.251,sea)
        box(-.501,.46,1.166,.19,.02,.138,blue)
        tube((-.502,.452,1.36),(-.502,.43,1.36),.057,sun,10)
        box(-.84,.22,.891,.29,.146,.034,ink)
        box(-.84,.22,.912,.26,.123,.012,air)
        cyl(.22,.24,1.852,.093,.239,c)
        cyl(.22,.24,1.974,.079,.014,ink)
        box(0,-.57,2.34,2.28,.077,.064,fog)
        for i in range(R.randint(2,7)):
            box(1.02-.108*i,-.57,1.41,.112,.10+(i%2)*.064,1.87,c if i%2 else sea if role==1 else ash)
        if role==0:
            box(-.55,.26,1.84,.59,.25,.2,blue)
            for i in (-.74,-.38):tube((i,.1,1.80),(i,.18,1.80),.072,ink)
            box(-.58,.126,1.86,.36,.025,.093,ice)
        if role==1:
            box(-.53,.29,1.93,.56,.29,.4,white)
            box(-.53,.132,1.93,.24,.04,.07,red);box(-.53,.132,1.93,.07,.04,.24,red)
        if role==2:
            tube((-.61,.125,1.97),(-.61,.195,1.97),.226,rose,16)
            tube((-.61,.1,1.97),(-.61,.126,1.97),.19,ice,16)
            for i in range(3):cyl(-.26+.12*i,.24,1.83,.044,.21,choice([rose,grape,paper]))
        if role==3:
            for i in [-.77,-.34]:
                box(i,.287,1.885,.402,.33,.308,tan)
                box(i,.287,1.89,.09,.34,.316,paper)
        if R.random()<.115: human(-.56,-1.03,0,role,.67)
def racks():
    group('01 | 居住 · 20 排 × 2 面 × 50 层 × 50 床')
    patterns=[]
    for k in range(4):
        for j in range(5):
            z=j*2.6
            for i in range(10): bed((i-4.5)*2.4,z,(i+j+k+(i*i+3*j*i+7*k*j)%7)%4)
            box(0,-.92,z-.085,24,3.04,.17,steel)
            box(0,-1.5,z+.007,24,1.8,.014,fog)
            box(0,-2.41,z-.075,24,.08,.069,colors[k])
            box(0,-2.37,z+.96,24,.061,.075,steel)
            box(0,-2.37,z+.49,24,.044,.045,ash)
            for i in range(10): box(i*2.4-11.97,-2.37,z+.48,.06,.06,1,navy)
        patterns.append(mesh('住宅模组 %d · 50 铺'%k))
    for s in range(4):
        for r in range(5):
            for b in range(2):
                for j in range(10):
                    for i in range(5):
                        k=(3*s+r+b+2*j+i)%4
                        x=(i-2)*24*(-1)**b; y=63+r*6.4+(.61 if b else -.61)
                        a=s*D
                        o=put('BED_%d%d%d%d%d_%d'%(s,r,b,j,i,k),patterns[k],(cos(a)*x-sin(a)*y,sin(a)*x+cos(a)*y,j*13),a+b*pi)
                        o['beds']=50
    for side in range(4):
        with at(0,0):
            for r in range(5):
                y=63+r*6.4
                box(0,y,130.09,120,6.1,.38,steel)
                for x in range(-60,61,12):
                    box(x,y,130.38,.34,6.13,.24,ash)
                for j in range(1,11):
                    for b in [-1,1]:
                        box(0,y+b*3.032,j*13-.24,120,.16,.46,navy)
                        box(0,y+b*3.113,j*13-.21,119.8,.045,.126,[orange,mint,rose,gold][side])
            for i in [-1,1]:
                for j in range(50):
                    box(i*62,75.8,j*2.6-.135,4,31.8,.27,ash)
                    box(i*63.93,75.8,j*2.6+.53,.1,31.8,1.06,navy)
                for y in (65,75.8,86.6):
                    box(i*65.98,y,65,4,5,130,steel)
                    box(i*68,y,65,.14,3.5,130,air)
        finish('连廊及电梯 · '+'北西南东'[side],a=side*D)
def setup():
    group('99 | 摄影')
    cam=put('中庭 · 广角',bpy.data.cameras.new('24mm'),(14,-55,44))
    cam.data.lens=22
    cam.rotation_euler=(Vector((0,3,10))-cam.location).to_track_quat('-Z','Y').to_euler()
    scene.camera=cam
    scene.world=bpy.data.worlds.new('天光')
    scene.world.color=(.65,.78,1)
    for i,loc in enumerate(((31,-28,90),(-40,20,72))):
        l=put('中庭天窗',bpy.data.lights.new('柔光','AREA'),loc)
        l.data.energy=92000; l.data.shape='DISK'; l.data.size=58
        l.data.color=(1,.81,.58) if not i else (.68,.86,1)
    scene.render.engine='CYCLES';scene.cycles.samples=12
    scene.render.resolution_x=1920;scene.render.resolution_y=1080;scene.render.resolution_percentage=100
    scene.view_settings.view_transform='Standard'
    for a in bpy.context.screen.areas:
        if a.type=='VIEW_3D':
            v=a.spaces.active
            v.clip_end=800; v.region_3d.view_perspective='CAMERA'
            v.overlay.show_overlays=False
            v.shading.color_type='VERTEX'
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'scene.blend'),compress=True)
if not updating:
    racks()
    exec((ROOT/'source/city.py').read_text('utf8'))
    exec((ROOT/'source/dining.py').read_text('utf8'))
    setup()


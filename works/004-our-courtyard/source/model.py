"""004 / A Home for Two. One unit = one metre. Garden faces -Y."""
import bpy, random, json, sys
from math import *
from mathutils import Vector, Matrix
from pathlib import Path
src=Path(__file__).resolve().parent
root=src.parent
random.seed(24)
R=random.uniform
pick=random.choice
tau=2*pi
sys.path.insert(0,str(src))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC'
materials={}
def mat(c):
    if c in materials:return materials[c]
    k=c[0] if len(c)>6 else ''
    rgb=[(v/255)**2.2 for v in bytes.fromhex(c[-6:])]
    m=bpy.data.materials.new(c)
    m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    m.diffuse_color=(*rgb, .14 if k=='G' else 1)
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Roughness'].default_value={'M':.27,'G':.08,'P':.14,'L':.3}.get(k,.68)
    if k=='M':p.inputs['Metallic'].default_value=.48
    if k=='G':p.inputs['Alpha'].default_value=.14
    if k in ['L','E']:
        p.inputs['Emission Color'].default_value=(*rgb,1)
        p.inputs['Emission Strength'].default_value=3 if k=='L' else .8
    materials[c]=m
    return m
col=None
vs=[];fs=[];cs=[];sm=[]
def group(name,room=None):
    global col,title
    if vs:
        # Offsets for the retained freestanding furniture in the enlarged north bays.
        dx,dy=0,0
        if title.startswith(('北立面','整墙','嵌入','台面','通高','双台盆','玄关换')):dy=1.6
        if title.startswith('双人写字'):dy=1.19
        if title.startswith('通廊家政') and vs[0][0]<0 or title.startswith('洗烘'):dx=-3
        if title.startswith('门前踏步'):
            vs[:]=[(x,y+1.6 if abs(x)<=2.51 else y,z) for x,y,z in vs]
        if title.startswith("东墙咖啡"):
            vs[:]=[(-x,y+1.03,z) for x,y,z in vs]
            fs[:]=[f[::-1] for f in fs]
        if dx or dy:vs[:]=[(x+dx,y+dy,z) for x,y,z in vs]
        center=Vector([(max(a)+min(a))*.5 for a in zip(*vs)])
        me=bpy.data.meshes.new(title)
        me.from_pydata([Vector(v)-center for v in vs],[],fs)
        palette=list(dict.fromkeys(cs))
        for c in palette:me.materials.append(mat(c))
        mi={c:i for i,c in enumerate(palette)}
        me.polygons.foreach_set('material_index',[mi[c] for c in cs])
        me.polygons.foreach_set('use_smooth',sm)
        me.update()
        ob=bpy.data.objects.new(title,me);ob.location=center;col.objects.link(ob)
        vs.clear();fs.clear();cs.clear();sm.clear()
    if room:
        col=bpy.data.collections.new(room);sc.collection.children.link(col)
    title=name
def face(f,c,s=False):
    fs.append(f);cs.append(c);sm.append(s)
def box(x,y,z,w,d,h,c,b=0,a=0,tilt=0):
    rot=Matrix.Rotation(a,3,'Z')@Matrix.Rotation(tilt,3,'X') if a or tilt else None
    def put(p):
        u,v,t=rot@Vector(p) if rot else p
        vs.append((x+u,y+v,z+t))
    n=len(vs)
    if not b:
        for k in [-1,1]:
            for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]:put((i*w*.5,j*d*.5,k*h*.5))
        for f in [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:face(tuple(i+n for i in f),c)
        return
    b=min(b,min(w,d,h)*.498)
    half=[k*.5-b for k in (w,d,h)]
    # shared rounded edges with flat stretches along all three axes
    parts=[[-k-b,-k-b*.58,-k,k,k+b*.58,k+b] for k in half]
    ids={}
    def idx(p):
        if p not in ids:
            q=[parts[j][i] for j,i in enumerate(p)]
            t=[min(max(v,-k),k) for v,k in zip(q,half)]
            ids[p]=len(vs)
            put(Vector(t)+(Vector(q)-Vector(t)).normalized()*b)
        return ids[p]
    for axis in range(3):
        for side in [0,5]:
            for i in range(5):
                for j in range(5):
                    f=[]
                    for u,v in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]:
                        p=(side,u,v)
                        f.append(idx(p[-axis:]+p[:-axis]))
                    face(f if side else f[::-1],c,True)
def lathe(x,y,z,profile,c,n=32,ratio=1,axis=(0,0,1),flat=False):
    rot=Vector((0,0,1)).rotation_difference(Vector(axis).normalized())
    start=len(vs)
    for r,h in profile:
        for i in range(n):
            a=tau*i/n
            vs.append(tuple(Vector((x,y,z))+rot@Vector((r*cos(a),r*sin(a)*ratio,h))))
    for j in range(len(profile)-1):
        for i in range(n):
            k=start+j*n;l=(i+1)%n
            face((k+i,k+l,k+n+l,k+n+i),c,not flat)
    face(tuple(range(start+n-1,start-1,-1)),c)
    face(tuple(range(len(vs)-n,len(vs))),c)
def cyl(x,y,z,r,h,c,n=24,ratio=1,rt=None):
    lathe(x,y,z,[(r,-h/2),(r if rt is None else rt,h/2)],c,n,ratio)
def rod(p,q,r,c,n=10,r2=None):
    v=Vector(q)-Vector(p)
    lathe(*p,[(r,0),(r if r2 is None else r2,v.length)],c,n,1,v)
def ball(x,y,z,rx,ry,rz,c,n=16,axis=(0,0,1),flat=False):
    lathe(x,y,z,[(rx*cos(a),rz*sin(a)) for a in [-1.56+i*3.12/(n//2) for i in range(n//2+1)]],c,n,ry/rx,axis,flat)
def ring(x,y,z,r,t,c,axis=(0,0,1),ratio=1):
    lathe(x,y,z,[(r+t*cos(i*pi/4),t*sin(i*pi/4)) for i in range(9)],c,36,ratio,axis)
    del fs[-2:];del cs[-2:];del sm[-2:]
def line(points,r,c):
    for p,q in zip(points,points[1:]):rod(p,q,r,c)
white='f8f0db';wall='efe4cd';cream='Ff2dfbd';ink='242a30';metal='M33373b';gold='Mcb914f';steel='Mafb8b6'
oak='Wbd8150';wood='W885233';dark='W50352a';glass='G7bbace';lamp='Lffce82';green='39705b';rust='Fc46038';sage='F76816a'
def slats(x,y,z,w,h,c=oak,step=.085,side=False):
    for i in range(round(w/step)):
        k=-w/2+step*(i+.5)
        if side:box(x,y+k,z,.053,step*.61,h,c)
        else:box(x+k,y,z,step*.61,.053,h,c)
def pendant(x,y,z,r=.23,top=3.9):
    rod((x,y,z),(x,y,top),.009,metal)
    cyl(x,y,top-.032,.085,.055,metal)
    cyl(x,y,z+.08,.038,.16,gold)
    lathe(x,y,z,[(r,-.022),(r,0),(r*.85,.034),(r*.24,.109)],pick([gold,oak,dark]))
    ball(x,y,z-.04,r*.68,r*.68,.078,lamp)
def pot(x,y,z,h=1):
    r=h*.146
    lathe(x,y,z,[(r*.6,0),(r*.83,h*.028),(r,h*.228),(r*.94,h*.242)],pick([white,'c47850','b1a692']),18)
    cyl(x,y,z+h*.246,r*.88,.006,dark,16)
    for i in range(15):
        a=i*2.4;l=R(.13,.29)*h;t=h*R(.42,.91)
        q=x+l*cos(a),y+l*sin(a),z+t
        rod((x,y,z+h*.24),q,.005*h,green,5)
        ball(*q,h*.062,h*.029,h*.171,pick(['2c6046','608046','89a557','477654']),8,(l*cos(a),l*sin(a),.13*h))
def vase(x,y,z,h,c):
    lathe(x,y,z,[(r*h,t*h) for r,t in [(.21,0),(.33,.11),(.37,.31),(.32,.56),(.13,.79),(.12,1),(.09,1),(.08,.86)]],c)
def bouquet(x,y,z,h=.32):
    vase(x,y,z,h,white)
    for i in range(15):
        p=(x+R(-.65,.65)*h,y+R(-.55,.55)*h,z+h*R(1.35,2.16))
        rod((x,y,z+.9*h),p,.004,green,6)
        ball(*p,.034,.032,.045,pick(['f7b93d','fbf4ce','ef7940']),8)
def mug(x,y,z,c=white):
    lathe(x,y,z,[(.034,0),(.043,.01),(.046,.09),(.04,.09),(.039,.073)],c,20)
    cyl(x,y,z+.078,.039,.002,dark)
    ring(x+.046,y,z+.05,.027,.007,c,(0,1,0))
def book(x,y,z,c,w=.28,a=0):
    for dz,h,k in [(.017,.026,white),(.002,.004,c),(.032,.004,c)]:box(x,y,z+dz,w,w*.72,h,k,0,a)
def books(x,y,z,n,step=.048):
    for i in range(n):
        h=R(.17,.31);k=x+step*i
        box(k,y,z+h/2,step-.002,.17,h,pick(['b87446','e8cf96','40585c','847869','7a4233','a9b298',white]))
        for t in [.04,.06]:box(k,y-.086,z+t,step*.7,.003,.005,gold)
def art(x,y,z,w,h):
    box(x,y,z,w,.052,h,dark)
    box(x,y-.03,z,w-.048,.02,h-.048,white)
    box(x,y-.042,z,w*.84,.005,h*.82,'ead2ae')
    def disk(u,v,r,c,k):
        rod((x+u*w,y-.045-k*.003,z+v*h),(x+u*w,y-.048-k*.003,z+v*h),r*min(w,h),c,56)
    disk(.145,.18,.142,'db7540',1)
    for i,(u,r,c) in enumerate([(-.13,.229,'a59462'),(.099,.195,'507064'),(-.03,.144,'29454a')]):
        disk(u,-.12-i*.052,r,c,i+2)
def curtain(x,y,w,h=3):
    for i in range(int(w/.065)):
        cyl(x+i*.065,y+sin(i*2.8)*.033,h/2,.054,h-.035,'Fe6dabe',10,1.3)
def glasswall(x,y,w,h=3,base=0,side=False,n=4):
    def panel(k,z,l,d,t,c):
        if side:box(x,y+k,z,d,l,t,c)
        else:box(x+k,y,z,l,d,t,c)
    panel(0,base+h/2,w,.012,h,glass)
    for i in range(n+1):panel(w*(i/n-.5),base+h/2,.056,.105,h,metal)
    for t in [.04,h-.04]:panel(0,base+t,w,.12,.08,metal)
def partition(x,y,width,door,sign=1):
    # Sliding panel outside wall on corridor face. Clear width 1.08 m.
    for a,b in [(x-width/2,door-.56),(door+.56,x+width/2)]:box((a+b)/2,y,1.55,b-a,.16,3.1,wall)
    box(door,y,2.73,1.12,.16,.74,wall)
    for i in [-1,1]:box(door+i*.56,y,1.18,.05,.21,2.36,wood)
    side=1 if x>0 else -1
    box(door+side*.58,y+.125*sign,2.41,2.42,.08,.08,metal)
    box(door+side*1.065,y+.124*sign,1.18,1.19,.053,2.34,oak)
    box(door+side*.57,y+.16*sign,1.04,.034,.033,.28,metal)
group('基础与台基','01   建筑  /  主体')
for x,y,w,d in [(0,3.4,10,10.4),(-9,1.9,8,13.4),(7.5,1.9,5,13.4)]:
    box(x,y,-.225,w,d,.35,'8b8275')
    box(x,y,-.026,w,d,.05,wood)
    for i in range(round(d/.2)):
        pitch=w/round(w/2.5)
        for j in range(round(w/2.5)):
            box(x-w/2+pitch*(j+.5),y-d/2+.1+.2*i,-.012,pitch-.003,.198,.024,pick(['Wd3a06f','Wcf9965','Wd7a576','Wd9a777']))
group('南向客厅幕墙与推拉门')
for x in [-3.1,3.1]:glasswall(x,-1.8,3.8,3.25,n=3)
for x in [-1.2,1.2]:box(x,-1.8,1.63,.11,.15,3.26,metal)
box(0,-1.8,3.38,10,.24,.26,wood)
glasswall(0,-1.8,10,.46,3.51,n=8)
group('北立面  /  玄关')
box(-2.57,7,1.99,4.86,.22,3.98,wall)
box(.53,7,1.35,1.34,.14,2.7,wood)
slats(.53,7.09,1.35,1.32,2.7)
for a in [-1,1]:box(.99,7+.13*a,1.15,.04,.06,.8,gold)
box(.53,7,3.34,1.34,.22,1.28,wall)
glasswall(3.1,7,3.8,3.98,n=3)
for s in [-1,1]:
    group(('东' if s>0 else '西')+'翼  /  围护')
    extra=3 if s<0 else 0
    x=s*(7.5+extra/2)
    if s<0:box(x,8.6,1.55,5+extra,.2,3.1,wall)
    for a,b in [(-4.8,-3.8),(-.6,3.6),(7.78,8.6)]:
        if s>0 and a>0:continue
        if s>0 and b>2.9:b=2.9
        box(s*(9.9+extra),(a+b)/2,1.55,.2,b-a,3.1,wall)
    for a,b,h in [(-3.8,-.6,2.22 if s<0 else .42),(3.6,7.78,1.68 if s>0 else .33)]:
        if a>0:continue
        box(s*(9.9+extra),(a+b)/2,h/2,.2,b-a,h,wall)
        glasswall(s*(9.9+extra),(a+b)/2,b-a,3.1-h,h,True,3)
    for a,b in [(-4.8,1.28),(2.9,8.6)]:
        box(5*s,(a+b)/2,1.56,.2,b-a,3.12,wall)
    box(s*5,3.4,3.55,.2,10.4,.86,wall)
    box(s*5,2.09,2.79,.2,1.62,.68,wall)
    partition(x,1.28,4.85+extra,s*5.91,1)
    partition(x,2.9,4.85+extra,s*5.91,-1)
    glasswall(s*(7.12+extra/2),-4.8,4.04+extra,3.1,n=3+int(extra*.67))
    box(s*(9.56+extra),-4.8,1.55,.86,.24,3.1,wood)
    slats(s*(9.56+extra),-4.945,1.55,.86,3.1,oak)
    for xx in [5.02,9.94+extra]:
        box(s*xx,-4.8,1.56,.18,.24,3.12,metal)
    group('通廊家政柜')
    if s>0:box(s*9.48,2.09,1.35,.6,1.4,2.7,wood)
    else:
        box(-9.48,2.09,1.866,.6,1.4,1.668,wood)
        for k in [-1,1]:box(-9.48,2.09+k*.52,.515,.6,.36,1.03,wood)
    for k in [-1,1]:
        box(s*9.16,2.09+k*.35,1.35,.043,.684,2.69,oak)
        box(s*9.122,2.09+k*.063,1.2,.032,.023,.41,gold)
    art(s*8.38,2.799,1.56,1.19,1.12)
    pot(s*8.64,2.4,0,1.23)
group('ROOF  /  中央高窗顶盖','02   屋盖  /  俯视时隐藏')
for x,y,w,d,z in [(0,2.36,11.42,11.17,3.97),(-7.58,.86,6.26,13.56,3.1),(7.58,.86,6.26,13.56,3.1)]:
    group('ROOF  /  挑檐')
    d+=1.6;y+=.8
    # keep side roofs clear of the high living volume
    if x:
        w=5.71+(3 if x<0 else 0);x=copysign(5+w/2,x)
    box(x,y,z+.045,w-.14,d-.12,.09,oak)
    box(x,y,z+.23,w,d,.28,white)
    box(x,y,z+.405,w+.03,d+.03,.07,metal)
    box(x,y,z+.45,w-.36,d-.36,.05,'908b7d')
    box(x,y-d/2+.238,z-.012,w-.45,.027,.024,lamp)
    for i in range(int(w/.145)):box(x-w/2+.12+i*.145,y-d/2+.64,z-.016,.016,1.06,.032,wood)
    for i in [-1,1]:
        box(x+i*(w/2-.26),y,z-.012,.027,d-.36,.024,lamp)
    for lx in [x-w*.27,x+w*.27]:
        for ly in [y-3,y,y+3]:cyl(lx,ly,z-.019,.085,.038,lamp,16)
group('ROOF  /  主跨横梁')
for yy in [-1.77,2.7,8.5]:box(0,yy,3.78,10,.23,.38,wood)
group('露台  /  木平台','03   池畔与园林')
def deck(x,y,w,d):
    box(x,y,-.27,w,d,.32,'aa754f')
    n=round(d/.15)
    for i in range(n):box(x,y-d/2+(i+.5)*d/n,-.084,w,d/n-.002,.054,pick([oak,'Wac7149','Wb87a50','Wc28b5c']))
deck(0,-3.3,10,3)
deck(-1.5,-5.81,24.8,2.02)
deck(-1.5,-11.91,24.8,1.38)
for s in [-1,1]:deck(8.9 if s>0 else -10.4,-9.02,4 if s>0 else 7,4.4)
group('泳池  /  石材溢水边')
for s in [-1,1]:
    box(0,-9.02+2.02*s,-.088,13.8,.36,.13,wall)
    box(6.72*s,-9.02,-.088,.36,3.68,.13,wall)
    box(0,-9.02+2.04*s,-.79,13.8,.35,1.26,'4d989e')
    box(6.72*s,-9.02,-.79,.35,4.04,1.26,'4d989e')
box(0,-9.02,-1.48,13.8,4.4,.18,'55adac')
box(0,-9.02,-.196,13.12,3.72,.062,'P369fa8')
for i in range(4):box(-6.32+i*.38,-9.02,-.31-i*.22,.38,3.65,.17,'87cacc')
for x in [4.6,5.23]:
    line([(x,-6.91,-.05),(x,-6.91,.37),(x,-7,.48),(x,-7.34,.48),(x,-7.45,.37),(x,-7.45,-1.2)],.027,steel)
for i in range(5):box(4.915,-7.45,-.05-i*.24,.62,.09,.038,steel)

for s in [-1,1]:
    group('双人日光床' if s==1 else '露台休憩')
    for i in ([-1,1] if s>0 else []):
        x=8.83*s+i*.73
        box(x,-9.21,.128,.84,2.1,.14,wood,.04)
        box(x,-9.45,.238,.82,1.51,.138,cream,.058)
        box(x,-8.42,.396,.82,.72,.14,cream,.05,0,.55)
        box(x,-8.27,.553,.58,.24,.105,sage if s==1 else rust,.05,0,.55)
        for k in [-.8,.8]:box(x,-9.21+k,.045,.72,.1,.2,metal)
    if s>0:
        cyl(8.83*s,-9.27,.153,.11,.42,wood)
        cyl(8.83*s,-9.27,.38,.28,.05,white)
        mug(8.83*s,-9.27,.407)
        mug(8.69,-9.18,.407,sage)
    for y in [-6.11,-11.96]:pot(10.17*s-(3 if s<0 else 0),y,-.06,1.45)
    group('外廊  /  格栅廊架')
    for x in [5.21,12.91 if s<0 else 9.91]:box(s*x,-5.64,1.52,.119,.119,3.16,metal)
    for i in range(8):box(s*((12.9 if s<0 else 9.9)-i*.125),-5.23,1.52,.062,.58,3.16,oak)
    pot(s*4.21,-3.21,-.06,1.48)
    for i in range(2):
        box(s*(2.96+i*.61),-3.68,.184,.56,.62,.48,cream,.12)
group('门前踏步与庭院')
box(0,8,-.17,5,2,.31,'ada699')
for i in range(3):box(0,9.23+i*.46,-.095-i*.15,5,.46,.16,wall)
for i in range(5):box(0,10.72+i*.75,-.49,2.1,.66,.12,wall)
for x,y,w,d in [(-1.5,12.4,39,7.6),(-1.5,-13.7,39,2.2),(-17.46,-2,7.08,21.2),(14.46,-2,7.08,21.2),(-13.45,1.9,.9,13.4),(10.45,1.9,.9,13.4)]:
    box(x,y,-.78,w,d,.62,'7e995d')
box(-1.5,.7,-1.52,39,31,.53,'565347')
def tree(x,y,h):
    if x>8 and y>10:x=5.3
    if x>10 and y>=1:x=16.55
    group('庭树')
    z=-.48
    rod((x,y,z),(x+.1,y,z+h*.71),h*.034,dark,9,.047)
    for i in range(11):
        a=i*2.4;l=R(.11,.29)*h
        tx=x+l*cos(a);ty=y+l*sin(a);tz=z+h*R(.52,.93)
        rod((x,y,z+h*.35),(tx,ty,tz),.062,wood,7,.025)
        for k in range(5):
            ball(tx+R(-.11,.11)*h,ty+R(-.11,.11)*h,tz+R(-.05,.1)*h,h*R(.11,.21),.148*h,h*R(.09,.155),pick(['406c48','628348','839948','a6ac55','5b8143','355b40']),8,flat=True)
for s in [-1,1]:
    for y in [-10.7,-4.8,1,6.8,11.8]:tree((R(13.1,15.6)+(3 if s<0 else 0))*s,8.5 if s<0 and y==6.8 else y,R(4.6,7.4))
    for x in [4.1,9.4]:tree(s*x,13.8,R(5,7))
    group('绿篱与地灯')
    box(16 if s>0 else -19,0,.33,.19,28,1.6,wood)
    if s>0:box(12.36,-4.85,.29,1.12,12.3,1.53,'3a5a37')
    else:
        for a,b,h in [(-11,2.6,1.53),(2.6,8.3,.706),(8.3,13,1.53)]:
            if a==2.6:continue
            box(-15.36,(a+b)/2,h/2-.475,1.12,b-a,h,'3a5a37')
    for i in range(102):
        y=-12+i*.25
        if s<0 and 2.45<y<8.55:continue
        ball(s*(R(11.6,12.5)+(3 if s<0 or y>1.35 else 0)),y,R(.22,.98)-(.79 if s<0 and 2.45<y<8.55 else 0),.69,.61,R(.41,.7),pick(['668449','305842','527043','8c9e4d']),8,flat=True)
    for y in [-11.5,-7,-2,3,8]:
        if s>0 and y>1:continue
        box(s*(11.2 if s>0 else 14.2),y,.06,.14,.14,1.04,ink)
        box(s*(11.2 if s>0 else 14.2),y,.49,.16,.16,.105,lamp)
    pot(s*1.89,9.6,-.015,1.28)
group('草丛')
box(-1.5,-18.21,-.803,39,6.82,.664,'83995e')
box(-1.5,-18.21,-1.528,39,6.82,.526,'565347')
for i in range(107):
    x=R(-16,16);y=R(-14.5,-13.45)
    ball(x,y,-.35,.54,.39,.32,pick(['849853','97a055','758349']),8,flat=True)
group('整墙橱柜','04   开放厨房  /  两人餐桌')
for i in range(7):
    x=-4.46+.592*i
    if i<2:continue
    box(x,6.565,.444,.59,.64,.88,wood)
    box(x,6.55,2.29,.59,.633,1.14,oak)
    box(x,6.21,2.29,.58,.05,1.12,wall)
    if i in [2,3,6]:
        for j in range(3):
            box(x,6.21,.21+j*.262,.583,.06,.25,oak)
            box(x,6.17,.296+j*.262,.23,.027,.015,metal)
for x in [-2.086,-1.5]:box(x,6.21,.45,.58,.055,.81,oak)
box(-1.795,6.47,.905,2.99,.797,.069,white,.019)
box(-1.795,6.845,1.319,2.99,.04,.76,'e2ceb0')
box(-1.795,6.27,1.704,2.97,.046,.039,lamp)
group('嵌入烤箱  /  上置灶台')
x=-2.68
box(x,6.169,.471,.58,.055,.714,metal,.024)
box(x,6.132,.402,.496,.025,.398,'101723',.012)
for k in range(3):box(x,6.114,.283+k*.098,.396,.009,.009,'6c6864')
box(x,6.082,.621,.523,.074,.039,steel,.014)
for i in [-1,1]:rod((x+i*.197,6.14,.745),(x+i*.197,6.081,.745),.047,steel,20)
box(x,6.136,.75,.145,.022,.055,ink)
for i in range(4):box(x-.044+i*.029,6.123,.75,.016,.004,.023,lamp)
box(x,6.465,.948,.65,.54,.023,ink,.011)
for i in [-1,1]:
    for j in [-1,1]:ring(x+i*.159,6.465+j*.127,.961,.098,.004,steel)
cyl(x-.428,6.634,1.05,.163,.16,'ba5634')
cyl(x-.428,6.634,1.14,.175,.026,wall)
cyl(x-.428,6.634,1.173,.049,.051,ink)
box(x,6.496,1.689,.71,.73,.116,metal,.024)
group('台面空气炸锅')
x=-.682
box(x,6.497,1.153,.407,.414,.426,'32383b',.095)
box(x,6.282,1.101,.358,.058,.208,'161c20',.028)
box(x,6.226,1.1,.044,.086,.154,gold,.02)
rod((x,6.291,1.274),(x,6.261,1.274),.051,gold,32)
for i in [-1,1]:box(x+i*.1,6.282,1.27,.04,.014,.012,lamp)
for i in range(3):
    x=-1.51+i*.151
    cyl(x,6.483,1.055,.062,.23,white)
    cyl(x,6.483,1.19,.066,.043,oak)
exec((src/'kitchen.py').read_text(encoding='utf8'))
def chair(x,y,a,c):
    def local(i,j,z):return (x+i*cos(a)-j*sin(a),y+i*sin(a)+j*cos(a),z)
    for i in [-1,1]:
        for j in [-1,1]:rod(local(.24*i,.221*j,0),local(.168*i,.15*j,.45),.023,wood,9,.032)
    box(x,y,.46,.557,.525,.116,c,.056,a)
    for i in [-1,1]:rod(local(i*.198,-.19,.46),local(i*.22,-.226,.825),.022,wood)
    box(*local(0,-.228,.812),.55,.111,.254,c,.05,a,-.085)
group('两人早午餐')
x=-2.59;y=1.33
cyl(x,y,.358,.315,.71,wood,48,1,.219)
cyl(x,y,.744,.727,.072,oak,64)
for s in [-1,1]:
    chair(x+.966*s,y,pi*s/2,cream)
    cyl(x+.43*s,y,.789,.21,.014,sage,36)
    lathe(x+.43*s,y,.799,[(.093,0),(.154,.023),(.153,.032),(.118,.026)],white,32)
    ring(x+.323*s,y+.292,.786,.104,.005,gold)
    for a in [-1,1]:box(x+.448*s,y+.169*a,.806,.188,.012,.01,gold)
bouquet(x,y,.782,.212)
pendant(x,y,2.18,.402)
pot(-4.31,-.86,0,1.91)
group('玄关换鞋凳')
box(3.27,5.796,.229,2.66,.521,.46,oak,.023)
box(3.27,5.796,.502,2.64,.493,.125,sage,.052)
for i in range(15):box(2.06+i*.17,6.124,1.97,.07,.12,3.94,wood)
pot(3.912,4.515,0,1.46)
group('客厅  /  软装','05   起居室  /  壁炉')
box(2.68,.171,.019,3.92,2.855,.032,'Fd0b594',.016)
for i in range(6):
    for k in [-1,1]:box(2.68,.171+k*(1.32-i*.045),.036,3.78,.012,.004,white)
box(1.437,.274,.219,1.05,2.775,.31,cream,.134)
box(1.028,.274,.528,.264,2.712,.726,cream,.129)
for i in [-1,0,1]:
    box(1.579,.274+i*.812,.411,.906,.79,.246,cream,.108)
    box(1.225,.274+i*.812,.703,.789,.28,.605,cream,.138,pi/2,-.141)
for i in [-1,1]:
    box(1.472,.274+i*1.31,.462,1.123,.206,.526,cream,.101)
    box(1.542,.274+i*.86,.758,.493,.228,.472,rust if i>0 else sage,.11,pi/2+i*.21,-.26)
box(2.277,-.578,.242,.837,.85,.477,cream,.131)
for x,y,r,h in [(3.04,.451,.578,.414),(3.552,-.104,.362,.297)]:
    cyl(x,y,h*.5,r*.61,h-.046,wood,48)
    cyl(x,y,h,r,.057,oak if h>.4 else white,60)
book(3,.515,.444,green,.351,.19);book(3,.515,.48,rust,.26,.29)
mug(3.333,.333,.444);mug(2.788,.203,.444,'9b503d')
bouquet(3.54,-.101,.326,.187)
group('壁炉、电视与收藏架')
slats(4.86,-.22,1.836,2.938,3.66,wood,.081,True)
box(4.779,-.22,1.657,.141,2.302,1.326,ink,.048)
box(4.704,-.22,1.657,.014,2.256,1.272,'192b36')
box(4.567,-.22,.327,.622,2.931,.597,'b0a087',.031)
box(4.241,-.22,.346,.047,1.84,.356,ink)
group("FIRE_火焰")
for i in range(65):
    t=R(.025,.147);ball(4.211,-1.061+i*.026,.199+t,.016,.026,t,pick(['Lffac3a','Efa5322','Le96923']),8)
group("壁炉配饰")
for y in [-1.356,.916]:vase(4.581,y,.628,.367,wall)
pot(4.31,1.467,0,1.328)
group('落地阅读灯')
cyl(.973,2.044,.046,.222,.085,metal)
rod((.973,2.044,.069),(.973,2.044,1.725),.021,gold)
cyl(.973,2.044,1.681,.291,.382,'Effd498',36,1,.211)

exec((src/'studio.py').read_text(encoding='utf8'))
exec((src/'leisure.py').read_text(encoding='utf8'))
exec((src/'library.py').read_text(encoding='utf8'))
lib_seed=random.getstate()
random.seed(771)
library()
random.setstate(lib_seed)
exec((src/'suite.py').read_text(encoding='utf8'))
bedroom()
exec((src/'living.py').read_text(encoding='utf8'))
exec((src/'onsen.py').read_text(encoding='utf8'))
spa_random=random.getstate()
random.seed(420)
onsen()
random.setstate(spa_random)
for j in range(42):pick([0,1,2])
group('池畔  /  红枫与花境','10   园景细节')
x=-9.23;y=-9.46
cyl(x,y,.149,1.148,.413,wall,56)
cyl(x,y,.361,1.054,.02,dark,56)
line([(x,y,.36),(x-.23,y,1.09),(x+.06,y+.02,2.03),(x+.11,y,2.69)],.084,dark)
for i in range(15):
    a=2.4*i;l=R(.51,1.42);t=3.42-l*.9+R(-.22,.28)
    tx=x+l*cos(a);ty=y+l*sin(a)
    u=t-.99
    rod((x-.23+.29*(u-1.09)/.94,y,u),(tx,ty,t),.048,dark,7,.013)
    for k in range(14):
        ball(tx+R(-.48,.48),ty+R(-.43,.43),t+R(-.18,.24),R(.18,.44),.329,.174,pick(['ad3f1c','d96129','cc4a19','f69436','f1812b']),8,flat=True)
for i in range(40):
    a=tau*i/40
    ball(x+.82*cos(a),y+.83*sin(a),.442,.236,.221,R(.097,.328),pick(['608048','4b6c40','9da949']),8,flat=True)
for s in [-1,1]:
    for u,v in [(6.74,-11.52),(4.21,-5.79),(10.355,-7.27)]:
        u*=s
        for k in [0,.34]:
            h=.58-.69*k
            box(u+k,v,h*.5-.052,.186,.186,h,lamp)
            for a in [-1,1]:
                box(u+k,v,h*.5-.052+a*h*.5,.229,.229,.034,metal)
                for b in [-1,1]:box(u+k+a*.098,v+b*.098,h*.5-.052,.019,.019,h,metal)
    group('叠合移门  /  拉手')
    glasswall(1.826*s,-1.719,1.21,3.25,n=1)
    box(1.289*s,-1.641,1.056,.034,.052,.454,gold)
    for i in range(2 if s==1 else 0):box(0,-1.781+.076*i,.006,2.44,.015,.012,metal)
    group('主跨立柱')
    for yy in [-1.705,2.98,8.46]:
        box(s*4.896,yy,1.962,.184,.207,3.924,wood)
group('洗烘一体机  /  西廊柜内')
# Front is behind the two cabinet leaves.
box(-9.479,2.065,.496,.564,.596,.948,white)
rod((-9.199,2.065,.465),(-9.18,2.065,.465),.245,metal,36)
studio();shades()
exec((src/'brunch.py').read_text(encoding='utf8'))
brunch()
group('END')
# Keep the original RNG consumption above so rooms built after the lounge are stable.
for name in ['客厅  /  软装','壁炉、电视与收藏架','FIRE_火焰','壁炉配饰','落地阅读灯']:
    bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
exec((src/'afterglow.py').read_text(encoding='utf8'))
for name,pos,color,energy in [('壁炉跳光',(4.07,-.16,.37),(1,.29,.06),52),('沙发阅读',(1.49,1.28,1.22),(1,.62,.26),13)]:
    l=bpy.data.lights.new(name,'POINT');l.energy=energy;l.color=color;l.shadow_soft_size=.38
    o=bpy.data.objects.new(name,l);o.location=pos;sc.collection.objects.link(o)
def light(name,p,energy,size,color=(1,.79,.57)):
    data=bpy.data.lights.new(name,'AREA');data.energy=energy;data.shape='DISK';data.size=size;data.color=color
    obj=bpy.data.objects.new(name,data);sc.collection.objects.link(obj);obj.location=p
for x,y,z in [(-11,6,2.94),(-11,-2,2.94),(-2,6,3.61),(2,1,3.617),(-7,5,2.92),(7,5,2.895),(7,-2,2.924),(-7,-2,2.94)]:
    light('室内漫射光',(x,y,z),355 if x>-5 or y>0 else 108,3.24)
for x,y,z,f in [(7.2,7.22,2.78,110),(11,6.2,2.86,170),(5.95,5.51,2.7,90),(11,10,2.9,96)]:light('汤浴暖光',(x,y,z),f,1.47)
sun=bpy.data.lights.new('午后','SUN');sun.energy=2.7;sun.angle=.16
so=bpy.data.objects.new('午后',sun);sc.collection.objects.link(so);so.rotation_euler=(.72,-.51,-.24)
sc.world=bpy.data.worlds.new('晴空');sc.world.color=(.42,.53,.67)
camera=bpy.data.cameras.new('Villa');cam=bpy.data.objects.new('Poolside',camera);sc.collection.objects.link(cam)
sc.camera=cam;cam.location=(6,-23,6.4);cam.rotation_euler=(Vector((0,-2,1.3))-cam.location).to_track_quat('-Z','Y').to_euler()
camera.lens=31;camera.clip_end=400
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100;sc.render.fps=30
sc.render.engine='CYCLES';sc.cycles.samples=32;sc.cycles.use_denoising=True
for ar in bpy.context.screen.areas:
    if ar.type=='VIEW_3D':
        ar.spaces.active.region_3d.view_perspective='CAMERA'
        ar.spaces.active.shading.color_type='MATERIAL'
        ar.spaces.active.overlay.show_overlays=False
sys.path.insert(0,str(src))
from timeline import author
author(sc,cam)
from motion import bake
bake(sc)
from bind_book import bind
bind(sc)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'base-study.blend'),compress=True)

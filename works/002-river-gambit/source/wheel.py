"""铁骑破阵 · Forged wheel relief. Add a pair of chariots to the saved scene."""
from pathlib import Path
from math import pi,tau,sin,cos,hypot,sqrt
import bpy, runpy
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
lib=runpy.run_path(str(root/'source'/'thunder.py'))
Relief,Mesh,metal,base=[lib[k] for k in ('Relief','Mesh','metal','base')]
gold,pale,rim,edge,bronze,cast,patina,flute,pearl=[lib[k] for k in
    ('gold','pale','rim','edge','bronze','cast','patina','flute','pearl')]
m=bpy.data.materials
Y=4.60
silk=metal('战旗 · 朱砂',(.78,.023,.009),.36,.32)
cyan=metal('战旗 · 孔雀青',(.009,.265,.264),.39,.32)
steel=metal('长戈 · 霜刃',(.71,.80,.79),.73,.245)
axle=metal('车舆 · 玄铜',(.048,.028,.019),.64,.34)
ochre=metal('车舆 · 金铜',(.681,.295,.068),.695,.32)
jade=metal('车舆 · 碧铜',(.039,.161,.158),.64,.32)
def rotate(a,x,y):
    return (x*cos(a)-y*sin(a),x*sin(a)+y*cos(a))

class Wheel(Relief):
    def part(self,name):
        obj=self.finish('破阵 · '+name,self.parent)
        obj['wheel']=True
        r=[hypot(x,y) for x,y,z in self.verts]
        print('破阵',name,round(min(r),4),round(max(r),4))
        return obj

def spokes(p,red):
    # The lacquer field becomes the hub. The shoulder, tyre and shoes
    # are concentric, so the annulus reads as one continuous casting.
    inset=patina if red else flute
    enamel=ochre if red else jade
    jewel=m['点翠 | 松石' if red else '点红 | 石榴']
    g=Wheel(p)
    def lathe(profile):
        n=192
        start=len(g.verts)
        for i,(r,h,mat) in enumerate(profile):
            k=len(g.verts)
            for j in range(n):
                g.verts.append(g.xyz(*rotate(j*tau/n,r,0),h))
            prev=k-n if i else start+n*(len(profile)-1)
            for j in range(n):
                t=(j+1)%n
                g.face((prev+j,k+j,k+t,prev+t),mat)
    # A deep inner and outer flange sandwich the tyre. The darker rim
    # is split into twelve shoes, each secured by a domed fastener.
    lathe([(659,-3,edge),(659,20,edge),(662,27,gold),(668,35,rim),
           (677,37,gold),(683,31,cast),(727,31,inset),(732,36,rim),
           (740,34,gold),(745,25,bronze),(745,-3,edge)])
    lathe([(466,-3,edge),(466,17,bronze),(471,31,gold),(477,35,pale),
           (486,35,gold),(490,30,bronze),(509,30,inset),(514,33,rim),
           (521,27,gold),(523,15,cast),(523,-3,edge)])
    def beadwire(r,z,w,mat):
        g.loop([rotate(j*tau/192,r,0) for j in range(192)],w,z,mat,8)
    beadwire(735,35,3.5,pale)
    beadwire(679,34,3.8,rim)
    beadwire(494,30,2.8,rim)
    beadwire(510,30,3.2,gold)
    for i in range(12):
        a=i*tau/12
        # A recessed lozenge on the middle of each shoe, a raised strap at each joint.
        def patch(xy,z,mat,b=3):
            start=len(g.verts)
            g.plate(xy,z,mat,cast,b,7,base=25,straight=True)
            g.verts[start:]=[(*rotate(a+y/.706,x,0),h) for x,y,h in g.verts[start:]]
        patch([(685,-117),(695,-144),(716,-144),(726,-117),(726,117),
               (716,144),(695,144),(685,117)],36,enamel,4)
        for side in (-1,1):
            g.stroke([rotate(a+side*v/706,706,0) for v in [35,80,119,134]],
                     [1,4,4,.5],37,3,rim)
        x,y=rotate(a,706,0)
        patch([(706,-43),(727,0),(706,43),(685,0)],41,inset)
        g.dot(x,y,44,14,8,rim,16)
        g.dot(x,y,50,8,5,pale,16)
        a+=pi/12
        patch([(675,-12),(682,-19),(730,-19),(738,-12),(738,12),
               (730,19),(682,19),(675,12)],40,cast,4)
        g.stroke([rotate(a,u,0) for u in (677,688,725,736)],5,[37,45,45,37],4,gold,10)
    g.part('铸铜轮辋与毂圈')
    g=Wheel(p)
    for i in range(12):
        a=i*pi/6
        key=i%3==0
        w=1.18 if key else 1
        def pt(u,v):return rotate(a,u,v*w)
        def plate(points,h,mat,b=4):
            g.plate([pt(x,y) for x,y in points],h,mat,cast,b,7,straight=True)
        def stripe(points,mat,light):
            g.blade([(*pt(x,y),d*w,z) for x,y,d,z in points],mat,light,cast)
        # Each forged spoke has shoulders on both ends, a raised spine
        # and a pair of dark channels running the length of the web.
        profile=[(498,58,36),(513,69,42),(529,65,45),(545,49,48),
                 (565,48,49),(617,46,47),(637,45,48),(651,57,46),
                 (666,63,42),(677,62,36)]
        shape=[(-1,-2),(-1,20),(-.96,28),(-.83,34),(-.77,34),(-.64,30),
               (-.49,32),(-.37,37),(-.08,40),(.08,40),(.37,37),(.49,32),
               (.64,30),(.77,34),(.83,34),(.96,28),(1,20),(1,-2)]
        skin=[edge,cast,gold,rim,bronze,inset,cast,gold,pale,gold,
              cast,inset,bronze,rim,gold,cast,edge,edge]
        n=len(shape)
        for row,(u,width,z) in enumerate(profile):
            start=len(g.verts)
            for v,h in shape:
                g.verts.append(g.xyz(*pt(u,v*width),h*z/40 if h>0 else h))
            if row==0:g.face(tuple(range(start,start+n)),cast)
            else:
                for j in range(n):
                    k=(j+1)%n
                    g.face((start-n+j,start+j,start+k,start-n+k),skin[j])
        g.face(tuple(reversed(range(start,start+n))),cast)
        for u,v in [(516,68),(531,61),(651,56),(664,64)]:
            g.stroke([pt(u,v*f) for f in (-1,-.74,0,.74,1)],5.6,
                     [30,43,49,43,30],5.4,rim if u in (516,664) else cast,10)
        if key:
            plate([(513,-41),(550,-55),(595,-55),(627,-39),(673,0),
                   (627,39),(595,55),(550,55),(513,41),(535,0)],52,inset,7)
            stripe([(602,0,26,59),(631,0,29,67),(677,0,.3,50)],gold,pearl)
            for k in (-1,1):
                stripe([(514,k*43,.3,48),(555,k*52,7,61),(600,k*52,6,60),
                        (635,k*33,5,56),(674,0,.3,49)],rim,pale)
                stripe([(515,0,.2,52),(538,k*17,9,64),(553,k*27,.3,56)],gold,pale)
            x,y=pt(582,0)
            g.dot(x,y,55,50,17,cast,28)
            g.ring(x,y,43,6,66,rim)
            g.ring(x,y,33,6,69,axle)
            g.dot(x,y,70,29,18,jewel,28)
            for j in range(4):
                t=a+pi/4+j*pi/2
                g.dot(x+37*cos(t),y+37*sin(t),71,5,5,pale,12)
        else:
            stripe([(540,0,.2,48),(572,0,16,54),(618,0,9,53),(644,0,.2,48)],enamel,rim)
            g.dot(*pt(561,0),53,11,6,rim,12)
    o=g.part('十二辐与四向宝钉')
    o['轮辐数']=12
    o['正向宝钉']=4

def clasp(g,point,t):
    # The banding sits proud of the shaft at every spoke crossing.
    g.flat([point(t-19,-35),point(t+19,-35),point(t+19,35),point(t-19,35)],58,cast)
    for dt in (-12,0,12):
        g.stroke([point(t+dt,v) for v in (-33,-20,0,20,33)],6.5,
                 [57,81,98,81,57],6,rim if dt else bronze,12)
    for v in (-31,31):g.dot(*point(t,v),61,8,7,gold)

def shaft(g,point,foot,end,bindings):
    g.stroke([point(foot),point(end)],20,73,19,patina,16)
    for v,w,z,mat in [(-11,5,87,bronze),(0,8,90,gold),(10,3,88,pale)]:
        g.stroke([point(foot,v),point(end,v)],w,z,4,mat)
    for u in bindings:
        g.stroke([point(u,v) for v in (-21,-16,0,16,21)],5.2,[73,87,95,87,73],5.2,rim,12)
    g.dot(*point(foot-5),73,22,19,cast,20)
    g.dot(*point(foot-6),91,11,7,rim,14)

def standard(p,red):
    g=Wheel(p)
    cloth=silk if red else cyan
    dark=patina if red else flute
    def pos(t,v=0):return (-585+.384*t-.923*v,105+.923*t+.384*v)
    shaft(g,pos,24,508,[29,47,292,309,331,476,492])
    clasp(g,pos,201)
    g.blade([(*pos(491),18,92),(*pos(518),33,104),(*pos(573),.3,79)],gold,pearl)
    # A height field lifts the near fold and turns the far hem away.
    def fold(x,y):
        return 99+17*sin((x+380)*.029+(y-531)*.012)+6*cos(.064*(y-.55*x))
    outline=[(-394,559),(-298,573),(-288,627),(-214,660),
             (-151,687),(-119,663),(-72,681),
             (-108,654),(-166,649),(-175,620),
             (-132,632),(-109,596),(-91,601),
             (-189,561),(-218,540),(-273,492),
             (-331,440),(-380,428),(-447,432),
             (-435,465),(-410,522),(-394,559)]
    g.plate(outline,fold,cloth,dark,8,4.5,base=44)
    def seam(path,w,mat,depth=3):
        pts=base['smooth'](path,28)
        g.stroke(pts,w,[fold(x,y)+2 for x,y in pts],depth,mat,10)
    seam(outline[:7],[6,6,4,.5],rim,5)
    seam(outline[6:13],[.3,3,4,2,.3],gold)
    seam(outline[12:19],[.4,5,6,7],rim,5)
    seam([(-402,543),(-306,555),(-254,636),(-204,636)],[3,2,2,.1],pale)
    seam([(-425,450),(-302,438),(-283,534),(-180,565)],[3,3,2,.1],gold)
    # Gilt cloud-hook device, stitched down on both folds.
    seam([(-388,497),(-310,493),(-330,602),(-242,591),
          (-279,587),(-289,534),(-331,519)],[.4,5,7,4,.4],rim,4)
    seam([(-350,487),(-270,512),(-271,575),(-212,590),
          (-252,567),(-228,559),(-267,541)],[.3,4,6,4,.5],gold)
    seam([(-316,537),(-330,540),(-341,522),(-324,518),
          (-306,514),(-286,535),(-308,554)],[1,4,3,.3],pale)
    # Two tails grow out of one knot, following the same wind direction.
    g.blade([(-460,408,8,93),(-391,391,19,93),(-326,413,18,89),
             (-259,466,14,82),(-146,516,.3,70)],cloth,rim,dark)
    g.blade([(-456,402,4,97),(-395,369,9,88),(-333,379,8,82),
             (-282,415,.1,65)],gold,pale,dark)
    g.dot(-459,409,95,18,10,bronze)
    g.dot(-459,409,103,10,6,rim)
    g.part('迎风战旗')

def halberd(p,red):
    g=Wheel(p)
    cloth=silk if red else cyan
    low=patina if red else flute
    def pt(u,v=0):return rotate(-pi/4,548+v,u)
    def blade(knots,mat,light=pale,side=bronze):
        g.blade([(*pt(u,v),w,z) for u,v,w,z in knots],mat,light,side)
    shaft(g,pt,-321,224,[-316,-300,-272,-253,87,104,119,192,211])
    clasp(g,pt,-150)
    clasp(g,pt,151)
    # The lance has broad satin planes and narrow polished cutting edges.
    blue=metal('长戈 · 青钢',(.146,.236,.282),.69,.29)
    section=[(199,19,98),(225,43,105),(243,48,111),(274,38,114),
             (310,22,108),(350,1,89)]
    for k in (-1,1):
        blade([(u,k*.5*w,.52*w,h) for u,w,h in section],steel,pearl,blue)
        blade([(u,k*.86*w,.138*w,h-3) for u,w,h in section],pearl,pearl,steel)
        blade([(u,k*.21*w,.22*w,h+2) for u,w,h in section],blue,steel,cast)
    blade([(206,0,13,114),(245,0,10,122),(310,0,4,116),(350,0,.1,90)],gold,pearl)
    # The transverse blade tapers in an inward arc towards the hub.
    blade([(158,94,12,77),(190,72,25,94),(179,41,34,98),(174,0,35,102),
           (181,-60,34,106),(208,-87,18,103),(244,-109,.3,81)],gold,pearl,low)
    blade([(191,-30,7,111),(197,-65,13,115),(215,-85,9,109),
           (243,-108,.3,80)],steel,pearl,blue)
    blade([(163,89,.3,88),(189,71,10,103),(179,34,3,108)],low,rim)
    g.dot(*pt(175),106,33,15,cast,24)
    g.ring(*pt(175),26,6,119,rim)
    g.dot(*pt(175),122,18,8,low,20)
    g.dot(*pt(175),130,9,6,gold,16)
    # Splayed horsehair tassel, with independent raised strands.
    for i,path in enumerate([
        [(139,20,8,96),(80,57,22,90),(16,50,16,82),(-63,49,11,79),(-145,83,.3,62)],
        [(140,24,10,99),(95,79,23,95),(33,90,21,88),(-79,89,15,81),(-203,123,.3,68)],
        [(141,35,7,90),(104,105,17,84),(47,130,15,73),(-49,142,12,72),(-137,154,.3,60)]]):
        blade(path,cloth,gold,low)
        blade([(u,v+3,.15*w,h+2) for u,v,w,h in path],rim,pale,cloth)
    for u,v,h in [(134,33,100),(124,48,102)]:
        g.stroke([pt(u-18,v-11),pt(u,v),pt(u+18,v+11)],5,[h-8,h,h-8],5,gold)
    g.part('长戈与飞缨')

def armor(p,red):
    # Cylindrical lamellar armour with a folded lower edge.
    g=Wheel(p)
    metalface=patina if red else flute
    def project(x,y,z,a):
        theta=a+x/806
        return ((806+z)*cos(theta)*.001,(806+z)*sin(theta)*.001,(233+y)*.001)
    for j in range(24):
        a=j*tau/24
        plate=Wheel(p)
        plate.flat([(-97,72),(97,72),(97,-29),(65,-59),(0,-81),(-65,-59),(-97,-29)],5,metalface,4)
        plate.stroke([(-95,66),(-95,-27),(-63,-55),(0,-77),(63,-55),(95,-27),(95,66)],5,6,4,gold)
        # Alternating lames. The broad gilded ribs align with the spokes,
        # the intermediate plates carry two shorter sweeping flutes.
        main=j%2==0
        accent=ochre if red else jade
        if main:
            plate.flat([(-72,69),(72,69),(63,26),(0,-59),(-63,26)],8,accent,4)
            plate.stroke([(-69,66),(-62,26),(0,-58),(62,26),(69,66)],4,8,3,cast)
        else:
            plate.stroke([(-81,67),(-43,56),(0,23),(43,56),(81,67)],5,7,3,bronze)
        plate.blade([(0,68,4,11),(0,19,32 if main else 19,14),(0,-63,.4,10)],gold if main else cast,pale,edge,.18)
        plate.dot(0,24,10,19 if main else 14,4,axle,16)
        plate.dot(0,24,13,12 if main else 8,2,rim,16)
        for k in [-1,1]:
            if main:
                plate.blade([(k*58,50,.2,9),(k*45,13,7,12),(k*21,-25,.1,10)],cast,rim,edge,.35)
            else:
                plate.blade([(k*77,47,1,8),(k*63,9,11,12),(k*34,-28,6,11),
                             (k*10,-49,.2,8)],bronze,rim,edge,.3)
        start=len(g.verts)
        g.verts.extend(project(x*1000,y*1000,z*1000-488,a) for x,y,z in plate.verts)
        for f,idx in zip(plate.faces,plate.ids):
            g.face(tuple(start+t for t in f),plate.mats[idx])
    o=g.finish('腰纹 · 车甲',p)
    o['主甲片']=12
    o['副甲片']=12

def update():
    bpy.ops.object.select_all(action='DESELECT')
    for red in (True,False):
        tag=('朱' if red else '墨')+' · 车 | 铁骑破阵'
        p=next((o for o in s.objects if o.get('wheel_study') and ('朱' in o.name)==red),None)
        if p:
            # Retain all hand-adjusted type, blanks, origins, and other pieces.
            for child in list(p.children):
                if child.get('wheel') or child.name.startswith('腰纹 · 车甲'):
                    bpy.data.objects.remove(child,do_unlink=True)
            letter=next(o for o in p.children if o.name.startswith('新魏'))
        else:
            c=bpy.data.collections.new(tag)
            s.collection.children.link(c)
            p=bpy.data.objects.new(tag,None)
            c.objects.link(p)
            p.location=(0 if red else 1.84,Y,0)
            p.empty_display_type='CIRCLE'
            p.empty_display_size=.82
            p['wheel_study']=True
            p['纹样']='铁骑破阵'
            p['直径_mm']=32.8
            source=next(o for o in s.objects if o.get('horse_study') and ('朱' in o.name)==red)
            for o in source.children:
                if o.name.startswith(('漆胎','字心','马纹座')):
                    q=o.copy()
                    q.data=o.data.copy()
                    q.name=q.name.replace('马纹座','车纹座')
                    c.objects.link(q)
                    q.parent=p
            if red:
                base['letter'](p,red,'车')
                letter=next(o for o in p.children if o.name.startswith('新魏'))
            else:
                q=letter.copy()
                c.objects.link(q)
                q.parent=p
        spokes(p,red)
        standard(p,red)
        halberd(p,red)
        armor(p,red)
    def camera(prefix,name,target,offset,lens):
        cam=next((o for o in s.objects if o.type=='CAMERA' and o.name.startswith(prefix)),None)
        if cam is None:
            cam=bpy.data.objects.new(prefix+' · '+name,bpy.data.cameras.new(name))
            s.camera.users_collection[0].objects.link(cam)
        cam.location=Vector(target)+Vector(offset)
        cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
        cam.data.lens=lens
        return cam
    s.camera=camera('19','铁骑破阵',(.92,Y,.29),(.45,-4.82,9.2),90)
    camera('20','朱车正面',(0,Y,.31),(0,-.35,5.96),111)
    camera('21','车甲',(.92,Y,.29),(.38,-9.5,3.8),90)
    camera('22','朱车旗面',(-.324,Y+.436,.536),(-.32,-1.8,4.28),122)
    camera('23','墨车戈刃',(2.243,Y-.37,.524),(1.24,-1.91,4.12),134)
    s.render.resolution_x,s.render.resolution_y=1680,1024
    bpy.context.view_layer.objects.active=None
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)

if __name__=='__main__':update()


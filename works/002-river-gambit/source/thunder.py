"""重炮镇关 · Polished bas-relief, run on the saved River Gambit scene."""
from pathlib import Path
import bpy,runpy
from math import pi,tau,sin,cos,hypot
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
base=runpy.run_path(str(root/'source'/'steeds.py'))
Medallion,Mesh,sweep,metal=[base[k] for k in ('Medallion','Mesh','sweep','metal')]
m=bpy.data.materials
gold,pale,edge,bronze,pearl=[base[k] for k in ('gold','pale','edge','bronze','pearl')]
gun=metal('火炮 · 古铜',(.44,.181,.052),.7,.29)
iron=metal('火炮 · 青铜',(.061,.194,.18),.66,.28)
ash=metal('铁丸 · 玄银',(.058,.075,.099),.68,.265)
Y=-6.44

class Relief(Medallion):
    def finish_part(self,name):
        o=self.finish(name,self.parent)
        o['thunder']=True
        r=[hypot(x,y) for x,y,z in self.verts]
        print(name,round(min(r),4),round(max(r),4))
    def flat(self,pts,h,mat,b=4):
        self.plate(pts,h,mat,edge,b,8,straight=True)
    def loop(self,points,w,z,mat,sides=12):
        # Weld the ends and use cyclic tangents, including at the first link.
        start=len(self.verts)
        for i,(x,y) in enumerate(points):
            x0,y0=points[i-1]
            x1,y1=points[(i+1)%len(points)]
            f=w/hypot(x1-x0,y1-y0)
            for j in range(sides):
                a=tau*j/sides
                self.verts.append(self.xyz(x+f*(y1-y0)*cos(a),y+f*(x0-x1)*cos(a),z+w*sin(a)))
        self.join(start,len(points),sides,True,mat)
    def ring(self,x,y,r,w,z,mat):
        self.loop([(x+r*cos(i*tau/64),y+r*sin(i*tau/64)) for i in range(64)],w,z,mat)

# Patina separates the recessed castings from the burnished edges.
patina=metal('镇关 · 乌铜',(.143,.059,.024),.66,.39)
cast=metal('镇关 · 棕金',(.408,.174,.048),.72,.38)
rim=metal('镇关 · 亮金',(1,.596,.192),.76,.245)
flute=metal('镇关 · 铜绿',(.024,.085,.087),.66,.33)
inset=metal('镇关 · 铁心',(.021,.018,.019),.43,.52)
def cannon(p,red):
    g=Relief(p)
    alloy=metal('镇关 · 烧古金',(.53,.249,.084),.67,.365) if red else metal('镇关 · 沉青铜',(.076,.208,.182),.66,.36)
    low=patina if red else flute
    bore=metal('炮膛 · 深墨',(.003,.0025,.002),.02,.92)
    # The far wheel is partially masked by the tall cast cheek.
    frame=metal('镇关 · 铸铁',(.045,.033,.026),.53,.405) if red else metal('镇关 · 墨铁',(.021,.047,.054),.55,.4)
    x,y=-128,437
    g.dot(x,y,12,79,21,frame,32)
    for i in range(8):
        a=i*tau/8
        g.stroke([(x,y),(x+64*cos(a),y+64*sin(a))],7,29,6,cast)
    g.ring(x,y,72,9,31,cast)
    g.ring(x,y,80,3,31,gold)
    g.flat([(-563,311),(-555,391),(-445,416),(-389,514),(-187,522),
            (-162,476),(-15,465),(-26,401),(-233,364),(-365,305),
            (-449,321),(-521,276)],45,frame,9)
    g.stroke([(-548,320),(-516,293),(-450,335),(-365,318),(-230,375),(-36,412)],6,45,5,cast)
    g.flat([(-430,369),(-396,457),(-301,473),(-199,480),(-201,396),(-324,343)],76,low,9)
    g.stroke([(-414,422),(-397,446),(-247,459),(-207,445),(-207,396)],7,79,6,gold)
    for x,y in [(-529,350),(-194,411),(-54,427)]:
        g.dot(x,y,49,14,8,cast)
        g.dot(x,y,55,7,6,gold)
    g.wire([(-523,320),(-437,434),(-458,327),(-493,352)],[2,8,6,3],50,5,gold)
    g.wire([(-190,394),(-134,387),(-148,448),(-116,425),
            (-91,402),(-83,436),(-70,423)],[3,7,4,8,4],49,5,gold)
    # Raised forward saddle, masked by the underside of the tube.
    g.flat([(-222,509),(-159,599),(155,641),(210,558),(134,492),
            (-48,472),(-121,455)],67,low,7)
    g.finish_part('镇关 · 披甲炮床')
    g=Relief(p)
    # Straight projected barrel rising above the carriage. The last rings
    # turn back into the muzzle so that the lip casts a shadow inside.
    def station(u,r,a):
        x=u-.826*r*sin(a)-.13*r*cos(a)
        y=552+.143*u-.00010*u*u+.99*r*cos(a)-.112*r*sin(a)
        z=92+.099*u+r*(.362*sin(a)+.021*cos(a))
        return (x,y,z)
    n=96
    def turn(profile,cap=False):
        for i,(u,r,mat) in enumerate(profile):
            start=len(g.verts)
            for j in range(n):
                g.verts.append(g.xyz(*station(u,r,j*tau/n)))
            if i:
                for j in range(n):
                    k=(j+1)%n
                    g.face((start-n+j,start-n+k,start+k,start+j),mat)
            elif cap:g.face(tuple(reversed(range(start,start+n))),mat)
        if cap:g.face(tuple(range(start,start+n)),mat)
    turn([(-427,13,edge),(-419,39,rim),(-400,43,bronze),(-381,36,patina),
          (-372,85,cast),(-355,102,alloy),(-322,107,alloy),(-285,109,alloy),
          (-146,108,alloy),(-34,108,alloy),(66,110,alloy),(102,114,alloy),
          (117,119,cast),(122,122,alloy),(183,124,alloy),(191,128,cast),
          (196,133,gold),(208,134,rim),(213,132,pale),(215,128,gold),
          (215,124,cast),(214,121,low),(214,105,low),(217,103,cast),
          (218,100,rim),(218,97,pale),(216,94,cast),(210,91,ash),
          (199,88,ash),(186,87,inset),(125,84,bore),(96,51,bore)],True)
    for u,r,w in [(-348,118,13),(-291,115,6),(-138,116,9),
                  (-117,113,4),(106,122,6),(125,127,5),(185,129,5)]:
        turn([(u-w-4,r-16,low),(u-w,r-3,bronze),(u-w+2,r,rim),
              (u+w-2,r,gold),(u+w,r-3,cast),(u+w+4,r-16,edge)])
    for j in range(12):
        a=tau*j/12
        g.dot(*station(215,113,a),4.3,3.1,cast,12)
    g.finish_part('镇关 · 厚壁铜炮')
    g=Relief(p)
    # Each thunder hook wraps onto the narrow frieze by the mouth.
    def chase(points,width,mat):
        pts=[]
        for (u,a),(v,b) in zip(points,points[1:]):
            for i in range(6):
                f=i/6
                t=u+(v-u)*f
                pts.append(g.xyz(*station(t,122.8+(t-122)*.033,a+f*(b-a))))
        u,a=points[-1]
        pts.append(g.xyz(*station(u,122.8+(u-122)*.033,a)))
        g.line(pts,width*.001,mat,s=8,depth=.86)
    for j in range(7):
        a=.04+j*.444
        chase([(134,a),(175,a),(175,a+.38),(134,a+.38),(134,a+.12),
               (161,a+.12),(161,a+.26),(149,a+.26)],3.4,rim)
    # Two cast lifting handles and a low foliate cartouche.
    for x,y,z in [(-261,599,96),(-54,640,118)]:
        g.wire([(x-50,y-14),(x-34,y+49),(x+20,y+48),(x+50,y)],
               [11,15,12,17,11],[z-5,z,z+9],12,low,18)
        g.wire([(x-48,y-8),(x-25,y+46),(x+20,y+43),(x+45,y+2)],
               [3,6,4],z+11,6,rim,18)
        for k in [-1,1]:
            g.dot(x+44*k,y+6*k,z,18,16,cast)
            g.dot(x+44*k,y+6*k,z+14,9,7,gold)
    for k in [-1,1]:
        x,y=-96,530
        g.blade([(x+k*7,y,9,136),(x+k*34,y+k*6,12,139),(x+k*75,y+k*13,1,130)],cast,rim,low)
        for side in [-1,1]:
            g.blade([(x+19*k,y,5,137),(x+34*k,y+side*18+5*k,6,138),
                     (x+57*k,y+side*18+9*k,.1,130)],gold,rim,low)
    g.dot(-96,530,135,30,10,low,24)
    g.ring(-96,530,23,5,144,rim)
    g.dot(-96,530,146,15,8,low,20)
    g.dot(-96,530,153,8,6,m['点翠 | 松石' if red else '点红 | 石榴'],18)
    g.finish_part('镇关 · 雷纹与提耳')
    g=Relief(p)
    # The face of the near wheel sits above the breech. A solid turned
    # backing carries the spokes all the way out to the raised iron tyre.
    x,y=-342,365
    g.lathe([(.114,.487,frame),(.129,.513,frame),(.133,.575,frame),
             (.132,.594,low),(.126,.598,low),(.116,.598,frame),(.111,.593,frame)],72)
    g.verts=[(u+x*.001,v+y*.001,z) for u,v,z in g.verts]
    for i in range(10):
        a=i*tau/10
        g.stroke([(x,y),(x+110*cos(a),y+110*sin(a))],[19,13,15],112,14,cast)
        g.stroke([(x+32*cos(a),y+32*sin(a)),(x+99*cos(a),y+99*sin(a))],4,126,4,gold)
        g.dot(x+118*cos(a),y+118*sin(a),130,6,5,rim,12)
    for r,w,z,mat in [(116,18,112,low),(131,6,119,gold),(100,6,122,rim)]:
        g.ring(x,y,r,w,z,mat)
    g.dot(x,y,121,53,22,edge,24)
    g.ring(x,y,45,6,138,gold)
    g.dot(x,y,140,35,18,frame,24)
    g.dot(x,y,154,19,9,cast,16)
    g.dot(x,y,162,10,6,rim,12)
    g.finish_part('镇关 · 护轴辐轮')

def gatehouses(p,red):
    # The chain disappears behind the battlements and returns through
    # a vaulted passage. Only the arch moulding and coping catch gold.
    g=Relief(p)
    low=patina if red else flute
    stone=metal('关墙 · 铁褐',(.245,.106,.045),.51,.42) if red else metal('关墙 · 青黛',(.042,.116,.126),.49,.405)
    seam=metal('关墙 · 暗缝',(.062,.028,.014),.41,.48) if red else metal('关墙 · 玄缝',(.012,.029,.032),.39,.48)
    for direction in (-1,1):
        x=direction*602
        def block(outline,z,mat,b=4):
            g.plate([(x+u,v) for u,v in outline],z,mat,seam,b,6,straight=True)
        def bar(u,v,w,h,z,mat,b=3):
            block([(u-w,v-h),(u+w,v-h),(u+w,v+h),(u-w,v+h)],z,mat,b)
        def line(u,v,t,w,z,mat):
            g.stroke([(x+u,v),(x+t,w)],2,z,1.7,mat)
        def arch(r):
            return [(-r,-139)]+[(r*cos(pi-i*pi/24),-75+r*sin(pi-i*pi/24)) for i in range(25)]+[(r,-139)]
        first=len(g.verts)
        # Battered retaining wall with inset brick courses and a tiled watchtower.
        block([(-96,-138),(-71,42),(71,42),(96,-138)]+list(reversed(arch(38))),54,stone,6)
        for i,y in enumerate([-114,-85,-56,-27,2]):
            extent=88-i*4
            for k in (-1,1):
                line(k*[54,54,50,23,0][i],y,k*extent,y,54,seam)
                if i in (0,2):line(k*65,y,k*65,y+29,54,seam)
                if i==3:line(k*44,y,k*44,y+29,54,seam)
            if i==4:line(0,y,0,y+24,54,seam)
        for k in (-1,1):
            block([(k*77,-138),(k*99,-138),(k*74,38),(k*61,38)],58,stone,3)
            bar(k*73,-134,28,8,62,cast)
            line(k*92,-124,k*71,31,59,cast)
        # Voussoirs form an actual opening around the emerging link.
        g.stroke([(x+u,v) for u,v in arch(46)],9,56,7,cast,12)
        g.stroke([(x+u,v) for u,v in arch(39)],3,61,3,gold,10)
        block([(-10,-35),(-14,-12),(14,-12),(10,-35)],67,bronze)
        bar(0,36,86,9,60,cast)
        bar(0,46,87,3,63,gold,2)
        bar(0,74,68,29,46,stone)
        for k in (-1,0,1):
            bar(k*42,69,11,16,48,seam,2)
            bar(k*42,69,2,16,50,cast,1)
        for k in [-1,1]:
            bar(k*61,70,5,23,51,cast,2)
        block([(-96,105),(-58,121),(-40,139),(40,139),(58,121),(96,105),
               (60,88),(-60,88)],56,low,4)
        for k in (-1,1):
            for j in range(5):
                g.stroke([(x+k*j*10,134),(x+k*j*14,101),(x+k*j*17,91+j*3)],
                         3,56,3,stone)
            g.wire([(x,90),(x+k*47,90),(x+k*88,90),(x+k*104,118)],
                   [5,6,6,1],60,5,cast)
            g.wire([(x,138),(x+k*32,138),(x+k*44,135),(x+k*55,150)],
                   [4,5,4,1],60,4,gold)
        # The top of the loop is captured behind the arch.
        link=[(x+24*sin(tau*i/40),-80+67*cos(tau*i/40)) for i in range(40)]
        g.loop(link,8,26,bronze)
        g.verts[first:]=[(.001*x+(u-.001*x)*.885,v*.89,.488+(w-.488)*.89) for u,v,w in g.verts[first:]]
    g.finish_part('镇关 · 锁链穿关楼')

def anchors(p,red):
    g=Relief(p)
    alloy=gun if red else iron
    # Interlocked bronze chain with alternating edge-on links.
    for side in (-1,1):
        def pos(a,r):return (side*r*cos(a),r*sin(a))
        for j in range(4):
            a=-.41-.176*j
            corners=[pos(a+u,r) for u,r in [(.112,502),(.112,707),(-.048,723),(-.132,615),(-.048,490)]]
            g.flat(corners,15+j*3,patina if red else flute,6)
            g.stroke(corners[1:],5,18+j*3,5,edge)
            for r in (522,690):
                g.dot(*pos(a,r),24+j*3,8,6,gold,10)
        for a0,a1,N in [(-.246,-1.14,10),(.231,.509 if side<0 else .881,4 if side<0 else 9)]:
            for i in range(N):
                t=i/(N-1)
                a=a0+(a1-a0)*t
                arc=abs(a1-a0)*600/(N-1)
                path=[pos(a+.81*arc*cos(tau*j/32)/600,602+(30 if i%2==0 else 11)*sin(tau*j/32)) for j in range(32)]
                height=41 if i%2==0 else 47
                if a0>0 and i==0:height=27
                g.loop(path,8,height,cast if not i%2 else bronze)
                if i%2:g.loop(path,2,54,gold,8)
        for a in [-1.14,.509 if side<0 else .881]:
            q=pos(a,602)
            g.dot(*q,21,36,23,edge,24)
            g.dot(*q,40,27,13,cast,24)
            g.dot(*q,52,15,8,alloy,20)
    g.finish_part('镇关 · 连环与甲片')

def arsenal(p):
    g=Relief(p)
    for x,y,r in [(-148,-601,63),(0,-610,83),(148,-601,63)]:
        g.dot(x,y,12,r+9,25,edge,32)
        g.ring(x,y,r+3,5,24,gold)
        g.dot(x,y,21,r,50,ash,32)
        g.blade([(x-r*.83,y,.3,45),(x-r*.53,y+r*.55,4,56),(x,y+r*.82,.2,47)],pale,pearl)
    for k in (-1,1):
        g.wire([(k*252,-616),(k*172,-723),(k*65,-681),(0,-719)],[.5,9,8,4],14,9,gold,18)
        g.wire([(k*227,-497),(k*147,-543),(k*95,-472),(0,-495)],[.2,6,5,2],12,7,gold,18)
    g.finish_part('镇关 · 铁丸座')

def band(p):
    g=Mesh()
    # Continuous square thunder meander.
    for i in range(12):
        a=i*tau/12
        def fret(knots,mat,w):
            path=[(*knots[0],w)]
            for (x,y),(u,v) in zip(knots,knots[1:]):
                path.extend([(x+(u-x)*t,y+(v-y)*t,w) for t in (1/3,2/3,1)])
            sweep(g,a,path,mat,4)
        fret([(-210,-66),(-191,-66),(-191,65),(-36,65),(-36,-23),(-141,-23),
              (-141,21),(-79,21)],gold,9)
        fret([(-190,-66),(0,-66),(0,67)],pale,7)
        fret([(0,67),(190,67),(190,-65),(35,-65),(35,23),(140,23),
              (140,-21),(78,-21)],gold,9)
        fret([(210,67),(190,67)],pale,7)
    g.finish('腰纹 · 方雷',p)

def update():
    bpy.ops.object.select_all(action='DESELECT')
    for p in [o for o in s.objects if o.get('cannon_study')]:
        c=p.users_collection[0]
        for child in list(p.children):bpy.data.objects.remove(child,do_unlink=True)
        bpy.data.objects.remove(p,do_unlink=True)
        if not c.objects:bpy.data.collections.remove(c)
    for red in (True,False):
        tag=('朱' if red else '墨')+' · 炮 | 重炮镇关'
        c=bpy.data.collections.new(tag)
        s.collection.children.link(c)
        p=bpy.data.objects.new(tag,None)
        c.objects.link(p)
        p.location=(0 if red else 1.84,Y,0)
        p.empty_display_type='CIRCLE'
        p.empty_display_size=.82
        p['cannon_study']=True
        p['纹样']='重炮镇关'
        p['直径_mm']=32.8
        source=next(o for o in s.objects if o.get('horse_study') and ('朱' in o.name)==red)
        for o in source.children:
            if o.name.startswith(('漆胎','字心','马纹座')):
                q=o.copy()
                q.data=o.data.copy()
                q.name=q.name.replace('马纹座','炮纹座')
                c.objects.link(q)
                q.parent=p
        if red:
            base['letter'](p,red,'炮')
            letter=next(o for o in p.children if o.name.startswith('新魏'))
        else:
            q=letter.copy()
            c.objects.link(q)
            q.parent=p
        cannon(p,red)
        gatehouses(p,red)
        anchors(p,red)
        arsenal(p)
        band(p)
    def camera(prefix,name,target,offset,lens):
        cam=next((o for o in s.objects if o.type=='CAMERA' and o.name.startswith(prefix)),None)
        if cam is None:
            cam=bpy.data.objects.new(prefix+' · '+name,bpy.data.cameras.new(name))
            s.camera.users_collection[0].objects.link(cam)
        cam.location=Vector(target)+Vector(offset)
        cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
        cam.data.lens=lens
        return cam
    s.camera=camera('14','重炮镇关',(.92,Y,.29),(.45,-4.82,9.2),90)
    camera('15','朱炮正面',(0,Y,.31),(0,-.35,5.96),111)
    camera('18','穿关锁链',(.598,Y,.50),(.12,-.75,3.05),194)
    camera('17','墨炮铜铸细节',(1.793,Y+.459,.543),(.73,-2.16,4.18),119)
    camera('16','方雷腰纹',(.92,Y,.29),(.38,-9.5,3.8),90)
    s.render.resolution_x,s.render.resolution_y=1680,1024
    bpy.context.view_layer.objects.active=None
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)

if __name__=='__main__':update()



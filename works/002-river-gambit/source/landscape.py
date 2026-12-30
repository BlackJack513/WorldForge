"""江山如画. Two independent cloisonne reliefs sharing a river horizon."""
from math import sin,cos,pi,tau,hypot,sqrt,exp
import runpy,bpy
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
lib=runpy.run_path(str(root/'source'/'thunder.py'))
Relief,Mesh,metal,base,sweep=[lib[k] for k in ('Relief','Mesh','metal','base','sweep')]
smooth=base['smooth']
gold,pale,edge,bronze,pearl,rim,patina,jet=[lib[k] if k in lib else base[k] for k in
     ('gold','pale','edge','bronze','pearl','rim','patina','jet')]
X,Y=3.76,-4.60
SPAN=1.68
m=bpy.data.materials
def hue(name,rgb,k=.42,r=.33):return metal('山河 · '+name,rgb,k,r)
lapis=hue('石青',(.022,.102,.176),.37,.415)
ink=hue('松烟',(.009,.048,.063),.35)
malachite=hue('石绿',(.018,.243,.213),.38,.41)
jade=hue('玉髓',(.091,.475,.337))
aqua=hue('碧水',(.009,.258,.327),.28,.365)
foam=hue('天光',(.43,.886,.746),.29)
scarlet=hue('朱砂',(.854,.041,.009),.36)
cinnabar=hue('绛红',(.322,.012,.004))
parch=hue('绢金',(.962,.596,.226),.55)
moon=hue('月白',(.875,.835,.647),.46)
gray=hue('银灰',(.471,.53,.525),.54)
shadow=hue('灰青',(.13,.228,.26),.51)
def polar(a,r):return (r*cos(a),r*sin(a))
def mix(a,b,f):return tuple(x+(y-x)*f for x,y in zip(a,b))
class Art(Relief):
    def save(self,name):
        o=self.finish('山河 · '+name,self.parent)
        o['panorama']=name
        rr=[hypot(x,y) for x,y,z in self.verts]
        print('山河',name, round(min(rr),4),round(max(rr),4))
        return o
    def curve(self,pts,z,mat,b=5,side=edge,step=6):
        self.plate(pts,z,mat,side,b,step)
    def line(self,pts,w,z,mat=gold):
        self.stroke(pts,w,z,min(5,w) if isinstance(w,(float,int)) else 3,mat)
    def wash(self,pts,w,z,mat=gold):
        self.line(smooth(pts,15),w,z,mat)
    def fog(self,x,y,r,z):
        for k in (0,1):
            v=y-k*14
            w=r*(1-.26*k)
            self.wash([(x-w,v-5),(x-.22*w,v+21),(x+w*.24,v-13),(x+w,v+4)],
                      [.2,4.5-1.4*k,2,.1],z,pale if not k else gold)
    def peak(self,points,base_line,z,mat,shine):
        # Raised ridges and fluted washes of mineral colour. Vertices ascend
        # left-to-right along the skyline, then return along the river bank.
        top=[]
        for i,q in enumerate(points[:-1]):
            b=points[i+1]
            for j in range(7):
                t=j/7
                x,y=mix(q,b,t)
                top.append((x+sin(t*pi)*min(6,(b[0]-q[0])*.19)*sin(i*3+5*t),y+4*sin(pi*t)))
        top.append(points[-1])
        # Each buttress has its own fold. Keep chased strokes inside the
        # silhouette; a crossing over water should never hang off the cliff.
        peaks=[]
        for i,(x,y) in enumerate(points[1:-1],1):
            l,r=points[i-1],points[i+1]
            if y>max(l[1],r[1]):
                peaks.append((x,y,min(155,max(58,y-min(l[1],r[1]))),min(48,(r[0]-l[0])*.31)))
        outline=top+base_line
        def center(x,y,d):return x+.22*d+4*sin(.068*d+.013*x)+2.5*sin(.177*d-.03*y)
        def height(u,v):
            h=z+1.5*cos(.043*u+.024*v)+.84*sin(.112*u-.035*v)
            for x,y,length,w in peaks:
                if abs(u-x)>120 or abs(v-y)>220:continue
                d=y-v
                dx=u-center(x,y,d)
                h+=11*exp(-((d-54)/100)**2)*(exp(-(dx/(w*.63))**2)+.42*exp(-((dx+31)/12)**2))
            return h
        self.plate(outline,height,mat,ink,6,6,straight=True)
        self.stroke(top,[.3,3.6,3,4,.3],[height(x,y)-.3 for x,y in top],3.2,gold)
        def inside(x,y):
            crossings=0
            for (u,v),(a,b) in zip(outline,outline[1:]+outline[:1]):
                if (y>v)==(y>b):continue
                xx=u+(a-u)*(y-v)/(b-v)
                if abs(xx-x)<4:return False
                crossings+=xx>x
            return crossings%2
        for i,(x,y,length,w) in enumerate(peaks):
            for j in range(-2,3):
                knots=[]
                for k in range(18):
                    t=k/17
                    d=7+abs(j)*11+t*length*(1-.14*abs(j))
                    u=center(x,y,d)+j*(.38*w+5*t)
                    v=y-d
                    if not inside(u,v) or not 480<hypot(u,v)<727:
                        if knots:break
                        continue
                    knots.append((u,v,(6.7-abs(j)*1.8)*sin(t*pi)**.65+.1,height(u,v)+2))
                if len(knots)>3:
                    for k in (0,-1):knots[k]=(*knots[k][:2],.17,knots[k][3]-1)
                    self.blade(knots,shine if j<=0 else mat,
                               parch if j==-1 else (jade if j!=1 else ink),mat,.5)

def palace(g,x,y,w,z,n,temple=False):
    # Bracketed eaves; the spire is above the roof, never over the letter.
    wood=cinnabar if temple else patina
    g.line([(x-w*.78,y),(x+w*.78,y)],5,z,rim)
    for j in range(n):
        a=w*(1-.19*j)
        t=y+(.48 if temple else .55)*a
        g.flat([(x-a*.57,y),(x+a*.57,y),(x+a*.57,t),(x-a*.57,t)],z,wood,3)
        for i in range(-2,3):
            u=x+i*.27*a
            g.line([(u,y+1),(u,t)],3.8,z+4,gold)
        roof=[(x-a,t+.24*a),(x-.43*a,t+.26*a),(x,t+.49*a),(x+.43*a,t+.26*a),
              (x+a,t+.24*a),(x+.64*a,t-.007*a),(x,t-.068*a),(x-.64*a,t-.007*a)]
        g.flat(roof,z+5,parch if temple else ink,3)
        for k in (-1,1):
            g.wash([(x,t-.073*a),(x+k*.54*a,t-.073*a),(x+k*.87*a,t),(x+k*a,t+.29*a)],
                   [5,5,4,1],z+10,gold if temple else pale)
            for i in (1,2,3):
                g.line([(x+k*a*.109*i,t+a*(.414-.04*i)),(x+k*a*.189*i,t+1)],1.9,z+10,bronze if temple else gold)
            g.line([(x,t+.46*a),(x+k*.38*a,t+.27*a),(x+k*.868*a,t+.246*a)],2.5,z+11,gold)
        if not temple:
            for k in (-1,1):
                g.line([(x+k*.8*a,t+.092*a),(x+k*.8*a,t-11)],1.6,z+9,rim)
                g.dot(x+k*.8*a,t-13,z+10,4,4,scarlet)
            for i in range(-4,5):
                u=x+i*.122*a
                g.dot(u,t-.048*a,z+11,3,3,pale,10)
        y=t+.34*a
    g.line([(x,y+1),(x,y+22)],3,z+11,rim)
    g.dot(x,y+23,z+11,6,6,scarlet if temple else pale)

def pine(g,x,y,f,z,sign=1):
    def p(a,b):return x+sign*f*a,y+b*f
    g.blade([(*p(a,b),w*f,z+6) for a,b,w in [(0,0,16),(22,43,10),(-5,91,8),(18,145,6),(28,181,.4)]],bronze,rim,patina)
    for a,b,u,v,w in [(8,50,-53,77,42),(-1,82,68,107,53),(9,116,-56,144,55),(14,139,28,181,62)]:
        g.blade([(*p(a,b),8*f,z+8),(*p((a+u)/2,v-18),6*f,z+8),(*p(u,v),.2,z+7)],gold,pale)
        pts=[p(u+w*dx,v+w*dy) for dx,dy in [(-1,-.12),(-.92,.24),(-.7,.31),(-.5,.26),
              (-.43,.62),(.09,.71),(.22,.4),(.52,.59),(.72,.33),(.7,.21),(.95,.28),(1,.04),(1,-.11),
              (.38,-.21),(-.3,-.19),(-1,-.12)]]
        g.curve(pts,z+11,malachite,3)
        g.wash(pts[:13],[.1,3,2,3,.1],z+12,rim)
        for k in (-.51,-.16,.22,.54):
            for j in [-1,0,1]:
                g.blade([(*p(u+w*k,v-w*.09),.15,z+11),
                         (*p(u+w*(k+.06+.056*j),v+w*.105),1.9,z+15),
                         (*p(u+w*(k+.10+.106*j),v+w*(.22-.055*abs(j))),.1,z+11)],jade,rim,ink)

def mountains(p,red):
    g=Art(p)
    # A pair of river cliffs face one another across the board gap.
    for k in (-1,1):
        # Offset one silhouette to avoid mirror repetition.
        d=1 if (k<0)==red else 0
        def flank(profile,base_line,z,mat,c):
            top=[(k*x,y) for x,y in profile]
            lower=[(k*x,y) for x,y in base_line]
            if k<0:top.reverse();lower.reverse()
            g.peak(top,lower,z,mat,c)
        flank([(420,241),(465,302),(504,410-64*d),(535,292),(570,354+58*d),
               (604,228),(632,287-19*d),(676,95),(723,30)],
              [(708,-41),(531,-64),(482,58),(465,168)],12,lapis,malachite)
        flank([(475,75),(501,162),(530,129),(566,290-d*42),(602,122),(635,174),
               (667,81),(699,95),(728,17)],[(709,-95),(528,-109),(484,-36)],23,malachite,jade)
        g.fog(k*596,178+d*32,83,33)
        g.fog(k*627,65,84,37)
        if k==(-1 if red else 1):
            g.wash([(k*561,127),(k*571,95),(k*536,20),(k*553,-27)],[2,8,4,10],35,foam)
            g.wash([(k*570,126),(k*582,76),(k*546,12),(k*562,-23)],[1,4,2,1],36,aqua)
        if k==(-1 if red else 1):
            flank([(475,-111),(502,12),(547,-18),(593,67),(635,-45),(688,5),(715,-124)],
                  [(671,-216),(646,-247),(618,-236),(605,-263),(550,-278),
                   (523,-314),(492,-279),(469,-224)],32,ink,malachite)
            pine(g,k*610,-182,1.13,40,-k)
            g.fog(k*572,-221,83,50)
            g.wash([(k*501,-276),(k*549,-243),(k*583,-286),(k*654,-229)],
                   [.2,4,3,.2],42,jade)
            g.wash([(k*533,-293),(k*564,-264),(k*594,-300),(k*629,-263)],
                   [.1,3,2,.1],41,parch)
    if red:
        # Arcing panorama; gold scroll rollers sit at the ends of the silk.
        g.peak([(-458,326),(-398,486),(-334,552),(-298,492),(-243,646),(-194,569),
                (-154,616),(-93,567),(-42,709),(16,650),(43,668),(92,560),
                (160,627),(207,509),(263,580),(325,482),(374,544),(433,342)],
               [(334,359),(215,446),(0,489),(-193,449),(-364,324)],13,lapis,malachite)
        g.peak([(-409,342),(-356,486),(-299,439),(-249,561),(-218,512),(-165,579),
                (-105,537),(-69,579),(4,493),(56,594),(104,555),(134,620),(210,494),
                (254,529),(290,446),(354,485),(395,344)],
               [(313,383),(194,449),(0,484),(-178,451),(-300,392)],27,malachite,jade)
        g.dot(-158,664,14,45,10,scarlet,36)
        g.wash([(-194,675),(-190,703),(-138,717),(-119,667)],[.3,4,2,.1],20,parch)
        g.ring(-158,664,45,3,21,rim)
        g.fog(-223,627,94,30)
        g.fog(87,523,99,39)
        g.fog(-262,473,108,39)
        for x,y,w in [(222,627,24),(277,614,19),(306,580,15)]:
            for k in (-1,1):
                g.wash([(x,y),(x+.31*k*w,y+.52*w),(x+.45*k*w,y+.63*w),(x+k*w,y+.52*w)],[3,3,.1],27,pale)
        palace(g,-66,487,88,47,2)
        pine(g,226,439,.85,49,1)
        pine(g,-311,373,.7,42,-1)
        for k in (-1,1):
            def pos(t,v=0):return (k*(558+.69*t+.725*v),236+.725*t-.69*v)
            g.wash([(0,482),(k*201,471),(k*431,361),pos(-94)],[6,11,13,23],45,parch)
            g.wash([(0,474),(k*217,461),(k*438,342),pos(-101)],[2,3,5,6],54,rim)
            # Continuous silk return tucked under each gilded roller.
            g.curve([(k*324,381),(k*410,324),(k*483,332),pos(75),
                     pos(20),pos(-50),pos(-94),(k*445,260),(k*392,292),(k*324,381)],
                    lambda x,y:42+5*cos(.044*x+.065*y),parch,6)
            g.wash([pos(-56),(k*474,274),(k*425,290),(k*385,320)],[4,3,2,.2],48,bronze)
            g.wash([pos(-28),(k*479,288),(k*420,302),(k*390,325)],[2,3,1,.2],49,gold)
            g.dot(*pos(-22,-44),50,11,6,scarlet,12)
            g.wash([(k*340,349),(k*421,305),(k*517,293),pos(60)],
                   [7,12,12,18],42,parch)
            g.wash([(k*349,354),(k*423,306),(k*520,300),pos(60)],
                   [2,4,4,4],52,gold)
            g.stroke([pos(-125),pos(115)],12,47,13,bronze)
            g.stroke([pos(-92),pos(86)],24,55,17,bronze,16)
            g.stroke([pos(-59),pos(53)],19,60,14,rim,16)
            for u in (-75,-64,61,73):g.stroke([pos(u,-21),pos(u,0),pos(u,21)],3,[64,74,64],3,bronze)
            g.stroke([pos(-89,8),pos(81,8)],3,71,3,pale)
            for u in (-118,-96,87,109):
                g.stroke([pos(u,-18),pos(u),pos(u,18)],5,[55,72,55],4,gold)
    else:
        g.peak([(-432,391),(-344,510),(-271,484),(-196,563),(-141,537),
                (-26,598),(88,544),(185,624),(198,563),(273,630),(345,509),(388,541),(466,292)],
               [(344,360),(181,451),(0,478),(-207,421),(-362,353)],11,lapis,malachite)
        pine(g,406,341,.57,32,-1)
        g.fog(331,487,78,21)
        g.fog(405,371,71,27)
        g.fog(474,323,59,27)
    g.save('锦绣山河卷' if red else '镇岳远岫')

def river(p,red):
    g=Art(p)
    sign=1 if red else -1
    # Both reaches terminate with the same centre, width and horizontal
    # tangent. They run over each individual shoulder and stop there.
    controls=[(-527,-355,8),(-350,-626,71),(-177,-638,90),(12,-609,106),
              (285,-566,105),(388,-459,72),(478,-338,63),
              (578,-200,62),(518,-98,91),(621,-51,80),
              (698,-16,73),(732,-10,64),(812,-10,64)]
    path=smooth(controls,32)
    def station(i,f):
        x,y,w=path[i]
        a,b,_=path[max(0,i-1)]
        c,d,_=path[min(len(path)-1,i+1)]
        u,v=c-a,d-b
        q=f*w/hypot(u,v)
        x,y=x-v*q,y+u*q
        r=hypot(x,y)
        shore=max(0,min(1,(y+290)/155))
        h=23-7*f*f+2*sin(.037*x+.024*y)+shore*22
        if x>694:
            h=45-6*f*f-max(0,r-694)*.32-max(0,r-750)*.89-max(0,r-786)*.86
        return (sign*x,y,h)
    for i in range(len(path)):
        start=len(g.verts)
        cross=[(f,0) for f in (-1,-.90,-.72,-.5,-.22,.08,.3,.6,.82,.94,1)]+[(1,-36),(-1,-36)]
        for f,off in cross:
            x,y,z=station(i,f)
            g.verts.append(g.xyz(x,y,z+off))
        n=len(cross)
        if not i:g.face(tuple(range(start,start+n))[::-sign],edge)
        else:
            for j in range(n):
                k=(j+1)%n
                mat=[gold,lapis,malachite,aqua,aqua,aqua,aqua,malachite,lapis,gold,edge,edge,edge][j]
                g.face((start-n+j,start+j,start+k,start-n+k)[::sign],mat)
    g.face(tuple(range(start,start+n))[::sign],edge)
    def ripple(i0,i1,a,b,amp,w,mat,phase=0):
        xyz=[]
        for i in range(i0,i1+1):
            t=(i-i0)/(i1-i0)
            u=a*(1-t)+b*t+sin(t*pi)*amp*sin(2*pi*t+phase)
            xyz.append(station(i,u))
        g.line([q[:2] for q in xyz],w,[q[2]+1 for q in xyz],mat)
    for f in (-.93,.94):
        ripple(0,128,f,f,0,[.4,4,4,3,3],gold)
    for j,(i0,i1,a,b,amp) in enumerate([
        (3,31,-.74,-.4,.17),(13,39,.62,.46,.22),(29,58,.4,.68,.28),
        (28,48,-.38,-.28,.23),(43,64,-.55,-.52,.2),(49,73,.37,.53,.18),
        (57,76,-.13,.04,.21),(67,90,-.57,-.69,.17),(72,94,.62,.42,.15),
        (84,104,-.08,.24,.24),(92,112,-.65,-.49,.26),(96,126,.64,.46,.19),
        (104,128,-.36,-.08,.2),(115,128,-.56,-.68,.12)]):
        ripple(i0,i1,a,b,amp,[.2,3.4,2,.3],foam if j%3 else pale,j*.83)
    # A narrow blue undertow winds between two fine glints. Both ends
    # settle into the same horizontal profile at the break in the gold rim.
    for i0,i1,a,b,phase in [(36,71,-.15,-.36,.4),(66,96,.24,.03,1.6),(96,128,.12,.15,.3)]:
        amp=.21 if red else -.19
        ripple(i0,i1,a,b,amp,[.15,7,5,3 if i1==128 else .15],lapis,phase)
        ripple(i0,i1,a+.14,b+.14,amp,[.1,2.3,1.6,.3],foam,phase)
    for i in (68,76,86,100,112,120):
        x,y,z=station(i,.65 if i%3 else -.59)
        g.dot(x,y,z+1,3.6,2.9,foam,10)
    # A bright crest curls against the flow. Mirror the banks without
    # repeating the exact same wave on the other side of the strait.
    dx=0 if red else 25
    def curl(u,v):
        return sign*(u+dx),v+dx*.38
    g.wash([curl(536,-155),curl(586,-112),curl(600,-38),curl(643,-30),
            curl(683,-20),curl(688,-68),curl(655,-66),
            curl(637,-65),curl(642,-42),curl(653,-48)],
           [.1,4,6,5,3,.3],49,pale)
    g.wash([curl(587,-129),curl(614,-111),curl(602,-84),curl(642,-63)],
           [.2,4,3,.3],47,foam)
    for u,v,r in [(614,-34,5),(605,-44,3),(628,-22,4)]:
        g.dot(*curl(u,v),47,r,r,pearl,12)
    # Raised rocks frame the foreground and gilded curling waves.
    for k in [-1,1]:
        def bank(pts,back,h,mat):
            top=[(k*x,y) for x,y in pts]
            foot=[(k*x,y) for x,y in back]
            if k<0:top.reverse();foot.reverse()
            g.peak(top,foot,h,mat,malachite)
        if k==-sign:
            bank([(207,-544),(309,-391),(353,-453),(424,-283),(472,-351),
                  (500,-172),(544,-213),(617,-102),(681,-240)],
                 [(609,-362),(504,-467),(297,-596)],23,ink)
            bank([(120,-626),(241,-549),(279,-573),(365,-467),(397,-498),
                  (482,-369),(515,-392),(567,-326),(606,-364)],
                 [(474,-536),(266,-655)],30,lapis)
            g.fog(k*390,-492,62,39)
            g.fog(k*515,-339,65,40)
        else:
            bank([(413,-506),(501,-391),(543,-412),(582,-288),(609,-321),
                  (636,-210),(660,-247),(681,-158),(711,-180)],[(661,-310),(592,-397),(483,-509)],27,ink)
            g.fog(k*555,-372,52,34)
    def wave(x,y,w,z):
        def pt(u,v):return (sign*(x+w*u),y+w*v)
        curve=[pt(-1,-.44),pt(-.32,-.56),pt(.1,1.12),pt(.68,.61),
               pt(.99,.3),pt(.72,-.16),pt(.35,.09),
               pt(.14,.3),pt(.5,.61),pt(.57,.28)]
        g.wash(curve,[1,w*.115,w*.113,5,.3],z,gold)
        g.wash([pt(-.63,-.57),pt(.1,-.52),pt(-.03,.4),pt(.58,.5)],[.3,4,4,.2],z+1,foam)
        g.wash([pt(-.43,-.65),pt(.2,-.65),pt(.3,-.17),pt(.51,-.22)],[.2,4,3,.2],z,pale)
    for x,y,w in [(276,-554,76),(391,-494,55),(551 if red else 527,-194 if red else -246,53),(-270,-564,60)]:
        wave(x,y,w,44)
    for x,y,w in [(-106,-669,96),(72,-682,99),(18,-639,168),(-28,-705,62)]:
        g.fog(x,y,w,32)
    if red:
        # Canopied river skiff, a seated boatman and one long scull.
        g.curve([(-185,-559),(-110,-598),(56,-598),(139,-552),
                 (117,-633),(-151,-648),(-185,-559)],51,bronze,7)
        g.wash([(-185,-558),(-109,-598),(55,-599),(140,-551)],[1,7,6,1],54,pale)
        g.wash([(-163,-590),(-100,-623),(60,-620),(125,-580)],[.5,4,4,.5],54,gold)
        g.curve([(-111,-581),(-112,-481),(-40,-492),(-21,-510),
                 (12,-510),(38,-538),(36,-582),(-8,-591),(-69,-587),(-111,-581)],45,parch,5)
        for x in (-111,-63,-16):
            g.wash([(x,-578),(x,-487),(x+65,-486),(x+66,-582)],[4,5,4],49,bronze)
        g.curve([(-38,-583),(-38,-503),(32,-506),(32,-582),
                 (20,-588),(-19,-587),(-38,-583)],54,ink,4)
        g.wash([(-39,-580),(-39,-505),(32,-506),(32,-580)],5,56,gold)
        # Woven awning, tied battens and the glow under the canopy.
        for x in range(-101,-41,10):
            g.wash([(x,-579),(x-1,-551),(x+3,-530),(x+14,-515)],[1,1.7,.4],46,bronze)
        for y in (-570,-551,-534):
            g.wash([(-102+(y+570)*.23,y),(-77,y+3),(-55,y+2),(-38,y-1)],1.25,47,gold)
        g.curve([(-25,-582),(-22,-531),(15,-530),(21,-582),
                 (10,-586),(-11,-588),(-25,-582)],55,cinnabar,3)
        for x in (-13,-3,7):
            g.line([(x,-580),(x,-551)],1.65,57,parch)
        g.line([(-20,-564),(14,-564)],1.5,57,gold)
        g.blade([(53,-581,14,57),(62,-550,17,59),(64,-525,6,55)],ink,bronze)
        g.dot(66,-525,60,10,8,gold)
        g.blade([(42,-520,.2,63),(65,-513,9,64),(91,-521,.3,62)],gold,pale)
        g.line([(57,-541),(181,-623)],3,64,pale)
        g.line([(110,-553),(105,-491)],2.6,44,gold)
        g.line([(98,-507),(113,-507)],2.4,49,gold)
        g.line([(105,-509),(105,-522)],1.7,49,scarlet)
        g.dot(106,-494,49,13,10,scarlet,20)
        g.dot(103,-491,58,4,2,parch,12)
        g.blade([(147,-601,1,64),(178,-621,6,64),(192,-629,.4,59)],gold,pale)
        for x,y,w in [(188,-628,44),(99,-644,27),(103,-655,17)]:
            g.wash([(x-w,y),(x-w*.32,y-4),(x+w*.66,y+5),(x+w,y)],[.2,2.8,2,.1],37,foam if w>40 else parch)
        g.wash([(-143,-592),(-65,-614),(39,-609),(105,-592)],[.1,2.4,2,.1],53,cinnabar)
    else:
        # Lotus bowl and two tapering leaves on the eastern reach.
        for k in [-1,1]:
            g.blade([(k*52,-622,3,43),(k*161,-625,24,53),(k*245,-592,1,44)],jade,gold)
            g.blade([(k*51,-618,3,45),(k*123,-582,27,56),(k*178,-521,.3,50)],parch,pale)
            g.blade([(k*17,-621,10,48),(k*73,-566,39,70),(k*109,-491,.2,43)],moon,rim)
        g.blade([(0,-634,10,56),(0,-560,50,85),(0,-478,.4,42)],pearl,gold,bronze,.57)
        for k in [-1,1]:
            g.blade([(0,-634,4,68),(k*49,-606,21,83),(k*94,-562,.3,68)],parch,pearl)
            g.blade([(k*69,-629,1,57),(k*151,-625,3,56),(k*223,-603,.2,52)],parch,foam)
            g.blade([(k*38,-600,.3,68),(k*73,-567,3,72),(k*104,-508,.1,53)],gold,pale)
            g.blade([(k*104,-594,.2,58),(k*130,-575,2.8,58),(k*167,-534,.1,53)],gold,pale)
            g.blade([(k*4,-627,2,80),(k*29,-600,11,87),(k*40,-569,.1,80)],moon,pale)
            g.blade([(k*43,-635,.3,54),(k*97,-651,11,50),(k*161,-654,.2,40)],malachite,jade)
        g.blade([(0,-601,1,79),(0,-558,3.2,87),(0,-491,.3,50)],gold,pale)
        g.ring(0,-623,15,3,84,gold)
        g.dot(0,-623,84,13,10,scarlet)
        g.dot(-3,-620,93,3,2,parch,12)
    o=g.save('一江两岸')
    o['水口']=[sign*.812,-.010,.418]

def markers(p,red):
    g=Art(p)
    gem=m['点翠 | 松石' if red else '点红 | 石榴']
    for j in range(4):
        a=(1+2*j)*pi/4
        x,y=polar(a,672)
        def shape(w,h):
            return [(x-w,y),(x,y+h),(x+w,y),(x,y-h)]
        g.flat(shape(56,60),50,bronze,6)
        g.flat(shape(44,48),58,ink,4)
        g.line(shape(45,49)+[(x-45,y)],4,59,rim)
        for k in [-1,1]:
            g.blade([(x,y+34*k,1,63),(x+13*k,y,13,77),(x,y-34*k,1,64)],gem,gem,edge,.68)
        g.dot(x,y,75,5,4,pearl,12)
    g.save('田字四隅')['玉饰']=4
def elephant(p):
    g=Art(p)
    bump=base['bump']
    # Ruyi cloud soles connect the gait to the supporting ring.
    for x,y,w,dy in [(-164,383,112,18),(154,376,124,-30)]:
        def u(a,b):return (x+a*w,y+b+dy*a)
        g.wash([u(-1.18,-2),u(-.88,15),u(-.84,-13),u(-.41,0),
                u(.02,6),u(.14,-22),u(.63,-10),u(1.06,1),u(1.13,25),u(.84,18)],
               [.3,8,6,9,6,.3],37,gold)
        g.wash([u(-1.15,1),u(-.68,44),u(-.42,5),u(-.76,2),
                u(-.95,-2),u(-.94,18),u(-.78,14)],[.1,6,6,3,.2],40,pale)
        g.wash([u(-.59,-18),u(-.22,1),u(.27,-40),u(.81,-13)],[.1,3,4,.1],33,parch)
    # Far legs in cooler silver with turned feet and shadows at the knees.
    for x,y,dx in [(-63,389,19),(93,390,-16)]:
        g.curve([(x-41,485),(x-36,463),(x-27+dx,y+38),(x-37,y+18),
                 (x-55,y-4),(x-25,y-9),(x+18,y-2),
                 (x+36,y+5),(x+21+dx,y+51),(x+48,477),
                 (x+19,515),(x-5,508),(x-41,485)],
                lambda a,b:31+16*bump(a,b,x,427,25,45),gray,10,shadow,4)
        g.wash([(x-36,y+13),(x-20,y+7),(x+6,y+8),(x+26,y+14)],4,45,rim)
    g.wash([(180,577),(300,569),(244,424),(314,395)],[11,7,6,3],41,gray)
    g.blade([(301,405,4,48),(317,395,13,49),(350,388,.1,33)],bronze,rim)
    def mass(x,y):
        return 40+40*bump(x,y,10,517,165,91)+40*bump(x,y,167,502,63,88)+43*bump(x,y,-155,494,61,83)+19*bump(x,y,-176,413,34,58)+18*bump(x,y,203,399,37,53)
    g.curve([(-216,510),(-208,582),(-119,613),(-14,599),
             (72,613),(199,611),(231,529),
             (249,486),(224,452),(227,421),
             (227,389),(251,369),(236,354),
             (220,343),(176,345),(159,355),
             (151,368),(173,375),(155,405),
             (145,422),(121,425),(116,445),
             (61,418),(-32,413),(-105,455),
             (-116,431),(-148,426),(-159,401),
             (-159,378),(-222,375),(-236,388),
             (-244,406),(-215,409),(-210,444),
             (-207,478),(-223,487),(-216,510)],mass,moon,16,shadow,3.8)
    for x,y in [(-196,390),(197,355)]:
        for j in range(3):
            g.dot(x-21+16*j,y+6,51,7.3,4,parch,16)
        for h in (19,30):
            g.wash([(x-29,y+h+8),(x-11,y+h-2),(x+14,y+h-1),(x+33,y+h+6)],4,61,bronze if h==19 else rim)
        g.dot(x,y+24,66,7,5,scarlet)
    g.wash([(143,539),(114,455),(189,442),(169,394)],[.1,4,2,.1],[65,78,68,54],gray)
    g.wash([(195,571),(244,518),(199,463),(212,434)],[.1,3,4,.2],[64,74,73,55],pearl)
    g.wash([(-206,469),(-187,450),(-156,476),(-122,522)],[1,4,5,1],76,gray)
    # Gold breast chain and bell.
    g.wash([(-223,477),(-191,413),(-120,449),(-100,533)],6,[85,81,85],rim)
    g.dot(-171,440,87,12,9,bronze)
    g.dot(-171,440,95,8,5,scarlet)
    # Layered caparison with a central lotus, fringe and stone settings.
    def saddle(w,bottom,z,mat):
        path=[(31-w,595),(31-w*.81,bottom+36),(31-w*.67,bottom+19),
              (31,bottom),(31+w*.67,bottom+19),(31+w*.81,bottom+36),(31+w,595)]
        g.plate(path,z,mat,edge,6,5,base=51,straight=True)
        g.line(path,4,z+2,rim)
    saddle(135,432,82,bronze)
    saddle(118,449,89,cinnabar)
    saddle(99,464,94,lapis)
    for k in (-1,1):
        g.wash([(31+k*90,578),(31+k*70,523),(31+k*77,498),(31+k*9,477)],[.5,6,4,1],99,gold)
        g.blade([(31+k*19,532,1,101),(31+k*47,549,12,107),(31+k*62,571,.2,98)],gold,pale)
        g.blade([(31+k*8,495,.3,99),(31+k*41,508,8,106),(31+k*54,533,.3,101)],parch,rim)
        for j in range(1,5):
            y=427+5*j
            g.dot(31+k*22*j,y,83,7,6,rim,12)
            g.blade([(31+k*22*j,y-4,3,86),(31+k*22*j,y-12,5,85),(31+k*22*j,y-22,.5,78)],gold,pale)
        for j in range(5):
            g.dot(31+k*(86+4*j),489+20*j,94,4.3,4,parch,12)
    g.dot(31,529,99,33,10,patina,24)
    g.ring(31,529,28,5,109,rim)
    g.dot(31,529,113,19,13,m['点红 | 石榴'],28)
    g.line([(-99,592),(31,596),(161,592)],9,97,gold)
    g.line([(-77,602),(31,607),(139,602)],5,99,pale)
    palace(g,31,602,62,87,2,True)
    g.wash([(-268,375),(-228,347),(-178,372),(-143,365)],[.1,7,4,.1],40,pale)
    g.save('宝塔金鞍与象身')
    g=Art(p)
    # Broad forehead, heavy cheek and paired upward tusks.
    def brow(x,y):return 68+47*bump(x,y,-264,536,83,88)+14*bump(x,y,-314,504,35,43)
    g.curve([(-347,514),(-345,553),(-329,592),(-298,602),
             (-269,625),(-194,604),(-168,582),
             (-136,559),(-130,464),(-218,444),
             (-246,426),(-292,443),(-310,464),
             (-335,462),(-351,483),(-347,514)],brow,moon,20,shadow,3.6)
    trunk=[(-313,503),(-342,459),(-290,351),(-370,319),
           (-433,294),(-479,330),(-456,370),
           (-436,404),(-407,394),(-405,371)]
    g.stroke(smooth(trunk,24),[34,40,35,29,24,19,15,12],
             [69,92,79,73,71,70],[27,30,24,17,13,10],moon,28)
    # Follow the tapered trunk surface for fine, inset folds.
    spine=smooth(trunk,24)
    for j in [10,12,14,16,18,20,22,25,28]:
        x,y=spine[j]
        dx=spine[j+1][0]-spine[j-1][0]
        dy=spine[j+1][1]-spine[j-1][1]
        scale=1/hypot(dx,dy)
        t=j/(len(spine)-1)
        interp=base['lib']['lerp']
        w=interp([34,40,35,29,24,19,15,12],t)
        z=interp([69,92,79,73,71,70],t)
        h=interp([27,30,24,17,13,10],t)
        f=[-.72,-.35,0,.35,.72]
        g.line([(x+dy*v*scale*w,y-dx*v*scale*w-1.8*(1-v*v)) for v in f],
               [.1,1.7,2,1,.1],[z+h*sqrt(1-v*v) for v in f],gray)
    g.dot(-405,371,72,12,8,moon)
    g.dot(-405,371,77,6,4,shadow)
    g.blade([(-320,480,10,107),(-368,464,11,114),(-407,495,.1,102)],parch,pearl)
    g.blade([(-291,472,16,111),(-329,444,19,124),(-381,435,11,122),
             (-430,460,.1,96)],pearl,pale,bronze,.6)
    g.wash([(-312,452),(-332,431),(-394,427),(-427,459)],[2,4,2,.1],117,rim)
    g.line([(-313,439),(-299,455),(-297,478)],5,125,gold)
    # Fan ear, curled upper rim and chased interior folds.
    g.curve([(-227,565),(-209,624),(-125,604),(-106,568),
             (-91,533),(-136,473),(-191,454),
             (-221,471),(-255,526),(-227,565)],
            lambda x,y:99+22*bump(x,y,-169,541,64,62),gray,16,shadow,3.7)
    g.wash([(-233,552),(-212,605),(-138,610),(-111,571),
            (-93,544),(-137,482),(-192,461)],[1,6,4,2,.5],[105,114,110,104],rim)
    g.wash([(-215,536),(-210,571),(-184,588),(-150,570),
            (-122,554),(-158,488),(-196,479)],[1,8,5,4,.3],120,moon)
    for j in range(3):
        g.wash([(-214,548-j*6),(-198,532-j*8),(-177,546-j*22),(-154-j*15,565-j*37)],
               [.2,3.5,2,.1],122,shadow if not j else moon)
    # Crown and eyebrow are offset to preserve the outline of the eye.
    g.wash([(-333,560),(-313,628),(-220,598),(-227,559)],[4,8,6,2],105,gold)
    g.blade([(-344,527,.2,100),(-321,579,17,109),(-291,605,12,103),(-237,589,.1,96)],gold,pearl)
    g.wash([(-318,579),(-296,599),(-241,565),(-249,488)],[6,9,7,3],117,gold)
    for i in range(5):
        g.dot(-288+12*i,583-4*i-i*i*2,122,5,5,rim,12)
    g.dot(-318,569,113,16,11,edge)
    g.dot(-318,569,121,11,7,scarlet)
    g.blade([(-322,523,.2,110),(-301,536,10,122),(-277,536,3,119),(-268,537,.1,108)],shadow,patina)
    g.blade([(-317,518,.2,115),(-299,523,11,122),(-277,525,.1,118)],jet,bronze)
    g.dot(-302,520,125,8,6,jet)
    g.dot(-305,523,131,2.8,2,pearl)
    g.wash([(-312,506),(-301,501),(-290,505),(-277,518)],[.1,3,2,.1],121,gray)
    g.save('神象卷鼻与长牙')

def band(p):
    g=Mesh()
    for j in range(10):
        a=tau*j/10
        # Alternating mist and jagged gold peaks on the lacquer waist.
        ridge=[(-240,-54,1),(-163,-53,6),(-143,30,8),(-114,14,6),
             (-82,-11,6),(-60,73,9),(-28,68,8),(2,66,6),(32,-10,8),(45,-3,6),
             (80,58,6),(116,-31,5),(165,-36,1)]
        # A closed enamel ribbon follows the same cubic as the gold skyline.
        # Its bottom edge recedes into the dark ground behind a line of mist.
        for i,(x,y,w) in enumerate(smooth(ridge,12)):
            angle=a+x/806
            bottom=-55+10*sin(.022*x-.4)+8*sin(.036*x+.6)
            d=max(1,y-bottom)
            off=len(g.verts)
            layers=[(803,0),(808,0),(809,.18),(809,.52),(808,.94),(803,1)]
            for r,f in layers:
                g.verts.append((r*.001*cos(angle),r*.001*sin(angle),(234+y-f*d)*.001))
            n=len(layers)
            if not i:g.face(tuple(range(off,off+n))[::-1],edge)
            else:
                for k,mat in enumerate((edge,malachite,lapis,ink,edge,ink)):
                    l=(k+1)%n
                    g.face((off-n+k,off-n+l,off+l,off+k),mat)
        g.face(tuple(range(off,off+n)),edge)
        sweep(g,a,ridge,gold,12)
        sweep(g,a,[(-229,31,.2),(-188,56,4),(-169,31,4),(-117,47,.2)],pale,10)
        sweep(g,a,[(-206,24,.2),(-190,33,3),(-165,22,3),(-153,28,.3)],gold,9)
        sweep(g,a,[(13,-67,.2),(68,-52,4),(101,-89,4),(148,-66,.3)],pale,10)
        sweep(g,a,[(15,-34,.2),(43,-34,5),(69,17,5),(82,-16,.3)],gold,12)
        sweep(g,a,[(-154,-52,1),(-62,-23,4),(-46,55,7),(-26,43,6),
             (-13,28,5),(-20,0,5),(-7,-7,1)],pale,10)
        sweep(g,a,[(-59,-57,1),(48,-22,5),(86,-94,6),(166,-47,7),
             (197,-18,7),(240,-13,6),(259,-24,1)],gold,12)
        sweep(g,a,[(92,-3,1),(134,1,6),(150,64,7),(196,53,8),
             (242,42,6),(216,2,5),(186,17,5),(172,24,4),(186,41,3),(197,32,1)],pale,10)
    g.finish('腰纹 · 云海千峰',p)['山组']=10

def update():
    bpy.ops.object.select_all(action='DESELECT')
    for red in (True,False):
        glyph='相' if red else '象'
        title='锦绣山河' if red else '神象镇岳'
        tag=('朱' if red else '墨')+' · '+glyph+' | '+title
        p=next((o for o in s.objects if o.get('river_study') and o.get('纹样')==title),None)
        if p:
            for child in list(p.children):
                if child.get('panorama') or child.get('山组'):
                    bpy.data.objects.remove(child,do_unlink=True)
        else:
            c=bpy.data.collections.new(tag)
            s.collection.children.link(c)
            p=bpy.data.objects.new(tag,None)
            c.objects.link(p)
            p.empty_display_type='CIRCLE'
            p.empty_display_size=.82
            p['river_study']=True
            p['纹样']=title
            p['直径_mm']=32.8
            source=next(o for o in s.objects if o.get('horse_study') and ('朱' in o.name)==red)
            for o in source.children:
                if o.name.startswith(('漆胎','字心','马纹座')):
                    q=o.copy()
                    q.data=o.data.copy()
                    q.name=q.name.replace('马纹座','山河纹座')
                    c.objects.link(q)
                    q.parent=p
            base['letter'](p,red,glyph)
        p.location=(X if red else X+SPAN,Y,0)
        mountains(p,red)
        river(p,red)
        if not red:elephant(p)
        markers(p,red)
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
    s.camera=camera('24','江山如画',(X+SPAN/2,Y,.29),(.06,-4.12,9.8),98)
    camera('25','两岸合景',(X+SPAN/2,Y,.32),(0,-2.67,9.8),98)
    camera('26','锦绣山河',(X,Y,.34),(0,-2.02,5.96),118)
    camera('27','神象镇岳',(X+SPAN,Y,.34),(0,-2.02,5.96),118)
    camera('28','云海千峰',(X+SPAN/2,Y,.29),(.2,-9.5,3.8),96)
    camera('29','白象金鞍',(X+SPAN-.075,Y+.49,.557),(-.1,-.96,4.8),141)
    camera('30','金碧山水',(X,Y+.453,.536),(0,-1.08,4.68),109)
    camera('31','一水相连',(X+SPAN/2,Y-.17,.494),(0,-1.45,4.35),138)
    s.render.resolution_x,s.render.resolution_y=1720,1024
    bpy.context.view_layer.objects.active=None
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)
if __name__=='__main__':update()


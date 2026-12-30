"""百战不退 · infantry study. Run against the saved 12-piece board."""
import bpy,runpy
from pathlib import Path
from math import sin,cos,pi,tau,hypot,sqrt
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
lib=runpy.run_path(str(root/'source'/'landscape.py'))
Art,base,gold,rim,pale,edge,bronze,pearl,ink,scarlet,jet,metal,smooth,lapis,foam,aqua,malachite,patina=[lib[k] for k in
    ('Art','base','gold','rim','pale','edge','bronze','pearl','ink','scarlet','jet','metal','smooth','lapis','foam','aqua','malachite','patina')]
X,Y,STEP=-5.52,2.76,1.84
copper=metal('行阵 · 锻红铜',(.445,.108,.027),.61,.33)
iron=metal('行阵 · 淬青钢',(.06,.154,.22),.66,.33)
silk=metal('行阵 · 赤绡',(.66,.018,.004),.29,.30)
blue=metal('行阵 · 孔雀翎',(.016,.315,.346),.32,.30)
wine=metal('行阵 · 绛帛',(.29,.007,.004),.33,.33)
slate=metal('行阵 · 玄铁',(.023,.045,.058),.54,.38)
silver=metal('行阵 · 霜刃',(.58,.74,.77),.69,.28)
def polar(a,r):return r*cos(a),r*sin(a)

class Relief(Art):
    def __init__(self,p,red):
        super().__init__(p)
        self.cloth,self.shade,self.armor=(silk,wine,copper) if red else (blue,lapis,iron)
        self.gem=bpy.data.materials['点翠 | 松石' if red else '点红 | 石榴']
    def finish_part(self,name):
        obj=self.finish('从戎 · '+name,self.parent)
        obj['战阵']=name
        rr=[hypot(x,y) for x,y,z in self.verts]
        print('checked',name,round(min(rr),4),round(max(rr),4))
        return obj
    def ribbon(self,path,mat,light=gold):
        self.blade(path,mat,light,edge,.65)
        self.blade([(x,y,max(.1,r*.14),h+.8) for x,y,r,h in path],light,pale,edge,.6)
    def arc(self,pts,w,z,m):self.wash(pts,w,z,m)

def helm(p,red):
    g=Relief(p,red)
    # The four overlapping courses flare out around the temples. Their
    # lower contour follows the lettering bezel rather than covering it.
    for k in (-1,1):
        def xy(u,v):return k*u,v
        for i in range(4):
            u,v=118+18*i,539-35*i
            z=49-i*7
            pts=[xy(u-29,v+31),xy(u+58,v+35),xy(u+96,v+9),
                 xy(u+127,v-15),xy(u+86,v-21),xy(u+38,v-9),xy(u-8,v+2)]
            g.flat(pts,z,g.armor,5)
            g.line(pts[3:], [.3,5,4,2],z+1,rim)
            for j in range(3):
                a,b=u+18+j*28,v+3-7*j
                g.line([xy(a-9,b+16),xy(a,b-4)],2,z+1,patina)
                g.dot(*xy(a+7,b+5),z+2,3.3,3,pale,10)
        g.curve([xy(84,565),xy(110,506),xy(72,481),xy(57,454),
                 xy(133,460),xy(176,478),xy(173,562),
                 xy(153,578),xy(101,552),xy(84,565)],69,slate,9)
        g.wash([xy(87,547),xy(104,514),xy(73,473),xy(57,454),
                xy(122,462),xy(167,472),xy(170,547)],[6,8,5,6],71,gold)
        g.blade([(k*74,464,.2,71),(k*121,495,23,84),(k*123,549,11,76)],g.armor,rim)
        for i in range(3):
            u,v=102+11*i,480+12*i
            g.wash([xy(u-10,v+7),xy(u-2,v+1),xy(u+18,v+4),xy(u+27,v+16)],[1,3,3,.1],85-i,gold)
        g.dot(k*149,525,73,11,7,gold)
        g.dot(k*149,525,79,6,4,g.gem)
    def dome(x,y):return 51+58*sqrt(max(0,1-(x/199)**2-((y-535)/147)**2))
    g.curve([(-194,541),(-163,628),(-97,668),(0,675),(97,668),(163,628),(194,541),
             (86,509),(-96,509),(-194,541)],dome,g.armor,13,step=5)
    for k in (-1,1):
        for a in (52,109,158,182):
            path=smooth([(k*14,663),(k*a*.68,646),(k*a*.94,618),(k*a,548)],25)
            g.stroke(path,[2,6,7],[dome(x,y) for x,y in path],5,patina)
            g.stroke(path,[1,3.6,4],[dome(x,y)+4 for x,y in path],3.5,gold)
        path=smooth([(k*19,604),(k*67,603),(k*124,581),(k*176,573)],25)
        g.stroke(path,[.5,3,2,.1],[dome(x,y)+2 for x,y in path],3,rim)
        for j in range(6):
            x,y=k*(33+22*j),592-5.4*j
            g.dot(x,y,dome(x,y)+3,4.3,4,pale,10)
    g.blade([(0,545,10,110),(0,598,20,121),(0,648,13,99),(0,683,3,63)],gold,pale)
    # Chase a pointed metal brow cap above a dark opening.
    def brow(x,y):return 117-42*(x/218)**2
    g.curve([(-220,564),(-126,521),(-71,581),(0,574),(71,581),(126,521),(220,564),
             (159,477),(65,553),(0,500),(-65,553),(-159,477),(-220,564)],brow,patina,7)
    for k in (-1,1):
        for curve in [[(0,574),(71,581),(126,521),(220,564)],
                      [(0,500),(65,553),(159,477),(220,564)]]:
            path=smooth([(k*x,y) for x,y in curve],24)
            g.stroke(path,[7,6,6,.3],[brow(*q)+1 for q in path],5,rim)
        g.blade([(k*24,543,1,118),(k*67,546,9,118),(k*111,534,6,110),
                 (k*167,535,.3,96)],gold,pale)
        g.blade([(k*40,534,1,117),(k*76,533,4,115),(k*92,527,.1,111)],pale,rim)
    g.blade([(0,558,24,119),(0,521,17,126),(0,473,.2,82)],gold,pale)
    g.dot(0,551,120,31,11,gold)
    g.ring(0,551,23,3.4,131,slate)
    g.dot(0,551,131,21,13,g.gem)
    g.dot(-6,557,143,3.5,2,pearl,10)
    # A wind-swept fan with irregular tips, emerging from a brass socket.
    for i,knots in enumerate([
        [(1,689,5,55),(-73,695,30,74),(-174,654,34,80),(-302,598,22,45),(-413,522,.1,21)],
        [(2,688,5,67),(-74,705,13,75),(-161,695,8,57),(-283,649,.1,29)],
        [(-6,681,2,61),(-104,659,19,86),(-177,605,13,75),(-282,575,13,46),(-373,519,.1,28)],
        [(-6,685,3,77),(-80,690,16,92),(-202,640,12,83),(-308,632,.1,37)],
        [(-33,670,.3,81),(-128,640,10,90),(-224,574,7,71),(-348,551,.1,39)]]):
        g.ribbon(knots,g.cloth if i not in (0,2) else g.shade,rim if i!=3 else g.cloth)
    g.dot(0,668,76,33,15,bronze)
    for y,w in [(661,38),(672,29),(684,21)]:g.line([(-w,y),(w,y)],4,91,gold)
    g.dot(0,696,90,14,11,rim)
    for x,y,r in [(257,583,83),(317,531,81),(210,627,58),(-320,496,37)]:
        g.wash([(x-r,y-14),(x-r*.35,y+40),(x+r*.15,y-11),(x+r,y+9)],[.1,5,3,.1],22,gold)
    g.finish_part('铁胄飞缨')

def standard(p,red):
    g=Relief(p,red)
    for k in (-1,1):
        def pt(x,y):return (k*x,y)
        def cut(knots,m,hi=rim):
            g.blade([(k*x,y,w,z) for x,y,w,z in knots],m,hi,edge,.64)
        # The hem moves with the surface. Negative space between split
        # streamers remains open to the lacquer all the way through.
        def fold(x,y):
            a=abs(x)-.18*y-15*sin(.022*y+.2*k)
            return 38+11*sin(.069*a)+5*cos(.133*a+.009*y)+3*sin(.038*y)
        def seam(coords,w,m,lift=1):
            pts=smooth([pt(*q) for q in coords],24)
            g.stroke(pts,w,[fold(x,y)+lift for x,y in pts],2.8,m)
        # The second shaft passes behind the cloth.
        g.stroke([pt(523,-278),pt(605,199)],8,15,7,bronze)
        g.line([pt(523,-278),pt(605,199)],2.8,21,rim)
        cut([(531,-222,5,20),(522,-279,12,22),(515,-313,.1,16)],gold,pale)
        cut([(597,170,3,28),(613,230,24,43),(623,267,17,38),(649,326,.2,27)],silver)
        cut([(602,185,.2,38),(612,229,6,46),(645,315,.2,30)],gold,pale)
        cut([(596,161,3,30),(638,150,12,39),(671,85,.1,25)],g.cloth)
        g.line([pt(589,174),pt(619,169)],5,38,gold)
        # Two asymmetric shards of the fly escape the central panel.
        dy=12*k
        cloth=[(523,204),(547,182),(581,167),(604,133),(638,119),(668,128),
               (691,151),(704,116),(708,86),(703,61),(691,72),(699,52),(685,19),
               (669,-21),(675,-74),(698,-112+dy),(664,-91),(639,-41),(644,-78),
               (618,-55),(601,-72),(567,-133),(529,-168+dy),(558,-126),(572,-76),
               (536,-102),(507,-175),(477,-214+dy),(491,-146),(476,-106),
               (486,-47),(496,-38),(483,-23),(495,36),(490,77),(510,130)]
        g.plate([pt(*q) for q in cloth],fold,g.shade,edge,5,5,straight=True)
        for i,j in [(0,9),(10,15),(16,18),(19,22),(23,27),(28,31),(32,35)]:
            path=[]
            for (x,y),(a,b) in zip(cloth[i:j],cloth[i+1:j+1]):
                path.extend(pt(x+(a-x)*t/9,y+(b-y)*t/9) for t in range(9))
            g.stroke(path,[.3,3.6,3,.1],[fold(*q) for q in path],3,gold)
        for path in [[(523,145),(488,40),(549,-12),(488,-160)],
                     [(546,149),(627,77),(620,102),(682,114)],
                     [(659,87),(673,32),(623,12),(667,-81)],
                     [(535,85),(517,26),(576,-5),(546,-88)],
                     [(606,75),(592,27),(640,-28),(584,-96)]]:
            seam(path,[.3,8,5,.1],g.cloth)
        # Gold-edged device on the windward half.
        for d in (0,-36):
            seam([(579,24+d),(588,26+d),(614,41+d),(617,60+d),
                  (622,50+d),(635,37+d),(653,26+d)],[.1,4,6,4,.1],rim,2)
        seam([(537,173),(597,108),(642,88),(685,120)],[.1,2,3,.1],pale)
        cut([(662,10,3,46),(658,-96,8,49),(691,-154,4,40),(679,-213,.1,24)],g.cloth)
        cut([(532,-61,4,41),(512,-166,9,43),(474,-244,5,34),(481,-292,.2,18)],g.shade)
        cut([(566,-130,4,36),(531,-208,8,39),(517,-262,.2,21)],g.cloth)
        # Lance in front with paired steel bevels and wrapped socket.
        g.stroke([pt(654,-274),pt(516,232)],9,58,8,bronze)
        g.line([pt(654,-274),pt(516,232)],3,66,pale)
        cut([(519,217,4,59),(508,267,36,72),(481,327,19,61),(431,437,.2,36)],silver,pale)
        cut([(520,219,3,61),(509,268,9,78),(482,333,5,68),(435,425,.2,42)],g.armor,rim)
        cut([(509,248,.2,64),(488,269,7,68),(467,356,.1,55)],pearl,pale)
        cut([(636,-210,6,63),(651,-269,13,67),(662,-304,.1,34)],gold,pale)
        for j in range(5):
            x,y=512+3*j,240-11*j
            g.line([pt(x-13,y-4),pt(x+13,y+4)],3.9,68,bronze if j%2 else gold)
        g.dot(k*549,111,65,15,9,gold,14)
        g.dot(k*549,111,73,10,6,g.gem,14)
        cut([(525,191,3,70),(491,162,12,64),(475,103,7,56),(455,69,.1,27)],g.cloth)
        for x,y in [(577,268),(554,333),(510,381)]:
            cut([(x-23,y-21,.1,15),(x,y,4,21),(x+34,y+10,.1,13)],gold,pale)
    g.finish_part('交锋战旌')

def ford(p,red):
    g=Relief(p,red)
    # Carve in arc length first. The bank is a single swept piece, with
    # a rising swell, a breaking lip, a trough and two smaller afterwaves.
    def curl(c,v,f,z,mat):
        def p(x,y):return (c+x*f,v+y*f)
        def path(points):return [p(x,y) for x,y in points]
        silhouette=path([(-234,-49),(-105,-55),(-70,129),(26,125),
                         (95,124),(116,50),(65,35),
                         (37,26),(22,57),(36,69),
                         (3,71),(2,-75),(-234,-49)])
        def crest(x,y):
            u=(x-c)/f
            return z+f*(8+4*cos(.04*u+.015*y)+4*sin(.084*u-.066*y))
        g.curve(silhouette,crest,mat,6,step=5)
        def chase(knots,width,m,h=2):
            pts=smooth(path(knots),18)
            g.stroke(pts,[w*f for w in width],[crest(*q)+h for q in pts],3*f,m)
        chase([(-236,-49),(-105,-55),(-70,129),(26,125),
               (95,124),(116,50),(65,35),(37,26),(22,57),(36,69)],
              [.1,6,8,5,3,.1],rim)
        chase([(-181,-44),(-94,-36),(-28,117),(29,105),
               (87,96),(76,40),(46,55)], [.1,5,8,4,1],foam,3)
        chase([(-142,-42),(-31,-8),(-33,94),(24,93)],[.1,6,5,.1],gold)
        chase([(-139,-48),(-42,-39),(-17,49),(1,62)],[.1,5,4,.1],lapis)
        # The crest fragments into tapering foam, with droplets in the lee.
        for strand in [[(-19,110,1),(7,129,9),(46,130,12),(87,114,7),(113,78,.2)],
                       [(36,117,2),(67,118,11),(102,108,6),(128,90,.1)],
                       [(70,88,.1),(87,79,9),(96,61,6),(87,39,.1)],
                       [(-20,109,.2),(10,113,7),(44,100,8),(59,80,.1)]]:
            g.blade([(*p(u,w),r*f,z+f*(16+.053*w)) for u,w,r in strand],foam,pearl,malachite,.56)
        for u,w,r in [(56,144,6),(90,136,4),(123,115,7),(141,95,3),(103,46,5),(72,26,3)]:
            g.dot(*p(u,w),z+9,r*f,4*f,pearl,10)
    # Unequal banks leave a broad trough for the foam to spill into.
    upper=smooth([(-590,-50),(-490,67),(-333,21),(-235,8),
                  (-128,-4),(-47,47),(103,53),
                  (213,57),(313,-6),(393,40),
                  (479,77),(519,35),(592,-53)],24)
    lower=smooth([(592,-53),(377,-106),(-392,-110),(-590,-50)],64)
    g.plate(upper+lower[1:-1],17,lapis,ink,5,7,straight=True)
    g.line(upper,[.1,4,3,.1],19,gold)
    g.line(lower,[1,5,4,1],19,rim)
    for j in range(3):
        y=-84+26*j
        for i in range(3):
            x=-541+i*339+19*j
            u=y+11*abs(i-1)
            g.blade([(x,u+12,.1,17),(x+91,u+13,12,21),(x+209,u+1,14,24),
                     (x+318,u+6,8,21),(x+393,u+40,.1,17)],aqua if j!=1 else malachite,foam,lapis)
        g.wash([(-494,y+42),(-342,y-6),(-220,y+46),(-84,y+12),
                (61,y-32),(262,y+48),(469,y+30)],[.1,4,3,3,.1],25,gold if j!=1 else foam)
    for k in (-1,1):
        for j,(u,h,w) in enumerate([(533,55,79),(457,93,68),(396,32,56)]):
            u+=9*k
            def q(dx,y):return k*(u+dx*w),y
            pts=[q(-1,-30),q(-.47,h*.45),q(-.21,h*.52),q(.12,h),q(.66,h*.45),q(.91,-28)]
            g.flat(pts,26+j*3,slate,4)
            g.line(pts[:5],[1,3.5,3,.1],28+j*3,rim)
            g.blade([(*q(-.68,-19),.1,32),(*q(-.12,h*.32),11,39),(*q(.12,h),.1,31)],iron,silver)
            g.wash([q(-.85,-21),q(-.17,-36),q(.86,29),q(1.1,-4)],[.1,5,4,.2],35,foam)
    curl(-340,7,.66,37,aqua)
    curl(37,-15,.99,40,aqua)
    curl(292,1,.74,33,malachite)
    for u,v,f in [(-171,8,1),(425,3,.69),(127,-1,.6)]:
        g.blade([(u-131*f,v-35,1,33),(u-54*f,v-14,13*f,39),(u,v+27*f,9*f,43),
                 (u+60*f,v+39*f,.1,32)],malachite,foam)
        for du,dv in [(0,0),(23,-13)]:
            x,y=u+du*f,v+dv*f
            g.wash([(x-93*f,y-18*f),(x-25*f,y-10*f),(x-18*f,y+63*f),(x+59*f,y+36*f)],
                   [.2,4,5,.1],46,foam if not du else pale)
        for a,b,d in [(46,57,5),(70,40,4),(30,63,3),(82,31,2)]:
            g.dot(u+a*f,v+b*f,23,d*f,4,pearl,10)
    g.wash([(-25,70),(8,125),(92,143),(149,67)],[.2,4,2,.2],49,pale)
    for x,y,w in [(-496,-53,172),(-304,-36,183),(-97,-56,242),(81,-28,108),(221,-59,186),(356,-42,143)]:
        g.wash([(x,y),(x+w*.4,y-7),(x+w*.6,y+8),(x+w,y+36)],[.2,4,4,.3],38,foam)
        g.wash([(x-13,y-11),(x+w*.3,y-16),(x+w*.64,y),(x+w*.92,y+13)],[.1,3,2,.1],53,gold)
    # Cylindrical mapping preserves the inner clearance at all wave heights.
    def wrap(x,y,z):
        a=x/.625
        r=.625-y
        return r*sin(a),-r*cos(a),z
    g.verts=[wrap(*v) for v in g.verts]
    g.finish_part('踏浪渡河')

def ranks(p,red,variant):
    g=Relief(p,red)
    # Embossed silhouettes in arc-length coordinates. The meridian is at
    # the front of the piece. Dimensions include the gap to both gold rails.
    count=20
    pitch=tau*806/count
    for i in range(count):
        origin=(i-10)*pitch
        pose=(i+variant)%5
        walk=[0,1,2,1,0][pose]
        def pos(x,y):return (origin+x,233+y)
        def line(pts,w,z,m):
            g.stroke([pos(x,y) for x,y in pts],w,z,min(2.3,w) if type(w)!=list else 1.6,m,6)
        def patch(pts,h,m):
            # Each convex plate is inset at the edge, then raised to a crest.
            a=len(g.verts)
            n=len(pts)
            if sum(x*v-u*y for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
            cx=sum(x for x,y in pts)/n
            cy=sum(y for x,y in pts)/n
            for t,z in [(1,-3),(1,h-1.6),(.87,h)]:
                for x,y in pts:g.verts.append(g.xyz(*pos(cx+(x-cx)*t,cy+(y-cy)*t),z))
            for j in range(n):
                b=(j+1)%n
                for offset,mat in [(0,edge),(n,m)]:
                    u=a+offset
                    g.face((u+j,u+b,u+n+b,u+n+j),mat)
            g.face(tuple(range(a,a+n))[::-1],edge)
            g.face(tuple(range(a+2*n,a+3*n)),m)
        def disc(x,y,r,z,m,n=12):
            patch([(x+r*cos(j*tau/n),y+r*sin(j*tau/n)) for j in range(n)],z,m)
        # Five silhouettes at different phases of a stride. Feet and knees
        # are prescribed separately, including lifted heels and bent elbows.
        flag=pose==2
        lean=[16,7,2,18,9][pose]
        dy=[-7,1,4,-10,-2][pose]
        u=lean+5
        def plate(pts,z,m):
            patch([(x+u,y+dy) for x,y in pts],z,m)
        def oval(x,y,w,h,z,m,n=10):
            patch([(x+w*cos(tau*r/n),y+h*sin(tau*r/n)) for r in range(n)],z,m)
        def tapered(A,B,r,t,z,m):
            dx,dy=B[0]-A[0],B[1]-A[1]
            length=hypot(dx,dy)
            a,b=dy/length,-dx/length
            patch([(A[0]+a*r,A[1]+b*r),(A[0]-a*r,A[1]-b*r),
                   (B[0]-a*t,B[1]-b*t),(B[0]+a*t,B[1]+b*t)],z,m)
        # Alternate the placement of intermediate standards, keeping
        # enough negative space between the tip of a pike and the next cape.
        scarf=[0,10,-4,15,-8][pose]+2*(variant-2)
        patch([(lean,31+dy),(-27,30+dy),(-55,17+scarf),(-92,16+scarf),
               (-70,-2+scarf),(-48,-10+dy),(-14,-11+dy)],4,g.shade)
        line([(lean-7,27+dy),(-21,25+dy),(-54,14+scarf),(-92,16+scarf)],
             [4,6,4,.4],5,g.cloth)
        line([(-22,22+dy),(-56,2+scarf*.6),(-84,6+scarf),(-94,-4+scarf)],
             [1,5,4,.1],5,g.cloth)
        line([(-21,18+dy),(-45,5+scarf*.4),(-70,7+scarf)],1.35,6,rim)
        legs=[((-27,-55,-59,-74),(39,-48,45,-77)),
              ((-8,-49,-45,-63),(35,-44,24,-77)),
              ((-14,-48,-39,-76),(27,-44,36,-77)),
              ((-26,-55,-56,-74),(43,-52,32,-77)),
              ((-12,-50,-21,-77),(36,-34,54,-61))][pose]
        for j,(kx,ky,tx,ty) in enumerate(legs):
            z=4+2*j
            hip=((-12,10)[j],-16+dy)
            knee=(kx,ky)
            ankle=(tx,ty)
            tapered(hip,knee,13,8,z,bronze if not j else gold)
            line([hip,knee],3,z+1,gold)
            tapered(knee,ankle,9,5.5,z+1,bronze if not j else gold)
            oval(kx,ky,8,8,z+2,gold)
            line([(kx-5,ky+1),(kx+6,ky+1)],1.4,z+3,patina)
            line([(kx+3,ky-3),(tx+3,ty+3)],1.55,z+2,pale)
            # Planted sole or a toe bearing weight at the end of the step.
            fall=6 if ty<-68 else 12
            patch([(tx-6,ty+6),(tx+5,ty+5),(tx+11,ty+1-fall*.5),(tx+23,ty-fall),
                   (tx+20,ty-fall-3),(tx-6,ty-5)],z+2,bronze)
            line([(tx-6,ty-5),(tx+18,ty-fall-3),(tx+24,ty-fall)],1.8,z+3,gold)
        # Layered skirt and belt. Skirt follows the forward knee.
        for row in range(2):
            v=-19+dy+row*11
            w=37-row*7
            patch([(-w+5,v+9),(w-9,v+11),(w+1,v-11),(-8,v-17),(-w-9,v-9)],7+row,g.armor)
            line([(-w-8,v-9),(-8,v-17),(w+1,v-11)],2,8+row,rim)
            for j in (-2,-1,0,1,2):
                line([(j*10,v-2),(j*13-3,v-12)],1.2,8+row,gold)
        def chest(x,y):return (x+lean*(y+10)/42,y+dy)
        patch([chest(x,y) for x,y in [(-20,30),(10,32),(20,14),(17,-11),(-21,-10),(-25,21)]],8,g.armor)
        for j in range(3):
            y=1+j*9
            line([chest(-20,y+2),chest(-1,y-2),chest(16,y)],1.65,9,pale)
        line([chest(-24,-8),chest(0,-10),chest(20,-8)],3,10,bronze)
        disc(*chest(2,-9),4,11,rim,7)
        # Cheek guard, cut-out at the eye and a raised brow on the helmet.
        plate([(-10,50),(10,48),(16,39),(12,37),(11,29),(-5,27)],8,pale)
        plate([(-17,47),(-14,58),(-5,65),(6,65),(14,59),(17,46)],9,g.armor)
        plate([(-16,50),(1,47),(-4,26),(-24,30)],10,bronze)
        line([(u-20,47+dy),(u,48+dy),(u+20,45+dy)],2.9,11,rim)
        line([(u-10,48+dy),(u-6,59+dy),(u+2,64+dy)],1.65,11,gold)
        line([(u+4,42+dy),(u+12,41+dy)],1.5,10,jet)
        line([(u-16,39+dy),(u-5,37+dy)],1.6,11,gold)
        line([(u-20,33+dy),(u-8,31+dy)],1.6,11,rim)
        lift=dy-6 if flag else dy
        line([(u,64+lift),(u-11,75+lift),(u-30,72+lift),(u-44,66+lift),(u-60,69+lift)],
             [3,6,5,3,.2],8,g.cloth)
        line([(u-3,66+lift),(u-15,77+lift),(u-31,74+lift)],1.3,9,gold)
        disc(u,65+lift,4,11,rim,7)
        shoulder=chest(-12,18)
        def arm(a,b,c,h):
            tapered(a,b,9,6,h,g.armor)
            disc(*b,6,h+1,gold,8)
            tapered(b,c,6,4,h+1,rim)
            disc(*c,6,h+2,pale,8)
        if flag:
            # Two separate grips on the same staff. Long, split silk flies
            # back above the marcher's shoulder without hiding the profile.
            line([(23,-76),(51,12),(70,86)],3.1,9,rim)
            patch([(68,81),(37,89),(-5,87),(26,76),(60,48)],6,g.cloth)
            line([(68,81),(39,89),(-8,87)],1.65,7,pale)
            line([(61,49),(29,75),(-5,87)],1.4,7,gold)
            line([(52,76),(40,77),(52,68)],2.1,8,gold)
            arm(chest(12,22),(37,11),(57,35),8)
            arm(shoulder,(1,-3),(44,-9),10)
        else:
            slope=[.055,.32,0,.14,.38][pose]+(variant-2)*.019
            rise=[-2,2,0,-8,0][pose]
            def spear(x):return (x,rise+slope*x)
            # Surface stations keep the shaft close to the round waist.
            line([spear(x) for x in range(-69,118,22)],2.8,7,gold)
            patch([spear(102),(112,rise+7+112*slope),spear(146),(112,rise-7+112*slope)],9,pearl)
            line([spear(98),spear(140)],1.6,10,bronze)
            line([spear(100),(93,rise+slope*93-9),(79,rise+slope*79-11)],[2,4,.1],8,g.cloth)
            arm(chest(10,18),(39,dy-1),spear(61),8 if pose==3 else 6)
            if pose==3:
                arm(shoulder,(-18,-10),spear(10),10)
            else:
                arm(shoulder,(-27,dy),spear(-5),9)
                x,y=37+walk*5,dy+1
                disc(x,y,33,10,gold,16)
                disc(x,y,29,11,g.armor,16)
                disc(x,y,12,12,rim,12)
                disc(x,y,7,14,bronze,9)
                for j in range(6):
                    a=tau*j/6
                    def R(r,t):return x+r*cos(a+t),y+r*sin(a+t)
                    patch([R(10,.2),R(19,.0),R(25,.2),R(18,.42)],12,gold)
                    disc(*R(25,.73),2.1,13,pale,6)
        a,b=shoulder
        patch([(a-13,b+4),(a-7,b+11),(a+7,b+10),(a+12,b-3),(a-15,b-6)],11,g.armor)
        line([(a-14,b-5),(a+11,b-3)],2,12,gold)
        line([(a-10,b+1),(a+8,b+3)],1.6,12,rim)
        line([(-106,-82),(-55,-85),(23,-86),(119,-81)],[.1,2,2,.1],4,bronze)
        dust=3*((i+variant)%3)
        line([(-129,-72),(-111,-68+dust),(-90,-68+dust),(-66,-75)],[.1,2,1,.1],4,gold)
        line([(-114,-79),(-97,-76+dust),(-79,-77)],[.1,1.6,.1],3,rim)
    def wrap(u,v,d):
        a=u/806
        r=.806+d*.001
        return (r*sin(a),-r*cos(a),v*.001)
    g.verts=[wrap(x*1000,y*1000,z*1000-488) for x,y,z in g.verts]
    obj=g.finish_part('甲士行军')
    obj.name='腰纹 · 行军'+str(variant+1)
    obj['甲士']=count
    obj['阵位']=variant+1

def update():
    bpy.ops.object.select_all(action='DESELECT')
    for red in (True,False):
        glyph='兵' if red else '卒'
        first=None
        for variant in range(5):
            tag=('朱' if red else '墨')+' · '+glyph+' | 百战不退 '+str(variant+1)
            p=next((o for o in s.objects if o.get('infantry')==glyph and o.get('阵位')==variant+1),None)
            if p:
                for child in list(p.children):
                    if child.get('战阵'):bpy.data.objects.remove(child,do_unlink=True)
            else:
                c=bpy.data.collections.new(tag)
                s.collection.children.link(c)
                p=bpy.data.objects.new(tag,None)
                c.objects.link(p)
                p.empty_display_type='CIRCLE'
                p.empty_display_size=.82
                p['纹样']='百战不退'
                p['infantry']=glyph
                p['阵位']=variant+1
                p['直径_mm']=32.8
                if not variant:p.location=(X if red else X+STEP,Y,0)
                else:p.location=(STEP*(variant-5 if red else variant),7.36,0)
                src=first or next(o for o in s.objects if o.get('river_study') and ('朱' in o.name)==red)
                for o in src.children:
                    if o.name.startswith(('漆胎','字心','山河纹座','步军纹座')) or (first and o.name.startswith('新魏')):
                        q=o.copy()
                        q.name=q.name.replace('山河纹座','步军纹座')
                        c.objects.link(q)
                        q.parent=p
                if not first:base['letter'](p,red,glyph)
            if not first:
                first=p
                helm(p,red)
                standard(p,red)
                ford(p,red)
            else:
                for o in first.children:
                    if o.get('战阵') and not o.get('甲士'):
                        q=o.copy()
                        p.users_collection[0].objects.link(q)
                        q.parent=p
            ranks(p,red,variant)
    def camera(prefix,name,target,offset,lens):
        cam=next((o for o in s.objects if o.type=='CAMERA' and o.name.startswith(prefix)),None)
        if cam is None:
            cam=bpy.data.objects.new(prefix+' · '+name,bpy.data.cameras.new(name))
            s.camera.users_collection[0].objects.link(cam)
        cam.location=Vector(target)+Vector(offset)
        cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
        cam.data.lens=lens
        return cam
    center=X+STEP/2
    s.camera=camera('40','百战不退',(center,Y,.305),(.06,-6.68,9.75),107)
    camera('41','铁胄飞缨',(X,Y+.512,.539),(0,-1.18,4.5),134)
    camera('42','侧望行军',(center,Y-.10,.28),(0,-10,2.93),96)
    camera('43','五兵列阵',(0,-3.68,.26),(0,-17,4.55),65)
    camera('46','十卒同盘',(0,7.36,.25),(0,-3,19),37)
    camera('44','踏浪渡河',(X+STEP,Y-.406,.45),(.13,-2.36,4.1),112)
    camera('45','盾阵',(X,Y-.755,.256),(.1,-4.38,.67),148)
    camera('47','破风残旗',(X+STEP+.574,Y+.056,.518),(.1,-1.38,4.22),147)
    camera('48','指麾',(3*STEP+.047,7.36-.757,.244),(.02,-4.1,.54),152)
    s.render.resolution_x,s.render.resolution_y=1720,1024
    bpy.context.view_layer.objects.active=None
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)
if __name__=='__main__':update()

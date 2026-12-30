"""九宫禁卫. Incremental addition to the archived ten-piece scene."""
from pathlib import Path
from math import pi,tau,cos,sin,hypot
from mathutils import Vector
import bpy,runpy
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
lib=runpy.run_path(str(root/'source'/'landscape.py'))
Art,base,gold,rim,pale,edge,bronze,pearl,ink,scarlet,jet,metal,smooth=[lib[k] for k in
    ('Art','base','gold','rim','pale','edge','bronze','pearl','ink','scarlet','jet','metal','smooth')]
X,Y,step=-5.52,-2.76,1.84
redwood=metal('禁卫 · 朱漆',(.51,.019,.009),.26,.31)
teal=metal('禁卫 · 孔雀蓝',(.012,.115,.123),.41,.31)
blackwood=metal('禁卫 · 乌木',(.009,.025,.043),.3,.34)
roofgold=metal('禁卫 · 琉璃金',(.72,.297,.045),.59,.34)
steel=metal('禁卫 · 玄瓦',(.054,.13,.205),.65,.31)
ochre=metal('禁卫 · 赤陶',(.228,.043,.014),.32,.4)
stone=metal('禁卫 · 青砖',(.064,.097,.108),.37,.42)
dark=metal('禁卫 · 深檐',(.032,.013,.008),.36,.39)
light=metal('禁卫 · 灯芯',(.998,.311,.018),.25,.24)

class Work(Art):
    def __init__(self,p,red):
        super().__init__(p)
        self.red=red
        self.wall=redwood if red else blackwood
        self.tile=roofgold if red else steel
        self.brick=ochre if red else stone
        self.gem=bpy.data.materials['点翠 | 松石' if red else '点红 | 石榴']
    def box(self,x,y,w,h,z,mat,b=3,back=-7):
        l,r=x-w/2,x+w/2
        self.plate([(l,y-h/2),(r,y-h/2),(r,y+h/2),(l,y+h/2)],z,mat,edge,
                   min(b,w*.24,h*.24),min(12,max(5,min(w,h)*.55)),base=back,straight=True)
    def rod(self,a,b,w,z,mat=gold):
        n=max(1,int(hypot(a[0]-b[0],a[1]-b[1])/13))
        self.stroke([(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)],w,z,w,mat,10)
    def end(self,name,warp=None):
        if warp:
            self.verts=[warp(x*1000,y*1000,z*1000-488) for x,y,z in self.verts]
        o=self.finish(name,self.parent)
        o['禁卫']=True
        rr=[hypot(x,y) for x,y,z in self.verts]
        print('checked',name,round(min(rr),4),round(max(rr),4))
        return o

def brackets(g,y,w,h,z,pitch,n):
    # The lower bearing block, forked arms and two projecting timber
    # courses step out from each column to meet the underside of the eave.
    for i in range(n):
        x=(i-(n-1)*.5)*pitch
        v=y+h*(.28*abs(x/w)**3-.08)-7
        f=pitch/62
        g.box(x,v-19*f,19*f,13*f,z-8,bronze,2)
        g.box(x,v-14*f,33*f,7*f,z-5,teal,2)
        for k in (-1,1):
            g.rod((x+k*f*5,v-17*f),(x+k*f*17,v-5*f),3*f,z-2,gold)
            g.box(x+k*f*17,v-4*f,12*f,7*f,z-1,rim,1.6)
        g.box(x,v-9*f,10*f,14*f,z+2,roofgold,1.5)
        g.box(x,v-3*f,47*f,6*f,z+1,gold,1.6)
        g.box(x,v-9*f,6*f,6*f,z+4,pale,1)

def roof(g,y,w,h,z,tile=None):
    tile=tile or g.tile
    def skirt(t):return y+h*(.31*abs(t)**3-.08)
    def upper(t):return y+h*(.925-.694*abs(t)**1.75)
    outline=[(w*i/32,skirt(i/32)) for i in range(-32,33)]
    top=[(w*i/32,upper(i/32)+2) for i in range(32,-33,-1)]
    def crown(x,v):
        t=x/w
        q=min(1,max(0,(v-skirt(t))/max(1,upper(t)-skirt(t))))
        return z+6*(1-q)**2+3*abs(t)
    g.plate([(x,v-12) for x,v in outline]+top,z-5,dark,edge,3,8,base=-18,straight=True)
    g.plate(outline+top,crown,tile,edge,3,6,base=-14,straight=True)
    g.line([(x,v-12) for x,v in outline],[.1,3,3,.1],z-3,teal if g.red else bronze)
    g.line(outline,[1,5,5,5,1],z+8,gold)
    g.line(top,[1,4,5,4,1],z+4,rim)
    for j in range(-11,12):
        t=j/12
        a=t*.68
        g.wash([(w*a,upper(a)),(w*a,upper(a)-h*.24),(w*t*.93,skirt(t)+h*.15),(w*t,skirt(t)+1)],
               [1,2.3,3.4],[z+3,z+5,z+10],(bronze if j%2 else rim) if g.red else (rim if j%2==0 else teal))
        g.dot(w*t,skirt(t)-4,z+10,3.8,3,pale,10)
    for k in (-1,1):
        g.wash([(k*w*.26,y+.87*h),(k*w*.56,y+.58*h),(k*w*.82,y-.02*h),(k*w*1.075,y+h*.47)],
               [2,5,6,.3],z+12,pale)
        g.wash([(0,y+h*.94),(k*w*.28,y+h*.94),(k*w*.40,y+.77*h),(k*w*.44,y+1.12*h)],
               [4,5,4,.2],z+5,gold)
        g.blade([(k*w*.30,y+.91*h,.2,z+6),(k*w*.38,y+1.03*h,6,z+10),
                 (k*w*.44,y+1.02*h,3,z+8),(k*w*.47,y+1.17*h,.1,z+3)],gold,pale)
        g.blade([(k*w*.80,y+.04*h,.3,z+8),(k*w*.969,y+.19*h,6,z+12),
                 (k*w*1.025,y+.39*h,3,z+13),(k*w*1.039,y+.56*h,.2,z+9)],gold,rim)
    g.dot(0,y+h*.98,z+4,5.2,5,rim,12)

def lantern(g,x,y,z,r):
    g.rod((x,y+2*r),(x,y-2.55*r),1.8,z-1,gold)
    g.dot(x,y,z,r,r*.67,scarlet)
    for k in (-1,1):
        g.rod((x-r*.55,y+k*r*.86),(x+r*.55,y+k*r*.86),2.5,z+3,rim)
        g.wash([(x+k*.14*r,y+.83*r),(x+k*.73*r,y+.45*r),(x+k*.73*r,y-.45*r),(x+k*.14*r,y-.83*r)],
               1.25,[z+3,z+.65*r,z+3],gold)
    g.rod((x,y-r*.64),(x,y+r*.64),2,z+r*.64,light)
    g.blade([(x,y-1.38*r,1,z),(x,y-1.91*r,4,z+2),(x,y-2.55*r,3,z)],scarlet,rim)
    g.dot(x,y-1.38*r,z,3.5,3,gold,10)

def hall(p,red):
    g=Work(p,red)
    # A gently bowed terrace under the northern double-eave hall.
    for i in range(3):
        y=465+i*13
        w=301-21*i
        g.wash([(-w,y-65),(-w*.46,y+20),(w*.46,y+20),(w,y-65)],[1,7,8,7,1],19+i*5,pearl if red else rim)
    g.box(0,534,326,80,25,g.wall)
    for i in range(-2,3):
        x=i*62
        g.box(x,530,48,58,29,dark)
        for j in (-1,0,1):g.rod((x+j*11,512),(x+j*11,551),2.1,32,light if red else teal)
        g.rod((x-23,530),(x+23,530),2,34,bronze)
    for i in range(-3,3):
        x=i*62+31
        g.rod((x,493),(x,571),6.5,39,gold)
        g.box(x,499,20,11,44,rim)
    g.box(0,634,236,65,35,g.wall)
    g.box(0,629,232,27,42,teal if red else redwood)
    for i in range(-3,4):
        g.rod((i*36,607),(i*36,657),4.5,46,gold)
    brackets(g,660,182,52,47,46,4)
    roof(g,660,182,52,49)
    brackets(g,569,256,52,51,62,6)
    roof(g,569,256,52,55)
    g.box(0,554,69,26,61,rim)
    g.box(0,554,58,19,64,teal if red else ink)
    for i in (-1,0,1):g.dot(i*14,554,66,3.5,3,gold,8)
    for k in (-1,1):
        if red:lantern(g,k*205,535,50,15)
        else:flag(g,k*228,475,k,100,44)
        g.wash([(k*203,451),(k*253,473),(k*296,438),(k*363,444)],[.1,4,3,.2],28,gold)
        g.wash([(k*264,462),(k*286,473),(k*338,449),(k*354,475)],[.1,3,3,.2],27,pale)
    g.end('九宫 · 重檐正殿')

def flag(g,x,y,k,h,z):
    g.rod((x,y),(x,y+h),3.8,z,rim)
    g.blade([(x,y+h-5,.3,z),(x,y+h+6,7,z+6),(x,y+h+24,.2,z)],pale,gold)
    def f(a,b):return x+k*a,y+h+b
    g.curve([f(0,-6),f(30,12),f(62,-21),f(94,-7),
             f(82,-20),f(60,-33),f(54,-33),f(62,-40),f(66,-47),f(85,-50),
             f(47,-66),f(32,-28),f(0,-51),f(0,-40),f(0,-20),f(0,-6)],z-2,teal,3)
    g.wash([f(0,-7),f(30,10),f(62,-22),f(94,-7)],[3,3,2,.2],z+2,gold)
    g.wash([f(0,-49),f(32,-27),f(47,-65),f(85,-50)],[3,3,2,.2],z+2,gold)
    g.blade([(*f(8,-27),.3,z),(*f(29,-25),6,z+4),(*f(59,-33),.3,z)],scarlet,rim)

# Unroll the cylindrical waist, quarter-round shoulder and lacquer face
# into one continuous coordinate system measured along the meridian.
def meridian(u,v,d):
    a=u/823
    if v<=386:r,z=823+d,v
    elif v<=386+55*pi:
        b=(v-386)/110
        r,z=713+(110+d)*cos(b),386+(110+d)*sin(b)
    else:r,z=713-(v-386-55*pi),496+d
    return .001*r*sin(a),-.001*r*cos(a),.001*z

def door(p,red):
    g=Work(p,red)
    # Broad foundation and a coffered arch following the shoulder.
    g.box(0,319,518,450,4,g.brick,8,-32)
    g.box(0,300,382,390,8,dark,7,-22)
    for k in (-1,1):
        g.box(k*78,265,151,288,13,g.wall,5)
        for i in range(1,5):g.rod((k*i*31,134),(k*i*31,398),1.6,14,bronze if red else steel)
        for i in range(5):
            for j in range(7):
                if i<2 and j in (2,3):continue
                g.dot(k*(17+i*30),149+j*39,16,6.2,5.8,rim,10)
        g.rod((k*5,123),(k*5,406),3,17,gold)
        g.dot(k*34,277,20,20,8,bronze)
        g.dot(k*34,277,28,9,7,rim)
        g.ring(k*34,255,19,4,33,rim)
        for x,w,m in [(165,6,rim),(190,17,g.wall),(213,6,rim),(249,4,gold)]:
            g.rod((k*x,112),(k*x,623),w,16,m)
        g.rod((k*185,126),(k*185,604),3,32,gold)
        for y in (128,149,394,425,518,547):
            g.box(k*191,y,59,12,35,gold)
        g.box(k*188,112,94,29,31,bronze)
    for y,w in [(105,575),(123,515),(409,352),(435,490),(531,552)]:
        g.box(0,y,w,14,23,gold,4,-16)
    g.box(0,481,277,67,13,teal if red else steel,6)
    for k in (-1,1):
        g.blade([(k*21,481,.2,20),(k*52,493,7,24),(k*94,489,4,23),
                 (k*131,501,.1,17)],gold,pale)
        g.blade([(k*24,471,.2,21),(k*59,470,5,23),(k*102,479,.1,20)],gold,rim)
        g.dot(k*115,470,20,4.5,4,gold,12)
    g.ring(0,481,21,4,20,rim)
    g.dot(0,481,23,16,10,g.gem)
    # The lower roof springs from the piers, the upper roof lies on the face.
    g.box(0,612,468,141,17,g.wall,6,-25)
    for i in range(-3,4):
        x=i*61
        g.box(x,620,44,103,23,dark)
        for j in (-1,0,1):g.rod((x+j*11,576),(x+j*11,662),2.7,27,light if red else teal)
        g.rod((x-22,622),(x+22,622),2.5,30,rim)
    for i in range(-4,4):g.rod((i*61+30,536),(i*61+30,675),6,33,gold)
    brackets(g,557,354,61,39,65,8)
    roof(g,557,354,61,41)
    brackets(g,692,325,81,47,61,8)
    roof(g,692,325,81,52)
    g.box(0,650,111,42,49,gold)
    g.box(0,650,98,32,52,teal if red else blackwood)
    for k in [-1,0,1]:
        g.blade([(k*26-10,650,.1,55),(k*26,650,8,59),(k*26+10,650,.1,55)],rim,pale)
    if red:
        for k in [-1,1]:lantern(g,k*258,638,42,18)
    g.end('九宫 · 跨沿宫门',meridian)['门钉']=62

def lions(p,red):
    g=Work(p,red)
    # Work in the tangent plane of each jamb. Scale the ellipsoids before
    # wrapping them, so projecting features follow the cylinder normals.
    for k in (-1,1):
        x,y=k*361,320
        g.box(x,y-3,207,218,2,g.brick,8,-29)
        for v,w in [(-112,222),(-101,211),(103,210)]:
            g.box(x,y+v,w,9,8,gold,3,-25)
        def oval(u,v,a,b,z,h,mat,n=18):
            start=len(g.verts)
            g.dot(x+u,y+v,z,a,h,mat,n)
            for i in range(start,len(g.verts)):
                X,V,Z=g.verts[i]
                g.verts[i]=(X,(V-(y+v)*.001)*b/a+(y+v)*.001,Z)
        def tuft(path,mat=gold,edge_mat=rim):
            g.blade([(x+t*u,y+v,r,h) for u,v,r,h in path],mat,edge_mat,bronze,.62)
        # Open jaws, a deep-set mouth and a split beard.
        oval(0,-2,88,95,6,14,dark,28)
        oval(0,-5,77,87,11,17,bronze,24)
        oval(0,17,56,54,23,19,roofgold,24)
        oval(0,-33,43,37,31,11,dark,24)
        oval(0,-49,19,8,42,4,redwood)
        mane=roofgold if red else steel
        for t in (-1,1):
            # Flame locks turn outward from the crown and down the jaw.
            for locks in [
                [(4,48,5,28),(26,72,18,33),(52,78,13,27),(74,94,.2,12)],
                [(35,43,8,23),(70,62,21,26),(88,62,10,20),(101,75,.2,9)],
                [(53,24,5,24),(76,35,16,29),(94,30,9,22),(105,40,.2,9)],
                [(46,5,4,28),(73,11,15,30),(95,-5,7,20),(105,5,.2,8)],
                [(39,-4,3,30),(64,-19,18,33),(83,-34,9,25),(99,-29,.2,10)],
                [(42,-21,7,25),(56,-42,15,29),(78,-61,.1,11)],
                [(28,-49,3,27),(39,-68,12,29),(56,-81,.1,12)],
                [(6,-57,3,27),(21,-77,12,30),(24,-95,.1,13)]]:
                tuft(locks,mane,rim)
                tuft([(a,b,r*.22,h+1) for a,b,r,h in locks],gold,pale)
            tuft([(45,30,1,34),(58,51,11,39),(76,59,4,33),(80,43,.2,22)],gold,pale)
            tuft([(7,42,1,39),(15,67,10,44),(14,86,3,29),(28,92,.1,16)],gold,pale)
            # Swept brow over a recessed, slanted eye.
            oval(t*26,13,20,12,39,7,dark)
            oval(t*24,12,10,8,46,4,light)
            oval(t*22,12,5.6,7,50,3,jet)
            oval(t*20,14,1.6,1.6,53,1,pearl,10)
            tuft([(5,13,1,45),(20,24,10,55),(42,35,12,51),(62,31,6,40),(72,44,.2,27)],gold,pale)
            tuft([(8,6,.2,42),(25,1,4,48),(43,12,4,43),(54,19,.1,33)],gold,rim)
            tuft([(0,17,.1,41),(13,40,5,47),(35,54,.1,38)],bronze,rim)
            tuft([(39,0,1,42),(59,-11,9,42),(80,-13,.1,30)],gold,rim)
            tuft([(44,-3,.1,40),(50,-26,9,42),(45,-51,.1,28)],roofgold,gold)
            tuft([(4,-59,1,38),(24,-57,6,42),(39,-40,1,40)],gold,pale)
            tuft([(27,-22,1,47),(30,-30,6.6,56),(23,-50,.1,48)],pearl,pale)
            tuft([(35,-46,.3,43),(36,-40,3,46),(34,-34,.1,46)],pearl,pale)
            oval(t*16,-16,19,14,46,11,gold)
            for u,v in [(16,-16),(22,-19),(14,-22)]:oval(t*u,v,1.7,1.6,56,1.2,bronze,8)
            tuft([(16,-22,.2,53),(35,-12,4.5,52),(54,-2,3,43),(66,-6,.1,39)],pale,rim)
            tuft([(7,-23,1,48),(10,-27,4,51),(11,-31,2,50)],pearl,rim)
            tuft([(2,-23,.5,50),(3,-27,3,51),(3,-30,2,49)],pearl,pale)
        oval(0,6,11,20,44,9,gold)
        oval(0,-5,17,9,54,8,bronze)
        for t in (-1,1):
            oval(9*t,-5,4.8,3,61,2,jet,12)
            tuft([(1,-12,1,60),(12,-9,1.5,62),(17,-3,.1,55)],rim,pale)
        tuft([(0,-59,2,42),(0,-73,10,41),(0,-98,.1,15)],gold,pale)
        tuft([(0,38,1,43),(0,61,10,49),(0,93,.1,30)],gold,pale)
    g.end('九宫 · 镇门石狮',meridian)['狮首']=2

def waist(p,red):
    g=Work(p,red)
    pitch=(806*tau-540)/40
    for i in range(40):
        u=270+pitch*(i+.5)
        for j in range(3):
            x=u+pitch*.5*(j%2)
            g.box(x,173+40*j,pitch-5,36,4,g.brick,4,-3)
        g.box(u,276,pitch+1,10,5,bronze,2,-4)
        g.box(u,294,pitch*.58,31,6,g.brick,3,-3)
        g.box(u,312,pitch*.66,7,8,rim,2,-2)
        if i%5!=2:
            g.box(u,295,9,16,7,dark,1)
            if i%5==0:
                g.box(u,213,27,52,5,bronze,3)
                g.box(u,213,14,43,7,dark,3)
            continue
        # Broad watchtowers alternate with narrower signal turrets.
        wide=(i//5)%4 in (0,3)
        f=1 if wide else .76
        def pt(x,y):return u+x*f,y
        g.box(u,210,194*f,125,6,g.wall,4,-3)
        g.box(u,212,155*f,110,7,teal if red else ink,3)
        for k in (-1,1):
            g.box(u+k*78*f,205,10,91,10,gold,2)
            g.box(u+k*94*f,206,8,88,9,bronze,2)
            g.box(u+k*78*f,236,20,10,11,rim,2)
        for j in (-1,0,1) if wide else (0,):
            a=u+j*44
            g.box(a,203,32,70,9,dark,3)
            g.box(a,204,19,48,10,redwood if red else steel,2)
            for k in (-1,1):g.rod((a+k*7,179),(a+k*7,228),1.5,11,gold)
            g.rod((a-11,209),(a+11,209),1.5,11,gold)
        for v,w in [(153,222),(165,205),(242,177)]:g.box(u,v,w*f,7,10,gold)
        def eave(t):return 252+15*abs(t)**3
        lip=[pt(i*6,eave(i/20)) for i in range(-20,21)]
        ridge=[pt(0,310),pt(-34,305),pt(-110,269)]
        g.plate(lip+[pt(110,269),pt(34,305)]+ridge,9,g.tile,edge,3,7,straight=True)
        g.line(lip,[.2,3.2,3.2,.2],12,pale)
        for j in range(-5,6):
            g.rod(pt(j*10,306-3*abs(j)),pt(j*18,eave(j*.15)),1.8,11,gold)
        for k in (-1,1):
            g.wash([pt(0,310),pt(k*33,307),pt(k*44,301),pt(k*56,318)],[3,3,2,.2],12,gold)
            g.wash([pt(k*35,304),pt(k*61,280),pt(k*108,253),pt(k*137,283)],[2,3,3,.2],12,gold)
    def wrap(x,y,z):
        a=x/806
        return ((.806+z*.001)*sin(a),-(.806+z*.001)*cos(a),y*.001)
    g.end('腰纹 · 九宫城垣',wrap)['城楼']=8

def flanks(p,red):
    g=Work(p,red)
    for k in (-1,1):
        def pt(a,r):return k*r*cos(a),r*sin(a)
        def arc(a,b,r,w,z,mat):
            g.line([pt(a+(b-a)*i/64,r) for i in range(65)],w,z,mat)
        # A crenellated outer rampart and a narrow inner arcade.
        for i in range(23):
            a=-1.14+i*.1
            g.flat([pt(a,644),pt(a+.098,644),pt(a+.098,690),pt(a,690)],13,g.brick)
            g.flat([pt(a+.02,683),pt(a+.08,683),pt(a+.08,716),pt(a+.02,716)],16,g.wall)
            g.line([pt(a+.014,717),pt(a+.086,717)],3.4,18,rim)
        for r,w in [(644,5),(688,4)]:arc(-1.14,1.156,r,w,19,gold)
        arc(-1.22,1.17,504,4,12,gold)
        for j in (-1,1):
            for direction in (-1,1):
                def corner(t,r):
                    return pt(j*(pi/4+direction*t),r)
                steps=[(.11,542),(.27,542),(.27,612),(.166,612),
                       (.166,573),(.219,573),(.219,590)]
                for a,b in zip(steps,steps[1:]):
                    g.rod(corner(*a),corner(*b),4.2,15,gold)
                g.dot(*corner(.22,590),17,6,4,pale,10)
                g.wash([corner(.25,521),corner(.37,512),corner(.37,546),corner(.407,595)],
                       [.2,6,5,.3],18,rim)
            x,y=pt(j*pi/4,596)
            for w,h,z,m in [(88,91,28,bronze),(78,81,35,rim),(67,70,40,g.wall),(44,49,46,gold)]:
                g.flat([(x-w,y),(x,y+h),(x+w,y),(x,y-h)],z,m,5)
            g.dot(x,y,48,30,17,g.gem,20)
            g.dot(x-6,y+9,64,5,2,pearl)
            for u in (-1,1):g.dot(x+u*55,y,44,5,5,gold)
        # A waisted spear head, two polished bevels and an outboard crescent.
        x=k*549
        def cut(knots,mat,shine=pale):
            g.blade([(x+k*u,v,r,h) for u,v,r,h in knots],mat,shine,bronze,.70)
        g.rod((x,-260),(x,160),11,27,bronze)
        g.rod((x-3,-253),(x-3,145),3,37,rim)
        for v in (-234,-218,68,84,103,125):
            g.box(x,v,32 if v<90 else 43,10,42,gold)
        cut([(0,-222,3,41),(0,-248,14,43),(0,-283,.2,31)],gold)
        cut([(0,106,6,39),(0,151,37,52),(0,190,31,53),(0,249,11,49),(0,302,.1,31)],steel if not red else bronze,rim)
        for t in (-1,1):
            cut([(t*3,121,.3,49),(t*19,156,13,55),(t*16,189,11,55),(t*6,243,5,51),
                 (0,300,.1,32)],pearl,pale)
        cut([(0,120,2,50),(0,156,8,59),(0,205,6,58),(0,281,.1,39)],gold,rim)
        cut([(10,128,2,45),(46,114,15,50),(73,141,16,53),(77,185,9,46),
             (57,228,.2,34)],gold)
        cut([(41,111,1,54),(71,134,6,57),(82,175,4,49),(62,219,.2,38)],pearl,pale)
        cut([(54,124,2,47),(55,146,6,51),(45,165,.2,43)],gold)
        g.dot(x,113,48,13,8,bronze)
        g.dot(x,113,54,9,7,g.gem)
        if red:
            # Three tied strands sweep clear of the two lanterns.
            for j,knots in enumerate([
                    [(6,84,2,42),(37,60,16,48),(24,-13,11,52),(42,-72,5,49),(29,-126,.1,38)],
                    [(13,90,.5,45),(53,61,14,51),(51,12,12,49),(69,-39,6,43),(60,-79,.1,35)],
                    [(-3,89,1,39),(-24,40,9,46),(-17,-11,8,46),(-33,-81,.1,37)]]):
                cut(knots,scarlet if j!=1 else redwood,rim)
                cut([(u,v,max(.1,w*.17),h+2) for u,v,w,h in knots],gold,pale)
            g.rod((x,-103),(x+k*48,-103),3,42,gold)
            lantern(g,x+k*48,-147,55,22)
            for i in range(5):
                g.rod((x-9,-186+i*15),(x+9,-177+i*15),2.5,38,gold)
        else:
            flag(g,k*545,-105,k,179,43)
            cut([(6,38,1,50),(39,9,10,53),(81,1,6,49),(98,-18,.1,42)],redwood,gold)
            cut([(10,23,1,47),(41,-6,8,48),(71,-15,4,45),(77,-40,.1,38)],teal,rim)
            # Chased boss, double rim and flush rivets on a blackened shield.
            x=k*564
            for w,h,z,m in [(79,92,40,bronze),(74,88,46,gold),(65,78,50,steel),(54,68,53,blackwood)]:
                cy=-137
                g.flat([(x-w,cy+h*.58),(x,cy+h),(x+w,cy+h*.58),(x+w*.8,cy-h*.37),
                        (x+w*.36,cy-h*.78),(x,cy-h),(x-w*.36,cy-h*.78),(x-w*.8,cy-h*.37)],z,m)
            cut([(0,-62,.2,56),(0,-127,21,70),(0,-204,.3,56)],gold,pale)
            for t in (-1,1):
                cut([(t*48,-103,.3,56),(t*35,-128,8,62),(t*11,-174,.2,57)],steel,rim)
                for u,v in [(57,-92),(56,-118),(50,-148),(44,-169),(27,-189)]:
                    g.dot(x+t*u,v,51,3.1,3,rim,10)
            g.dot(x,-127,69,12,6,bronze)
            g.dot(x,-127,73,8,6,g.gem,12)
    g.end('九宫 · 玉角与仪仗')['四隅']=4

def update():
    bpy.ops.object.select_all(action='DESELECT')
    for red in (True,False):
        title,glyph=('丹阙','仕') if red else ('玄关','士')
        tag=('朱' if red else '墨')+' · '+glyph+' | '+title
        p=next((o for o in s.objects if o.get('guard_study') and o.get('纹样')==title),None)
        if not p:
            c=bpy.data.collections.new(tag)
            s.collection.children.link(c)
            p=bpy.data.objects.new(tag,None)
            c.objects.link(p)
            p.empty_display_type='CIRCLE'
            p.empty_display_size=.82
            p['guard_study']=True
            p['纹样']=title
            p['直径_mm']=32.8
            p.location=(X if red else X+step,Y,0)
            src=next(o for o in s.objects if o.get('river_study') and ('朱' in o.name)==red)
            for o in src.children:
                if o.name.startswith(('漆胎','字心','山河纹座')):
                    q=o.copy()
                    q.data=o.data.copy()
                    q.name=q.name.replace('山河纹座','禁卫纹座')
                    c.objects.link(q)
                    q.parent=p
            base['letter'](p,red,glyph)
        for child in list(p.children):
            if child.get('禁卫'):bpy.data.objects.remove(child,do_unlink=True)
        hall(p,red)
        door(p,red)
        lions(p,red)
        flanks(p,red)
        waist(p,red)
    def camera(prefix,name,target,offset,lens):
        cam=next((o for o in s.objects if o.type=='CAMERA' and o.name.startswith(prefix)),None)
        if cam is None:
            cam=bpy.data.objects.new(prefix+' · '+name,bpy.data.cameras.new(name))
            s.camera.users_collection[0].objects.link(cam)
        cam.location=Vector(target)+Vector(offset)
        cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
        cam.data.lens=lens
        return cam
    center=X+step/2
    s.camera=camera('32','九宫禁卫',(center,Y,.31),(.06,-7.35,9.15),107)
    camera('33','九宫俯瞰',(center,Y,.34),(0,-1.9,10.7),99)
    camera('34','宫门横览',(center,Y-.18,.295),(0,-10,3.55),97)
    camera('35','丹阙',(X,Y-.593,.354),(-1.02,-4.6,2.53),130)
    camera('36','玄关',(X+step,Y-.593,.354),(1.02,-4.6,2.53),130)
    camera('37','镇门金狮',(X-.364,Y-.78,.318),(-1.62,-3.7,.77),240)
    camera('38','重檐叠拱',(X+step,Y+.544,.51),(0,-1.05,4.2),160)
    camera('39','玄甲长戟',(X+step+.551,Y+.008,.51),(.10,-1.53,4.16),183)
    s.render.resolution_x,s.render.resolution_y=1720,1024
    bpy.context.view_layer.objects.active=None
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)
if __name__=='__main__':update()

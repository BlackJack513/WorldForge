"""Sixth study. A galloping horse and a continuous chased landscape.
Design coordinates are 1/1000 of a Blender unit, measured from the lacquer face.
"""
import bpy,runpy,math
from pathlib import Path
from math import sin,cos,tau,pi,atan2,sqrt,hypot,exp
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt
import numpy as np

root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
lib=runpy.run_path(str(root/'source'/'dragons.py'))
Mesh,Carving,cut,smooth,metal=[lib[k] for k in ('Mesh','Carving','cut','smooth','newmetal')]
sweep=runpy.run_path(str(root/'source'/'clouds.py'))['swept']
m=bpy.data.materials
gold,pale,edge,jet,pearl,shade=[m[x] for x in ('花丝 | 赤金','棋字 | 香槟金','边口 | 旧金','龙睛 | 玄晶','龙牙 | 月白金','嵌槽 | 焦茶')]
chestnut=metal('赤兔 · 火铜',(.89,.253,.052),.62,.32)
redgold=metal('赤兔 · 红金',(1,.48,.13),.69,.315)
umber=metal('赤兔 · 绛栗',(.27,.043,.012),.54,.32)
smoke=metal('乌骓 · 玄铁',(.043,.065,.09),.55,.29)
steel=metal('乌骓 · 青银',(.32,.45,.51),.64,.32)
electrum=metal('乌骓 · 淡金',(.91,.733,.43),.66,.31)
raven=metal('乌骓 · 乌金',(.012,.023,.04),.34,.32)
saddle=metal('缰辔 · 乌皮',(.042,.012,.008),.18,.34)
bronze=metal('缰辔 · 古铜',(.52,.195,.041),.68,.33)
Z=488
Y=-2.76
def bump(x,y,a,b,w,h):
    return exp(-((x-a)/w)**2-((y-b)/h)**2)

class Medallion(Carving):
    def __init__(self,parent):
        super().__init__(1,True)
        self.parent=parent
    def xyz(self,x,y,z):
        return x*.001,y*.001,(Z+z)*.001
    def save(self,name):
        # The centre of the barrel follows the tangent. A gentle bend
        # at the feet and tail leaves the head and spine largely undistorted.
        g=Mesh()
        g.mats,g.ids,g.faces=self.mats,self.ids,self.faces
        for x,y,z in self.verts:
            if name=='马首与短鬃':
                x+=max(0,x-.09)*.11
                y-=min(.012,max(0,y)*.15)+max(0,x-.127)*.32
                if x>.12:y+=min(1,(x-.12)/.025)*(y-.052)*.23
            a=(.075-1.21*x)/.61
            r=.61+y+min(.018,.5*x*x)*max(0,1-abs(y)*8)
            if name=='马首与短鬃':
                r-=.008*min(1,max(0,y/.086))
            g.verts.append((-r*sin(a),r*cos(a),z))
        o=g.finish(name,self.parent)
        o['horse_relief']=True
    def blade(self,pts,mat=gold,light=pale,side=bronze,r=.78):
        cut(self,pts,mat,light,side,r,6)
    def wire(self,p,w,z,d,mat,n=12):
        self.brush(p,w,z,d,mat,n)
    def plate(self,path,height,mat,side,bevel=12,step=12,base=-2,straight=False):
        # Constrained triangulation preserves the drawn silhouette. Near-edge
        # samples round the lip while the interior follows a muscle height field.
        boundary=np.array(path if straight else smooth(path,12)[:-1],dtype=float)
        v=np.roll(boundary,-1,axis=0)
        if np.sum(boundary[:,0]*v[:,1]-v[:,0]*boundary[:,1])<0:
            boundary=boundary[::-1].copy()
        tang=np.roll(boundary,-1,axis=0)-np.roll(boundary,1,axis=0)
        normal=np.stack((-tang[:,1],tang[:,0]),axis=1)/np.maximum(np.linalg.norm(tang,axis=1)[:,None],.001)
        lo,hi=boundary.min(0),boundary.max(0)
        xx,yy=np.meshgrid(np.arange(lo[0],hi[0],step),np.arange(lo[1],hi[1],step*.866))
        xx[::2]+=step/2
        pts=np.vstack([boundary,boundary+normal*bevel*.24,boundary+normal*bevel*.84,
                       np.stack([xx.ravel(),yy.ravel()],axis=1)])
        n=len(boundary)
        verts,edges,faces,*_=delaunay_2d_cdt([Vector(p) for p in pts],[(i,(i+1)%n) for i in range(n)],[],1,.003,False)
        ids=sorted({v for f in faces for v in f})
        v2=np.array([tuple(verts[i]) for i in ids])
        # Exact distances to the boundary segments.
        dist=np.full(len(v2),1e8)
        for a,b in zip(boundary,np.roll(boundary,-1,axis=0)):
            u,v=b-a
            x,y=v2[:,0]-a[0],v2[:,1]-a[1]
            t=np.clip((x*u+y*v)/max(1e-6,u*u+v*v),0,1)
            dist=np.minimum(dist,(x-t*u)**2+(y-t*v)**2)
        lip=np.sqrt(np.maximum(0,1-(1-np.minimum(1,np.sqrt(dist)/bevel))**2))
        lookup={}
        rim=set()
        for i,(x,y),f in zip(ids,v2,lip):
            h=height(x,y) if callable(height) else height
            lookup[i]=len(self.verts)
            self.verts.append(self.xyz(x,y,h-min(h-base,bevel*.88)*(1-f)))
            self.verts.append(self.xyz(x,y,base))
        for f in faces:
            q=tuple(lookup[i] for i in f)
            self.face(q[::self.mirror],mat)
            self.face(tuple(i+1 for i in reversed(q))[::self.mirror],side)
            for i,j in zip(q,q[1:]+q[:1]):
                if (j,i) in rim:rim.remove((j,i))
                else:rim.add((i,j))
        for i,j in rim:self.face((i,i+1,j+1,j)[::self.mirror],side)

def portrait(parent,red,gem):
    # One profile, with a warm and a cool metal finish.
    coat=metal('奔马 · 金铜',(1,.58,.195),.68,.31) if red else metal('奔马 · 银青',(.61,.775,.82),.72,.32)
    glint=pearl if red else metal('奔马 · 霜银',(.90,.968,1),.66,.29)
    mid=chestnut if red else steel
    low=umber if red else smoke
    g=Medallion(parent)
    def plate(p,h,mat=coat,b=6,wall=low):
        g.plate(p,h,mat,wall,b,4)
    # Gallop, extended far legs. Drawn behind the shoulder and haunch.
    plate([(60,6),(108,6),(115,-22),(142,-28),
        (166,-33),(194,-27),(208,-39),(213,-42),(221,-40),(227,-41),
        (235,-39),(249,-47),(250,-56),(238,-64),(226,-60),(218,-53),
        (185,-50),(158,-56),(136,-52),(106,-47),(80,-48),(59,-37),
        (46,-31),(39,-2),(60,6)],17,mid)
    plate([(-50,12),(-68,47),(-101,18),(-120,-14),(-133,-36),(-151,-40),(-181,-40),
        (-194,-39),(-191,-52),(-205,-59),(-222,-68),(-236,-75),(-251,-77),
        (-261,-77),(-271,-81),(-280,-94),(-267,-97),(-252,-96),(-244,-89),
        (-223,-85),(-197,-77),(-176,-61),(-137,-60),(-111,-58),(-91,-45),
        (-62,-28),(-50,-9),(-50,12)],18,mid)
    g.blade([(105,-32,.5,18),(129,-38,5,23),(169,-38,3,21),(213,-47,.2,17)],coat,glint)
    g.blade([(-172,-49,1,19),(-204,-70,3,22),(-248,-83,.2,17)],coat,glint)
    plate([(225,-42),(233,-40),(242,-43),(254,-52),(253,-56),(250,-61),(247,-63),
           (234,-61),(226,-57),(221,-54),(220,-51),(222,-46),(225,-42)],21,low,3)
    plate([(-249,-78),(-257,-74),(-271,-77),(-282,-85),(-283,-89),(-281,-94),(-276,-97),
           (-265,-98),(-255,-94),(-245,-88),(-245,-85),(-246,-80),(-249,-78)],22,low,3)
    g.wire([(225,-42),(225,-44),(218,-50),(221,-54)],2,22,2,pale)
    g.wire([(-250,-77),(-246,-80),(-244,-84),(-245,-89)],2,23,2,pale)
    # Long tail streams from the dock. Each lock returns to a common root.
    for strand in [
        [(-100,18,5,21),(-150,46,18,29),(-199,43,19,28),(-248,41,12,23),(-309,80,.4,8)],
        [(-105,21,4,26),(-158,33,21,37),(-218,14,19,31),(-278,25,11,24),(-338,55,.4,8)],
        [(-116,21,2,29),(-173,9,12,28),(-215,-9,9,22),(-281,-6,.4,11)]]:
        g.blade(strand,mid,coat,low,.63)
    g.blade([(-124,32,.5,27),(-162,62,5,27),(-211,56,5,27),(-269,68,.3,8)],gold,glint)
    for lift in (0,12):
        g.wire([(-115,26),(-165,54+lift),(-196,-27+lift),(-313,26+lift)],
               [.3,2,2,.2],[21,37,30,24,11],2,glint,24)
    g.save('飞尾与远蹄')
    g=Medallion(parent)
    # Shoulder and croup form two domes joined by the barrel.
    def barrel(x,y):
        return (20+27*bump(x,y,-84,9,37,37)+23*bump(x,y,57,-3,41,44)
                +14*bump(x,y,-11,-24,55,29)+5*bump(x,y,-14,-40,54,9))
    plate([(-125,3),(-123,37),(-96,55),(-58,42),(-20,30),(6,23),(32,40),
        (56,56),(88,36),(94,3),(99,-26),(75,-48),(43,-50),
        (4,-63),(-33,-51),(-62,-40),(-104,-41),(-125,-30),(-125,3)],barrel,coat,12)
    # Stifle, hock, fetlock and trailing hoof.
    def nearleg(x,y):
        return (25+21*bump(x,y,-79,2,41,45)+15*bump(x-.48*y,y,-61,-25,17,35)
                +9*bump(x,y,-105,-47,26,12)+7*bump(x,y,-145,-59,11,10))
    plate([(-110,23),(-80,54),(-36,15),(-53,-28),(-63,-52),(-98,-67),(-128,-69),
        (-145,-86),(-160,-104),(-170,-110),(-172,-116),(-177,-125),(-200,-123),
        (-198,-114),(-190,-103),(-183,-101),(-167,-87),(-154,-67),(-149,-56),
        (-143,-46),(-121,-55),(-107,-30),(-102,-15),(-124,6),(-104,24)],nearleg,coat,8)
    g.blade([(-107,21,.2,42),(-87,27,4,47),(-63,12,4,49),(-54,-19,.3,39)],glint,pearl,mid)
    g.blade([(-57,-16,.2,42),(-73,-34,4,52),(-95,-50,3,40),(-138,-60,.2,32)],mid,coat,low)
    g.blade([(-123,-62,.2,33),(-145,-62,2,34),(-171,-100,.3,26)],glint,pale,mid)
    g.blade([(-43,-32,.5,30),(1,-47,3,37),(47,-36,.3,38)],mid,gold,low)
    # The near foreleg is folded, leaving air under the chest.
    plate([(48,20),(66,32),(88,7),(96,-19),(108,-38),(145,-43),(157,-60),
        (169,-78),(127,-92),(116,-106),(108,-119),(99,-121),(80,-117),
        (88,-103),(100,-98),(106,-98),(117,-86),(129,-78),(134,-69),
        (88,-63),(60,-55),(48,-34),(38,-18),(31,5),(48,20)],
        lambda x,y:26+22*bump(x,y,66,-12,29,36)+10*bump(x,y+.3*x,104,-18,36,13)+6*bump(x,y,146,-64,13,14),coat,8)
    g.blade([(51,12,.3,42),(54,-18,4,50),(76,-43,4,42),(132,-62,.2,31)],glint,pearl,mid)
    g.blade([(73,6,.5,44),(84,-19,3,47),(111,-43,3,39),(149,-61,.2,32)],mid,gold,low)
    g.blade([(148,-66,.5,32),(142,-76,3,31),(106,-106,.2,27)],glint,pale,mid)
    for x,y in [(-180,-108),(103,-102)]:
        plate([(x-5,y+5),(x-15,y+3),(x-23,y-2),(x-26,y-8),(x-25,y-11),(x-23,y-14),(x-19,y-16),
               (x-11,y-16),(x+1,y-12),(x+6,y-5),(x+2,y-1),(x,y+2),(x-5,y+5)],31,low,3)
        g.wire([(x-6,y+5),(x-1,y+2),(x+2,y),(x+6,y-6)],2.3,32,2.5,pale)
        g.blade([(x-23,y-8,.2,32),(x-14,y-5,2,34),(x-6,y-3,.2,32)],mid,gold)
    g.save('腾身与近蹄')
    g=Medallion(parent)
    cloth=m['朱方 | 枣漆' if red else '墨方 | 玄漆']
    plate([(-61,45),(-44,30),(14,33),(29,47),(39,27),(31,-9),(11,-20),
           (-28,-36),(-58,-16),(-61,45)],39,cloth,5,bronze)
    g.wire([(-58,40),(-57,-31),(27,-48),(30,39)],4,40,5,gold,25)
    g.wire([(-51,49),(-40,32),(11,26),(27,51)],6,45,6,gold)
    g.wire([(-38,33),(-36,1),(3,-13),(14,33)],3,40,4,pale)
    g.dot(-14,17,42,11,7,gold,16)
    g.dot(-14,17,47,7,5,gem,16)
    for x,y in smooth([(-51,30),(-45,-24),(16,-33),(24,28)],12)[1:-1]:
        g.dot(x,y,43,2.2,2.6,glint,8)
    g.wire([(28,33),(37,9),(36,-24),(26,-52)],4,[37,42,44,35],4,low)
    g.wire([(28,33),(37,9),(36,-24),(26,-52)],1.5,[41,46,48,39],2,pale)
    for x,y in [(-49,46),(25,48)]:g.dot(x,y,49,6,4,glint)
    g.save('金鞍与鞯')
    g=Medallion(parent)
    # Short, coherent mane swept away from the poll.
    for locks in [
        [(111,87,2,28),(72,96,12,33),(36,87,10,27),(-8,99,.2,11)],
        [(88,84,4,29),(50,76,14,32),(3,73,10,25),(-40,90,.3,10)],
        [(80,73,3,33),(43,58,12,31),(9,53,9,24),(-25,63,.2,12)]]:
        g.blade(locks,mid,coat,low,.67)
    g.blade([(108,94,.2,32),(68,108,4,34),(29,102,.2,14)],gold,glint)
    g.wire([(99,95),(57,115),(43,69),(-20,82)],[.3,2.2,2,.3],[33,36,30,15],2,glint)
    g.wire([(79,74),(42,63),(29,44),(-14,61)],[.3,1.7,2,.3],[34,34,25,15],2,glint)
    # Arched neck, two ears, jowl and tapering muzzle.
    plate([(24,32),(46,57),(58,97),(114,94),(141,91),(152,54),(123,46),
        (107,39),(121,-9),(83,-21),(58,-21),(37,-2),(24,32)],
        lambda x,y:31+13*bump(x,y,90,56,31,52),coat,9)
    g.blade([(59,6,.2,38),(72,51,6,46),(105,86,.2,42)],mid,gold,low,.45)
    g.blade([(98,54,.2,44),(93,26,4,44),(80,-4,.3,44)],glint,pearl,mid)
    g.blade([(114,87,5,40),(128,105,8,42),(131,116,.3,34)],mid,glint,low)
    g.blade([(110,83,6,45),(108,104,9,46),(86,122,.3,39)],coat,glint,low)
    g.blade([(109,91,.3,47),(105,106,3,48),(92,118,.2,42)],low,mid)
    plate([(100,75),(104,100),(132,104),(149,86),(165,71),(183,63),(193,57),
        (203,48),(195,25),(183,22),(168,19),(153,44),(139,40),
        (115,26),(94,43),(100,75)],
        lambda x,y:39+16*bump(x,y,124,67,22,19)+6*bump(x,y,172,50,27,17),coat,7)
    g.blade([(111,83,.2,51),(135,82,5,57),(153,69,.2,48)],glint,pearl,bronze)
    g.blade([(125,76,.2,54),(139,74,5.8,57),(149,68,.2,49)],jet,low,mid)
    g.dot(139,74,57,3.9,3,jet)
    g.dot(140,75,60,1.4,1,pearl)
    g.blade([(177,47,.3,46),(185,51,4,48),(191,46,.3,43)],jet,low)
    g.blade([(161,44,.2,45),(178,36,2,48),(194,39,.2,42)],low,mid)
    g.blade([(121,94,.4,47),(138,99,6,48),(159,86,.2,34)],mid,glint)
    # A thin gilded cheek piece and stone clasp.
    g.wire([(113,91),(109,57),(133,56),(165,44)],3.1,[48,55,47],3,bronze)
    g.wire([(113,91),(109,57),(133,56),(165,44)],1.5,[51,58,50],2,gold)
    g.wire([(170,68),(167,60),(164,50),(160,38)],3,46,3,gold)
    g.dot(120,61,56,9,5,gold)
    g.dot(120,61,61,5.5,4,gem)
    g.wire([(166,41),(140,20),(92,14),(28,49)],3,[46,31,40,50,52],3,bronze,26)
    g.wire([(166,41),(140,20),(92,14),(28,49)],1.4,[49,34,43,53,55],2,pale,26)
    g.dot(165,41,49,6,5,gold)
    g.dot(165,41,53,3,3,low)
    g.save('马首与短鬃')

def frontier(parent,red):
    # A continuous miniature landscape in face coordinates. Mountain bases
    # follow the rim. Architecture, sails and the pine keep the vertical.
    warm=metal('关山 · 铜霞',(.66,.219,.048),.66,.32)
    cool=metal('关山 · 石青',(.075,.30,.355),.58,.34)
    deep=metal('关山 · 烟岚',(.035,.115,.151),.55,.345)
    ink=metal('关山 · 绛霞',(.178,.023,.008),.58,.39) if red else deep
    rock=metal('关山 · 秋赭',(.51,.148,.029),.61,.37) if red else cool
    lit=redgold if red else steel
    dark=m['朱方 | 枣漆' if red else '墨方 | 玄漆']
    g=Medallion(parent)
    def begin():
        nonlocal g
        g=Medallion(parent)
    def end(name):
        o=g.finish(name,parent)
        radii=[v.co.xy.length for v in o.data.vertices]
        print(name,round(min(radii),3),round(max(radii),3))
        o['scenery']=True
        begin()
    def line(p,w=3,z=18,mat=gold):
        g.stroke(p,w,z,3.5,mat)
    def brush(p,w,z=18,mat=gold):
        g.wire(p,w,z,4,mat,16)
    def panel(p,h,mat,b=3):
        g.plate(p,h,mat,edge,b,9,straight=True)
    # Hand-drawn spurs. The different shoulder widths of each ridge
    # determine its profile and the fall of its fluted, lit face.
    def ridge(top,foot,h,mat,spurs):
        skyline=smooth(top,8)
        underside=smooth(foot,8)
        def fold(x,y):
            return 7*sin(x*.048+y*.021)+3.2*sin(x*.095-y*.083)
        def surface(x,y):
            p=x+fold(x,y)
            return h+sum(8*bump(p,y,u+.22*(v-y),v-65,w,80) for u,v,w in spurs)+1.5*sin(.15*p-.04*y)
        g.plate(skyline+underside[1:-1],surface,mat,edge,6,6,straight=True)
        g.stroke(skyline,[.3,2.8,3.3,3,2.5,.4],[surface(x,y)-1 for x,y in skyline],3,gold)
        # Lay short chased strokes on alternating faces of each spur.
        outline=np.array(skyline+underside[1:-1])
        def inside(x,y):
            xx,yy=outline.T
            xx1,yy1=np.roll(xx,-1),np.roll(yy,-1)
            use=(yy>y)!=(yy1>y)
            crosses=xx[use]+(xx1[use]-xx[use])*(y-yy[use])/(yy1[use]-yy[use])
            return np.sum(crosses>x)%2 and np.min(abs(crosses-x))>4
        for i,(u,v,w) in enumerate(spurs):
            sign=1 if u<0 else -1
            for j in range(3):
                points=[]
                span=(65+23*cos(i+u)+7*j)*(1-.12*j)
                for k in range(8):
                    t=k/7
                    y=v-12-10*j-t*span
                    x=u+sign*(.21*span*t+j*6+sin(5*t+u)*5+3*sin(6*t+j))
                    if not 481<hypot(x,y)<720 or not inside(x,y):
                        if points:break
                        continue
                    width=(.25+(3.6-j*.8)*sin(pi*t)**.7)
                    points.append((x,y,width,surface(x,y)+2.8))
                if len(points)>2:
                    points[0]=(*points[0][:2],.25,points[0][3]-2)
                    points[-1]=(*points[-1][:2],.25,points[-1][3]-2)
                    g.blade(points,lit if j!=1 else ink,gold if j==0 else lit,edge,.78)

    ridge([(-716,72),(-696,158),(-672,135),(-660,215),
           (-639,333),(-625,309),(-609,291),
           (-589,275),(-585,405),(-565,415),
           (-542,427),(-548,319),(-508,331),
           (-471,350),(-493,293),(-443,215)],
          [(-443,215),(-492,136),(-501,59),(-514,-90),
           (-551,-167),(-639,-135),(-686,-138),
           (-710,-43),(-712,7),(-716,72)],9,ink,[(-564,412,35),(-632,292,24),(-500,327,23)])
    ridge([(-722,14),(-707,130),(-673,70),(-652,146),
           (-639,185),(-620,125),(-603,201),
           (-582,302),(-560,230),(-553,181),
           (-535,109),(-521,215),(-478,67)],
          [(-478,67),(-506,-9),(-487,-54),(-534,-137),
           (-608,-176),(-678,-188),(-702,-111),
           (-711,-65),(-715,-27),(-722,14)],17,rock,[(-583,246,28),(-522,151,22)])
    ridge([(417,251),(465,320),(441,374),(487,355),
           (507,342),(498,443),(523,457),
           (551,474),(534,319),(571,369),
           (601,400),(584,287),(610,281),
           (658,350),(639,219),(683,201),
           (704,172),(702,113),(714,83)],
          [(714,83),(719,-65),(667,-155),(640,-166),
           (577,-179),(533,-131),(502,-111),
           (502,59),(484,170),(417,251)],9,ink,[(525,453,27),(581,374,23),(626,298,21)])
    ridge([(459,161),(505,257),(497,183),(524,189),
           (548,205),(515,296),(559,308),
           (598,318),(557,170),(602,222),
           (641,247),(603,91),(647,149),
           (688,194),(678,93),(722,49)],
          [(722,49),(718,-105),(677,-203),(657,-259),
           (603,-237),(559,-191),(500,-132),
           (499,37),(496,99),(459,161)],17,rock,[(556,300,26),(609,222,23),(663,166,20)])
    # Thin banks of mist break up the planes without touching the calligraphy.
    def mist(x,y,w,z):
        for j in range(2):
            a=y-13*j
            brush([(x-w+j*25,a-4),(x-w*.32,a+27-8*j),(x+w*.28,a-13),(x+w-j*23,a+5)],
                  [.3,4-j,2,.1],z,pale if j==0 else gold)
    for x,y,w,z in [(-555,271,78,19),(-660,150,36,23),(555,340,71,18),
                    (591,161,85,25),(662,100,40,25)]:
        mist(x,y,w,z)
    end('关山 · 远岫')
    # A single sweep of rock reaches to the water on either bank.
    ridge([(-706,-127),(-662,-187),(-665,-115),(-632,-83),
           (-611,-62),(-621,-219),(-554,-154),
           (-511,-116),(-507,-323),(-445,-234),
           (-408,-210),(-444,-355),(-358,-365),
           (-310,-379),(-363,-470),(-293,-428),
           (-248,-408),(-269,-525),(-147,-541)],
          [(-147,-541),(-266,-586),(-411,-566),(-488,-504),
           (-589,-424),(-675,-316),(-706,-127)],15,ink,[(-630,-110,27),(-291,-431,22)])
    ridge([(122,-538),(199,-512),(182,-459),(234,-488),
           (260,-509),(254,-397),(298,-431),
           (339,-467),(301,-309),(362,-340),
           (414,-349),(400,-218),(447,-244),
           (493,-275),(490,-102),(549,-86),
           (594,-59),(571,-183),(607,-161),
           (642,-135),(657,105),(720,-39)],
          [(720,-39),(706,-268),(552,-422),(440,-502),
           (362,-566),(177,-556),(122,-538)],15,ink,[(342,-349,28),(435,-257,20),(294,-439,22),(229,-498,20)])
    ridge([(-550,-444),(-505,-351),(-489,-438),(-450,-429),
           (-421,-417),(-443,-343),(-399,-408),
           (-373,-451),(-389,-507),(-329,-488),
           (-279,-462),(-258,-589),(-116,-596)],
          [(-116,-596),(-208,-616),(-324,-632),(-381,-599),
           (-468,-550),(-517,-500),(-550,-444)],23,rock,[(-420,-395,28),(-318,-487,30),(-501,-408,26)])
    ridge([(142,-592),(298,-570),(239,-492),(312,-511),
           (373,-529),(377,-414),(416,-438),
           (457,-451),(419,-318),(483,-366),
           (511,-399),(518,-254),(563,-279),
           (631,-314),(586,-198),(700,-127)],
          [(700,-127),(660,-407),(430,-582),(295,-646),
           (270,-659),(178,-614),(142,-592)],23,rock,[(471,-364,27),(403,-441,29),(300,-521,30),(563,-289,30)])
    for x,y,w in [(-572,-301,38),(-314,-552,67),(274,-589,52),(432,-512,67),(576,-348,48)]:
        mist(x,y,w,30)
    end('关山 · 峡谷近景')

    # Watchtower, raised eaves, banner, and a stepped parapet on the slope.
    def parapet(path,z):
        for a,b in zip(path,path[1:]):
            x,y=a
            u,v=b
            panel([a,b,(u,v-38),(x,y-38)],z,rock)
            line([a,b],3,z+2,pale)
            n=max(1,int(hypot(u-x,v-y)/22))
            for j in range(n):
                t=(j+.25)/n
                p=x+t*(u-x)
                q=y+t*(v-y)
                panel([(p-5,q-4),(p-5,q+11),(p+6,q+11),(p+6,q-5)],z+2,gold,2)
    parapet([(-700,29),(-671,8),(-645,-61),(-611,-83)],25)
    parapet([(-561,-102),(-507,-133),(-485,-211),(-408,-280),(-397,-331),(-313,-399),(-271,-458)],27)
    panel([(-679,-155),(-662,-55),(-526,-55),(-509,-155)],33,lit)
    line([(-676,-152),(-513,-152)],4,36)
    # Recessed arched doorway.
    arch=[(-622,-149)]+[(-595-27*cos(i*pi/16),-115+27*sin(i*pi/16)) for i in range(17)]+[(-568,-149)]
    panel(arch,36,dark,2)
    line(arch,4,39,pale)
    for j in range(3):
        y=-82-j*23
        for side in [-1,1]:
            a=-595+side*36
            b=-595+side*(63+4*j)
            line([(a,y),(b,y)],1.6,34,bronze)
            u=a+side*(9 if j%2 else 19)
            line([(u,y),(u,y+16)],1.6,34,bronze)
    for y,w in [(-58,68),(17,49)]:
        panel([(-595-w,y),(-595-w,y+40),(-595+w,y+40),(-595+w,y)],35,ink)
        for i in range(-2,3):
            x=-595+i*w*.45
            line([(x,y),(x,y+41)],4.5,39,gold)
        line([(-604-w,y),(-586+w,y)],5,40,pale)
        t=y+39
        roof=[(-630-w,t+16),(-590-w,t+12),(-626,t+35),(-564,t+35),(-600+w,t+12),(-560+w,t+16)]
        lower=[(-568+w,t-5),(-595,t-11),(-622-w,t-5)]
        panel(roof+lower,41,ink,2)
        line(roof,[1,5,4,5,1],44,gold)
        eaves=smooth([roof[0],(-614-w,t-15),(-610,t-11),(-595,t-11),
                      (-580,t-11),(-576+w,t-15),roof[-1]],14)
        g.stroke(eaves,[1,4,5,4,1],46,4,pale)
        for x1,y1 in eaves[3:-2:2]:g.dot(x1,y1-4,44,3.7,4,gold,10)
        for j in range(-4,5):
            brush([(-595+j*7,t+32),(-595+j*9,t+14),(-595+j*w*.17,t+5),(-595+j*w*.244,t-7)],2.2,43,gold)
    line([(-594,88),(-594,171)],3,37)
    g.dot(-594,172,38,6,6,pale)
    g.blade([(-594,152,14,39),(-624,147,13,39),(-651,155,11,36),(-690,139,1,32)],gold,pale,edge)
    brush([(-593,-153),(-584,-233),(-477,-239),(-523,-294),
           (-566,-346),(-449,-355),(-408,-420),(-370,-476),(-401,-546),(-184,-593)],
           [18,12,9,6,2],31,gold)
    end('雄关 · 重檐城楼与山道')
    # A gnarled trunk with two windward forks and independently
    # scalloped crowns. Keep clean spaces between the branches.
    g.blade([(476,-443,.4,27),(547,-366,20,40),(561,-259,15,45),
             (625,-178,13,42),(589,-96,11,45),(603,-43,7,42),(568,63,.4,36)],bronze,pale,edge)
    g.blade([(593,-327,.2,35),(562,-359,10,40),(534,-382,4,44),(503,-390,.2,30)],gold,pale,bronze)
    brush([(500,-418),(602,-355),(494,-271),(619,-196)],[.2,4,3,.3],44)
    for x,y,a,b,w in [(555,-275,511,-205,41),(578,-225,633,-230,53),
                      (609,-158,545,-83,59),(600,-126,655,-103,43),
                      (597,-46,627,-5,61),(600,-14,557,57,70)]:
        sgn=1 if a>x else -1
        g.blade([(x,y,9,42),(x+sgn*18,y+(b-y)*.58,6,45),
                 (a-sgn*8,b-22,5,42),(a,b,1,36)],gold,pale,edge)
        g.blade([(a-sgn*8,b-22,4,41),(a-sgn*24,b-14,3,46),(a-sgn*32,b+3,.3,38)],gold,pale)
        def pt(u,v):
            return a+u*w,b+v*w*.72
        crown=smooth([pt(-1,-.11),pt(-1,.13),pt(-.84,.29),pt(-.73,.21),
                      pt(-.68,.46),pt(-.61,.49),pt(-.44,.35),
                      pt(-.43,.72),pt(-.18,.78),pt(-.05,.63),
                      pt(.12,.84),pt(.28,.52),pt(.35,.32),
                      pt(.53,.53),pt(.68,.34),pt(.69,.18),
                      pt(.85,.32),pt(.98,.10),pt(1,-.14)],6)
        base=smooth([pt(1,-.14),pt(.33,-.18),pt(.32,-.04),pt(-.16,-.21),
                     pt(-.42,-.28),pt(-.87,-.2),pt(-1,-.11)],7)
        panel(crown+base[1:-1],46,deep if not red else ink,4)
        g.stroke(crown,[1,3.6,4,3.2,1],47,4,gold)
        for u,v in [(-.68,0),(-.34,.11),(-.04,.27),(.32,.05),(.65,-.02)]:
            for j in range(-2,3):
                x0,y0=pt(u,v-.19)
                x1,y1=pt(u+.138*j,v+.29-.061*j*j)
                g.blade([(x0,y0,.3,48),((x0+x1)*.5,(y0+y1)*.5,2,51),(x1,y1,.2,47)],lit,gold,edge)
        g.stroke(base,[.4,2,2,.3],47,2.3,pale)

    end('山水 · 迎风松')
    # Streams of reflected light, with one junk on the lower reach.
    for i,(a,b,y) in enumerate([(-321,297,-551),(-165,225,-565),(-337,-49,-588),
          (-364,-74,-631),(-287,298,-661),(-224,163,-692),(-129,87,-713),
          (-80,216,-642),(-132,-52,-604),(135,337,-600),(95,279,-617)]):
        brush([(a,y),(a+(b-a)*.4,y+11),(a+(b-a)*.6,y-12),(b,y+3)],[.2,4,2,5,.3],12,pale if i%3 else gold)
    for a,b,y in [(-295,-169,-673),(60,216,-679),(-86,65,-698),(192,306,-636),(-322,-208,-605)]:
        line([(a,y),(a*.5+b*.5,y+2),(b,y)],[.2,3,.2],17,gold)
    x=17
    line([(x,-619),(x,-493)],3,29)
    g.blade([(17,-501,6,31),(4,-502,5,31),(-22,-495,.1,21)],gold,pearl)
    # Battened sails with shallow camber and two taut stays.
    g.plate([(10,-506),(0,-534),(-42,-542),(-51,-594),
             (-27,-589),(-10,-601),(8,-595),(1,-575),(18,-533),(10,-506)],
             lambda x,y:26+5*bump(x,y,-23,-567,20,36),pale,edge,4,5)
    g.plate([(25,-524),(43,-545),(66,-555),(77,-592),
             (59,-585),(42,-599),(26,-597),(36,-561),(28,-542),(25,-524)],27,lit,edge,4,5)
    for a,b,y in [(-9,8,-531),(-26,6,-547),(-38,6,-562),(-46,7,-579),(31,49,-548),(32,61,-564),(29,71,-580)]:
        brush([(a,y),(a+8,y+5),(b-7,y-1),(b,y)],1.4,31,bronze)
    line([(-87,-606),(15,-508),(96,-605)],1.3,19,pale)
    g.plate([(-101,-591),(-45,-612),(59,-612),(109,-589),
             (100,-607),(87,-626),(58,-632),(5,-634),(-60,-635),(-75,-624),
             (-84,-619),(-94,-607),(-101,-591)],32,rock,edge,4,6)
    brush([(-101,-590),(-57,-615),(68,-615),(109,-588)],[1,5,5,1],34,pale)
    brush([(-82,-617),(-48,-624),(60,-628),(90,-615)],[.4,2,2,.4],33,gold)
    for j in range(4):
        x0=16-15*j
        y0=-643-17*j
        brush([(x0-62,y0),(x0+12,y0+7),(x0+27,y0-9),(x0+74,y0+3)],[.1,3,1,.1],19,gold)

    end('山水 · 一叶归帆')
    # The swallows cross the open lacquer beyond the horse's outstretched hoof.
    for x,y,t in [(345,511,1),(451,440,.58),(292,613,.43)]:
        def wing(p):
            g.blade([(x+t*u,y+t*v,t*w,z) for u,v,w,z in p],gold,pearl,bronze)
        wing([(-64,-11,.1,15),(-25,1,8,26),(7,8,12,30),(24,9,8,28),(45,6,.1,20)])
        wing([(-57,23,.1,19),(-21,2,5,28),(7,7,2,32)])
        wing([(9,9,9,31),(-11,41,16,30),(-39,57,10,26),(-102,76,.2,10)])
        wing([(12,8,6,33),(-6,-28,14,29),(-30,-43,9,26),(-74,-60,.2,10)])
        g.dot(x+24*t,y+10*t,29,3*t,3*t,jet)
        wing([(-6,16,.1,28),(-41,36,5,29),(-77,49,.1,12)])
        wing([(-6,-3,.1,30),(-32,-23,4,28),(-65,-34,.1,12)])
    for x,y,scale in [(-553,367,.84),(428,356,.78),(310,413,.69),(-585,455,.5)]:
        if hypot(x,y)>698:continue
        brush([(x-69*scale,y),(x-17*scale,y-2),(x+17*scale,y+14),(x+66*scale,y+8)],[.2,4,.2],15)
    for x,y in [(226,624),(418,531),(-506,468),(-669,271)]:
        g.blade([(x-16,y,.1,12),(x,y,5,20),(x+16,y,.1,12)],gold,pale)
        g.blade([(x,y-18,.1,12),(x,y,5,20),(x,y+18,.1,12)],gold,pale)
    end('飞燕 · 逐风')

def trim(parent,red,gem):
    lib['bezel'](parent,red)
    rim=next(o for o in parent.children if o.name.startswith('龙纹座'))
    rim.name='马纹座 · 双弦边'
    del rim['dragon']
    g=Mesh()
    moves=sorted(atan2(j*y,i*x) for i in (-1,1) for j in (-1,1) for x,y in [(2,1),(1,2)])
    for a in moves:
        x,y=.756*cos(a),.756*sin(a)
        for z,r,h,mat in [(.494,.019,.013,edge),(.500,.016,.011,pale),(.507,.011,.009,gem)]:
            g.bead((x,y,z),r,h,mat,20,9)
    g.finish('马走日 · 八方宝钉',parent)['落点数']=len(moves)
    frontier(parent,red)
    g=Mesh()
    for i in range(8):
        a=i*tau/8-pi/2
        def wind(path,mat):

            sweep(g,a,path,mat,14)
        wind([(-350,-61,1),(-198,-7,12),(-107,101,19),(23,70,13),
            (143,43,12),(64,-81,12),(-7,-35,11),(-42,-10,9),(1,30,8),(16,-2,1)],gold)
        wind([(-232,-77,1),(-122,-37,13),(-83,47,11),(14,41,1)],pale)
        wind([(-100,-61,1),(50,-125,11),(142,73,17),(317,46,1)],gold)
        wind([(45,-79,1),(152,-49,11),(200,63,10),(393,74,1)],pale)
        wind([(152,-74,1),(278,-3,21),(316,41,13),(410,31,1)],gold)
    g.finish('腰纹 · 回风',parent)

def letter(parent,red,glyph='马'):
    cu=bpy.data.curves.new(glyph,'FONT')
    cu.body,cu.font,cu.resolution_u=glyph,bpy.data.fonts.load('C:/Windows/Fonts/STXINWEI.TTF',check_existing=True),5
    cu.align_x,cu.align_y='CENTER','CENTER'
    o=bpy.data.objects.new('新魏 · '+glyph,cu)
    parent.users_collection[0].objects.link(o)
    o.parent=parent
    bpy.context.view_layer.update()
    cu.size=(.675 if glyph=='马' else .626)/max(o.dimensions.x,o.dimensions.y)
    cu.extrude=.010
    cu.bevel_depth,cu.bevel_resolution=.0031,2
    cu.materials.append(pale)
    bpy.context.view_layer.objects.active=o
    o.select_set(True)
    bpy.ops.object.convert(target='MESH')
    o.select_set(False)
    def center(i):
        v=[k.co[i] for k in o.data.vertices]
        return (max(v)+min(v))/2
    o.location=(-center(0),-center(1),.494)

def update():
    bpy.ops.object.select_all(action='DESELECT')
    for p in [p for p in s.objects if p.get('horse_study')]:
        c=p.users_collection[0]
        for o in list(p.children):bpy.data.objects.remove(o,do_unlink=True)
        bpy.data.objects.remove(p,do_unlink=True)
        if not c.objects:bpy.data.collections.remove(c)
    for red in (True,False):
        tag='朱 · 马 | 赤兔' if red else '墨 · 马 | 乌骓'
        c=bpy.data.collections.new(tag)
        s.collection.children.link(c)
        p=bpy.data.objects.new(tag,None)
        c.objects.link(p)
        p.location=(0 if red else 1.84,Y,0)
        p.empty_display_type='CIRCLE'
        p.empty_display_size=.82
        p['horse_study']=True
        p['纹样']=tag[-2:]
        p['直径_mm']=32.8
        source=next(q for q in s.objects if q.get('纹样')=='双龙拱珠' and ('帅' in q.name)==red)
        for body in source.children:
            if not body.name.startswith(('漆胎','字心')):continue
            clone=body.copy()
            clone.data=body.data.copy()
            c.objects.link(clone)
            clone.parent=p
        gem=m['点翠 | 松石' if red else '点红 | 石榴']
        trim(p,red,gem)
        portrait(p,red,gem)
        if red:
            letter(p,red)
            character=next(o for o in p.children if o.name.startswith('新魏'))
        else:
            clone=character.copy()
            c.objects.link(clone)
            clone.parent=p
    def shoot(prefix,name,target,delta,lens):
        cam=next((o for o in s.objects if o.type=='CAMERA' and o.name.startswith(prefix)),None)
        if not cam:
            cam=bpy.data.objects.new(prefix+' · '+name,bpy.data.cameras.new(name))
            s.camera.users_collection[0].objects.link(cam)
        cam.location=Vector(target)+Vector(delta)
        cam.rotation_euler=(-Vector(delta)).to_track_quat('-Z','Y').to_euler()
        cam.data.lens=lens
        return cam
    s.camera=shoot('07','赤兔与乌骓',(.92,Y,.29),(.76,-5.58,9),90)
    shoot('08','赤兔',(0,Y,.30),(.11,-2.2,5.72),110)
    shoot('09','乌骓',(1.84,Y,.30),(-.11,-2.2,5.72),110)
    shoot('10','风纹',(.92,Y,.30),(.6,-9.97,3.2),91)
    shoot('11','龙马',(.92,-.92,.28),(1.5,-6,14.6),82)
    shoot('12','飞马过关',(0,Y+.488,.50),(0,-.77,4.37),105)
    shoot('13','关山行舟',(1.84,Y-.407,.50),(-.15,-1.35,4.29),102)
    s.render.resolution_x,s.render.resolution_y=1920,1180
    bpy.context.view_layer.objects.active=None
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'scene.blend'),compress=True)
if __name__=='__main__':
    update()









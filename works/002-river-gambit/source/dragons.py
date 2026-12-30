"""Apply the twin-dragon study to the saved six-piece scene or the current study.
Local coordinates span the unwrapped bezel. x = arc length, y = radius offset.
All dimensions below (except the turned blanks) are thousandths of a scene unit.
"""
import bpy, runpy
from math import sin,cos,pi,tau,hypot,sqrt
from mathutils import Vector
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
Mesh = runpy.run_path(str(ROOT/'source'/'geometry.py'))['Mesh']
s = bpy.context.scene
mats = bpy.data.materials
gold, pale, edge, shade = (mats[n] for n in ('花丝 | 赤金','棋字 | 香槟金','边口 | 旧金','嵌槽 | 焦茶'))
def newmetal(name,rgb,metal,rough):
    if name in mats:return mats[name]
    m=mats.new(name)
    m.use_nodes=True
    b=m.node_tree.nodes.get('Principled BSDF')
    m.diffuse_color=(*rgb,1)
    b.inputs['Base Color'].default_value=m.diffuse_color
    b.inputs['Metallic'].default_value=metal
    b.inputs['Roughness'].default_value=rough
    return m
sun = newmetal('龙骨 | 鎏金',(1,.509,.113),.69,.31)
amber = newmetal('鳞下 | 琥珀金',(.46,.152,.023),.74,.34)
ivory = newmetal('龙牙 | 月白金',(1,.86,.52),.48,.26)
ebony = newmetal('龙睛 | 玄晶',(.008,.002,.001),.15,.24)
R = 610.
H = 488.
def smooth(path, n=9):
    # Piecewise cubic Bezier brush strokes.
    out=[path[0]]
    assert (len(path)-1)%3==0
    for i in range(0,len(path)-1,3):
        for j in range(1,n+1):
            f=j/n
            u=1-f
            out.append(tuple(a*u**3+3*b*f*u*u+3*c*f*f*u+d*f**3
                             for a,b,c,d in zip(*path[i:i+4])))
    return out

def lerp(seq,t):
    if isinstance(seq,(int,float)):return seq
    u=t*(len(seq)-1)
    i=min(int(u),len(seq)-2)
    return seq[i]+(seq[i+1]-seq[i])*(u-i)

class Carving(Mesh):
    def __init__(self,mirror=1,red=True):
        super().__init__()
        self.mirror=mirror
        self.red=red
    def xyz(self,x,y,z):
        a=x/R
        return (self.mirror*(R+y)*sin(a)/1000,(R+y)*cos(a)/1000,(H+z)/1000)
    def dot(self,x,y,z,r,h,m,steps=16):
        self.bead(self.xyz(x,y,z),r/1000,h/1000,m,steps,max(6,steps//2))
    def stroke(self,pts,width,z,depth,mat,sides=8):
        # The width and relief of a sweep may taper independently.
        start=len(self.verts)
        for i,(x,y) in enumerate(pts):
            t=i/(len(pts)-1)
            x0,y0=pts[max(i-1,0)]
            x1,y1=pts[min(i+1,len(pts)-1)]
            ds=max(.01,hypot(y1-y0,x1-x0))
            nx,ny=(y1-y0)/ds,(x0-x1)/ds
            w,h,d=lerp(width,t),lerp(z,t),lerp(depth,t)
            for j in range(sides):
                a=j*tau/sides
                l=w*cos(a)
                self.verts.append(self.xyz(x+nx*l,y+ny*l,h+d*sin(a)))
        self.join(start,len(pts),sides,False,mat)
        self.face(tuple(range(start,start+sides)),mat)
        self.face(tuple(reversed(range(len(self.verts)-sides,len(self.verts)))),mat)
        if self.mirror<0:
            for i in (-1,-2): self.faces[i]=self.faces[i][::-1]
    def brush(self,p,w,z,d,m=gold,n=9):
        self.stroke(smooth(p,n),w,z,d,m)
    def done(self,name,parent):
        # Reflect winding as well as coordinates. Beads already have world normals.
        o=self.finish(name,parent)
        o['dragon']=True
        return o
    def join(self,start,n,s,loop,m):
        first=len(self.faces)
        super().join(start,n,s,loop,m)
        if self.mirror<0 and not loop and self.sweeping:
            for i in range(first,len(self.faces)):self.faces[i]=self.faces[i][::-1]
    sweeping=True
    def bead(self,*args):
        self.sweeping=False
        super().bead(*args)
        self.sweeping=True

# Each section describes (arc, radius offset, half-width, ridge height).
# The bevel has a narrow polished crest, two broad planes, and patinated flanks.
copper=newmetal('龙鬃 | 暗赤铜',(.30,.068,.014),.63,.37)
recess=newmetal('龙首 | 沉金',(.115,.024,.006),.48,.39)
fire=newmetal('龙舌 | 朱珐琅',(.66,.025,.008),.25,.25)
gullet=newmetal('龙口 | 深绛',(.063,.0018,.003),.12,.42)
iris_green=newmetal('龙目 | 孔雀绿',(.025,.64,.43),.21,.23)
iris_red=newmetal('龙目 | 琥珀红',(1,.145,.018),.21,.23)

def cut(g,knots,mat=sun,shine=gold,wall=amber,relief=.68,steps=5):
    # A cubic spine through control stations with a peaked, closed section.
    pts=[]
    for i in range(len(knots)-1):
        a,b,c,d=(knots[max(0,i-1)],knots[i],knots[i+1],knots[min(i+2,len(knots)-1)])
        for j in range(steps):
            t=j/steps
            pts.append(tuple(y+(z-y)*t*t*(3-2*t)+.42*t*(1-t)*((z-x)*(1-t)-(w-y)*t)
                             for x,y,z,w in zip(a,b,c,d)))
    pts.append(knots[-1])
    shape=[(1,.90),(.984,.59),(.85,.36),(.18,.035),(.03,0),
           (-.12,.023),(-.88,.39),(-1,.65),(-.99,1.1),(0,1.71)]
    colors=[wall,mat,mat,shine,shine,mat,wall,wall,wall,wall]
    n=len(shape)
    start=len(g.verts)
    for i,(x,y,r,h) in enumerate(pts):
        a,b=pts[max(i-1,0)],pts[min(i+1,len(pts)-1)]
        u,v=b[0]-a[0],b[1]-a[1]
        width=max(r,.22)/max(.001,hypot(u,v))
        d=max(1.2,min(h+1,r*relief+1))
        for l,e in shape:
            g.verts.append(g.xyz(x+v*width*l,y-u*width*l,h-d*e))
        if i:
            off=start+(i-1)*n
            for j,m in enumerate(colors):
                k=(j+1)%n
                f=(off+j,off+n+j,off+n+k,off+k)
                g.face(f[::g.mirror],m)
    g.face(tuple(range(start,start+n))[::g.mirror],wall)
    g.face(tuple(range(len(g.verts)-n,len(g.verts)))[::-g.mirror],wall)

def head(g,gem):
    b=g.brush
    def c(knots,*args,**kwargs):
        cut(g,knots,*args,**kwargs)
    # Broad neck joining the mandible to the shoulder. Multiple swept layers
    # leave channels of copper visible between ridges of the mane.
    c([(235,0,12,21),(330,1,78,57),(406,3,79,56),(500,-2,58,48),(587,1,24,28)],
      amber,sun,copper)
    locks=[
        [(330,28,28,64),(413,37,28,57),(505,17,22,50),(582,32,13,39),(671,104,.4,9)],
        [(372,14,24,64),(470,2,33,59),(527,-33,25,56),(596,-39,16,40),(676,-13,.3,21)],
        [(351,-14,31,68),(417,-29,35,72),(510,-80,24,51),(568,-89,12,28),(614,-76,.4,7)],
        [(325,-29,23,72),(399,-61,31,66),(453,-106,15,44),(524,-123,.4,10)],
        [(313,-34,19,65),(343,-73,20,58),(358,-108,12,34),(400,-131,.2,9)]]
    for i,p in enumerate(locks):
        c(p,amber,sun,recess)
        c([(x,y+3,w*.74,h+5) for x,y,w,h in p],gold if i%2 else sun,pale,copper)
    # Antlers have forked tines above and below a long, elevated crown beam.
    c([(351,37,19,63),(425,63,15,75),(487,75,13,69),(555,69,11,60),
       (641,80,8,47),(717,128,.5,19)],gold,ivory,copper,1.55)
    for p in [
      [(444,67,12,73),(476,94,10,72),(489,121,7,58),(480,131,.3,45)],
      [(521,71,12,63),(566,93,9,61),(581,117,6,50),(604,130,.6,27)],
      [(604,75,11,55),(653,47,8,40),(697,53,.3,16)]]:
        c(p,pale,ivory,amber,1.5)
    # Flaring pointed ear and incised inner fold.
    c([(328,10,15,64),(385,24,22,77),(440,43,10,62),(493,39,.4,32)],gold,pale)
    c([(357,14,1,78),(389,25,10,81),(450,41,.3,64)],copper,amber,recess)
    # Recessed enamel mouth and lower-jaw mass.
    c([(118,-29,2,11),(173,-30,39,16),(242,-22,36,24),(303,-25,22,32)],gullet,gullet,ebony)
    c([(96,-60,1,18),(129,-79,22,48),(173,-87,24,53),(247,-64,25,56),
       (309,-23,34,60),(349,8,11,37)],gold,pale,copper,1.14)
    c([(109,-73,4,43),(159,-103,15,37),(226,-97,9,30),(296,-67,.3,9)],sun,gold)
    c([(130,-81,4,45),(163,-112,11,29),(211,-128,.4,8)],gold,pale)
    c([(209,-88,7,45),(244,-103,14,34),(280,-124,7,21),(319,-127,.4,6)],sun,pale)
    c([(274,-31,9,30),(225,-43,12,33),(157,-57,10,30),(107,-30,.3,19)],fire,fire,gullet)
    # Interlocking upper and lower canines with individual roots.
    for x,y,dx,dy,r in [(121,18,21,-64,16),(165,14,12,-30,10),(192,13,13,-25,8),
                        (217,11,10,-18,7),(243,8,3,-13,6),
                        (169,-72,-10,41,12),(204,-65,-6,24,9),(233,-56,-9,17,7)]:
        c([(x,y,r*.7,35),(x-2,y+dy*.22,r,46),(x+dx*.32,y+dy*.68,r*.62,50),
           (x+dx,y+dy,.4,41)],ivory,ivory,edge,1.12)
    # Heavy cheekbones. Layered cheek plates sweep past the temples.
    c([(206,20,19,38),(256,20,55,63),(324,10,68,73),(396,0,42,62),(464,-28,1,36)])
    c([(248,-2,14,63),(290,-21,30,68),(341,-46,22,65),(402,-91,.4,33)],gold,pale,copper)
    c([(258,-24,8,60),(295,-58,15,58),(321,-103,.4,16)],sun,pale)
    c([(280,-7,6,70),(351,2,20,83),(391,-4,13,70),(467,-38,.4,45)],sun,pale,copper)
    c([(279,-7,1,76),(333,-16,8,82),(414,-53,.4,61)],pale,ivory,amber)
    # Short, muscular muzzle with a flared nostril, raised lip and nose folds.
    c([(91,32,13,40),(123,40,42,72),(170,34,32,64),(219,40,40,76),
       (263,18,28,67)],sun,gold,copper,1.27)
    c([(84,36,3,42),(101,14,17,73),(140,12,12,76),(186,16,14,72),
       (231,13,10,75),(262,-6,8,67),(268,-23,.5,51)],gold,pale,copper,1.32)
    c([(82,30,1,55),(90,55,16,81),(115,65,19,85),(146,61,13,71),(170,42,.2,56)],gold,pale)
    c([(94,41,1,76),(107,48,9,86),(125,47,8,84),(141,38,.3,74)],ebony,shade,recess)
    c([(92,33,1,70),(118,35,5,84),(151,29,.3,73)],pale,ivory)
    for x,h in [(155,70),(184,81),(210,86)]:
        c([(x-12,22,1,h-1),(x+4,42,7,h+4),(x,60,7,h),(x-11,75,.4,h-13)],gold,pale,copper)
    # Long nasal whisker sweeping behind the brow, a finer chin filament below.
    b([(131,26),(77,22),(55,106),(117,110),(155,113),(191,75),(222,96)],
        [6,5,4,4,2,.3],[86,41,18,25],[6,5,4],pale,13)
    b([(141,-74),(87,-76),(82,-122),(138,-118),(170,-114),(178,-147),(255,-125)],
        [6,5,4,4,2,.3],[50,32,16],[6,5,3],pale)
    # Almond-shaped undercut socket. The eye glints through the downturned
    # brow rather than sitting on top of it.
    c([(226,13,1,78),(262,14,18,85),(299,25,25,87),(327,47,15,82),
       (355,59,.3,66)],recess,ebony,recess,.48)
    c([(235,10,1,79),(264,-6,7,86),(304,4,7,90),(348,43,.5,79)],pale,ivory,copper)
    eye=iris_green if g.red else iris_red
    g.dot(287,18,85,21,6,gold,24)
    g.dot(287,18,87,17.5,7,eye,24)
    c([(281,1,.3,91),(282,14,6.6,97),(284,31,.2,94)],ebony,ebony,ebony,.4)
    g.dot(278,13,96,2.4,1.3,ivory,10)
    # The brow breaks up into three high knife-like crests.
    c([(215,21,2,84),(246,19,12,99),(282,44,15,106),(319,77,18,107),
       (369,95,12,94),(427,130,.4,59)],sun,pale,copper,1.55)
    c([(238,23,4,94),(251,51,16,94),(275,81,13,82),(286,122,.4,44)],gold,pale,copper,1.3)
    c([(265,47,6,101),(298,80,13,96),(329,112,7,79),(337,132,.3,44)],sun,pale,copper)
    c([(301,41,1,95),(352,65,8,88),(397,56,.3,78)],pale,ivory,edge)
    c([(208,55,4,88),(211,85,9,73),(189,103,.4,37)],sun,gold,copper)

def trunk(g):
    # A deep first arch and a shallower recoil into the tail.
    # Both sets of claws open toward the calligraphy. Phase and amplitude,
    # not a reflection of the radial axis, differentiate the two coils.
    peak=879 if g.red else 914
    def axis(x):
        t=(x-peak)/240
        onset=min(1,max(0,(x-451)/210))
        amp=(53+7*cos((x-918)*pi/620)) if g.red else (54-5*cos((x-918)*pi/444))
        return amp*cos(pi*(t+.038*t*t))*onset*onset*(3-2*onset)
    def thick(x):
        return 61-32*((x-427)/1292)**1.6
    def at(x,v):
        dy=(axis(x+1)-axis(x-1))/2
        h=thick(x)*v/sqrt(1+dy*dy)
        return x-h*dy,axis(x)+h
    def height(x,v):
        return min(12,(x-492)*.25)+thick(x)*.72*sqrt(max(0,1-v*v))
    xs=[427+1292*i/172 for i in range(173)]
    g.stroke([at(x,0) for x in xs],[thick(x) for x in xs],
             [min(12,(x-492)*.25) for x in xs],[thick(x)*.72 for x in xs],sun,16)
    # Belly bands, inlaid scale rows and swept dorsal fins.
    for v,c,w in [(-.89,gold,5),(-.67,copper,4),(-.56,pale,2.6),(.87,gold,4)]:
        g.stroke([at(x,v) for x in xs[15:]],w,[height(x,v) for x in xs[15:]],4,c,7)
    for i in range(29):
        x=545+i*39
        for j in range(3):
            a=x+(j%2)*19
            vs=[-.58+.482*(j+t/8) for t in range(9)]
            xx=[a+20*sin(pi*t/8)**1.07 for t in range(9)]
            p=[at(t,v) for t,v in zip(xx,vs)]
            h=[height(t,v) for t,v in zip(xx,vs)]
            g.stroke(p,4.4,h,3.5,copper,6)
            g.stroke([at(t-5,v) for t,v in zip(xx,vs)],2.8,[z+2 for z in h],3.8,pale,6)
        # Each fin grows out of the spine, with swept rather than upright tips.
        if i%2==0 and x>600:
            knots=[]
            for a,v,w,z in [(0,.68,12,25),(20,1.02,11,20),(49,1.44,1,11)]:
                u,r=at(x+a,v)
                knots.append((u,min(r,130),w,z))
            cut(g,knots,gold,pale,copper)
    # Tail spurs follow the last distinct turn, ending short of the small jewel.
    tip=axis(1680)
    for path,w in [
        ([(1660,tip),(1718,0),(1754,-105),(1855,-43)],24),
        ([(1684,tip),(1761,56),(1793,-49),(1857,14)],18),
        ([(1670,tip),(1707,82),(1786,22),(1822,112)],16),
        ([(1686,tip),(1740,0),(1716,-98),(1798,-119)],12)]:
        pts=smooth(path,9)
        cut(g,[(x,r,w*max(.016,1-(i/9)**1.65),38-30*(i/9)**2)
               for i,(x,r) in enumerate(pts)],sun,pale,amber,steps=2)
    # Clenched elbows, broad palms and hooked talons in the two recesses.
    for x,k,size in [(peak,1,1),(peak+446,-1,.89)]:
        def arm(points,m=gold,h=pale,w=copper):
            cut(g,[(x+k*u*size,v,r*size,z) for u,v,r,z in points],m,h,w,1.03,5)
        arm([(-40,51,18,49),(-25,27,34,67),(24,12,24,56),(56,-9,21,51),
             (28,-31,18,50),(-1,-57,21,54),(-29,-68,21,46),(-54,-74,2,26)])
        arm([(-49,64,3,50),(-32,37,13,71),(13,20,10,66),(47,1,.4,55)],sun,pale)
        arm([(14,-49,7,59),(45,-36,11,57),(82,-9,9,37),(116,-11,.4,12)],sun,gold)
        arm([(23,-35,8,52),(62,-50,10,46),(94,-37,.4,21)],gold,pale)
        # Knuckle, finger and talon articulated separately.
        for a,b,c,d,e,f in [(-30,-49,-86,-24,-107,-55),(-46,-58,-103,-61,-105,-87),
                              (-41,-76,-83,-99,-73,-122),(-17,-82,-33,-115,-7,-127),
                              (3,-68,37,-87,27,-112)]:
            arm([(-17,-62,14,49),(a,b,13,57),((a+c)/2,(b+d)/2,11,54),(c,d,8,45)])
            arm([(c+(a-c)*.25,d+(b-d)*.25,8,52),(c,d,8,50),
                  (c+(e-c)*.82,d+(f-d)*.36,5,42),(e,f,.25,25)],ivory,ivory,edge)

def bezel(parent,red):
    g=Mesh()
    base=mats['朱方 | 枣漆' if red else '墨方 | 玄漆']
    # Annular inset extending inwards over the original rim.
    profile=[(.459,.477,base),(.750,.477,base),(.752,.483,edge),(.743,.488,base),
             (.724,.488,base),(.48,.488,base),(.464,.488,base),(.459,.477,base)]
    start=len(g.verts)
    for j,(r,h,m) in enumerate(profile):
        a=len(g.verts)
        g.verts.extend((r*cos(i*tau/160),r*sin(i*tau/160),h) for i in range(160))
        if j:
            for i in range(160):
                k=(i+1)%160
                g.face((a-160+i,a-160+k,a+k,a+i),m)
    for r,h,w,d,m in [(.807,.079,.008,.009,edge),(.815,.114,.007,.007,pale),
                      (.807,.131,.007,.006,gold),(.807,.335,.007,.006,gold),(.815,.352,.008,.009,pale),
                      (.798,.431,.009,.008,edge),(.76,.478,.013,.012,gold),(.748,.487,.005,.006,pale),
                      (.460,.487,.011,.012,gold),(.438,.482,.004,.004,pale)]:
        g.band(r,h,w,d,m,160)
    g.finish('龙纹座 · 双弦边',parent)['dragon']=True

def pearls(parent,gem):
    g=Carving()
    for x,r in [(0,65),(pi*R,39)]:
        g.dot(x,0,5,r+12,29,gold,36)
        g.dot(x,0,10,r+5,32,amber,32)
        g.dot(x,0,18,r,r*.75,gem,36)
        for i in range(20):
            a=tau*i/20
            g.dot(x+(r+9)*cos(a),(r+9)*sin(a),16,4.4,5,pale,8)
        for k in (-1,1):
            for j in (-1,1):
                g.brush([(x,k*(r+10)),(x+26*j,k*(r+17)),(x+18*j,k*(r+35)),(x+30*j,k*(r+41))],
                        [5,8,.2],7,[10,9,4],gold)
            g.dot(x,k*(r+32),6,10,9,pale)
    g.done('宝珠 · 上下同心',parent)

def update():
    # Offset the river sun into the gap between the pieces for the pair study.
    river=bpy.data.objects['金线 · 远山归雁']
    if not river.get('pair_sun'):
        for v in river.data.vertices[-48*9:]:
            v.co.x+=.92
            v.co.y-=.04
        river['pair_sun']=True
    pieces=[o for o in s.objects if o.type=='EMPTY' and '纹样' in o]
    assert len(pieces)==6
    for p in pieces:
        col=p.users_collection[0]
        if p['纹样'] not in ('卷云','双龙拱珠'):
            col.hide_render=True
            col.hide_viewport=True
            continue
        red='帅' in p.name
        for o in list(p.children):
            if (o.get('dragon') and '龙 ·' in o.name) or o.name.startswith(('面纹 · 卷云','滚边 · 金线')):
                bpy.data.objects.remove(o,do_unlink=True)
            elif o.name.startswith('新魏') and p['纹样']=='卷云':
                o.scale.xy=(.77,.77)
                o.location.x*=.77
                o.location.y*=.77
        p.name=col.name=('朱 · 帅 | 双龙拱珠' if red else '墨 · 将 | 双龙拱珠')
        p['纹样']='双龙拱珠'
        p.location=(0 if red else 1.84,.92,0)
        gem=mats['点翠 | 松石' if red else '点红 | 石榴']
        if not any(o.name.startswith('龙纹座') for o in p.children):
            bezel(p,red)
            pearls(p,gem)
        for mirror,side in [(-1,'左'),(1,'右')]:
            g=Carving(mirror,red)
            trunk(g)
            g.done(side+'龙 · 鳞甲与爪',p)
            g=Carving(mirror,red)
            head(g,gem)
            g.done(side+'龙 · 首与须角',p)
    def shoot(prefix,name,loc,center,lens):
        cam=next((o for o in s.objects if o.type=='CAMERA' and o.name.startswith(prefix)),None)
        if cam is None:
            cam=bpy.data.objects.new(prefix,bpy.data.cameras.new(name))
            s.camera.users_collection[0].objects.link(cam)
        cam.name=prefix+' · '+name
        cam.location=Vector(loc)+Vector((0,1.84,0))
        cam.rotation_euler=(Vector(center)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
        cam.data.lens=lens
        return cam
    s.camera=shoot('01','双龙帅将',(2.2,-6.5,9.3),(.92,-.92,.29),90)
    shoot('03','帅 · 双龙拱珠',(.14,-2.77,5.87),(0,-.92,.35),108)
    shoot('04','龙首与宝珠',(.04,-1.57,3.05),(0,-.395,.51),103)
    shoot('05','将 · 藏锋',(2.3,-3.67,5.65),(1.84,-.92,.31),110)
    s.render.resolution_x,s.render.resolution_y=1920,1180
    bpy.context.view_layer.update()
    runpy.run_path(str(ROOT/'source'/'clouds.py'),run_name='__main__')

if __name__=='__main__':
    update()


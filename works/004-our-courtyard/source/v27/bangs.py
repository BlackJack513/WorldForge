# Continuous swept sections. U is the width axis of a lock, V points out of its surface.
# Each guide uses millimetres in head space. Elliptic backs give the locks real volume in profile.
def strand(points,col=hair,side=1,depth=.32,front=(0,-1,0),ink='a598ba',fine=True):
 # Arc gently away from the lips when viewed across the bridge of the nose.
 def around(x,y,z):
    return y+smooth((abs(x)-42)/13)*smooth((-z-12)/25)*smooth((91+z)/27)*smooth((-y-42)/21)*9.5
 ctr=[V((side*x*.001,around(x,y,z)*.001,z*.001,w*.001)) for x,y,z,w in points]
 n=len(ctr)-1; counts=9 if fine else 6;N=20 if fine else 12
 base=len(vs);gleam=[];edges=[[],[]];edgesizes=[];highsizes=[]
 guide=V((front[0]*side,front[1],front[2])).normalized()
 prev=None
 for j in range(n*counts+1):
    u=j/counts;q=sample(ctr,u);p=V(q[:3]);r=max(.00007,q[3]*(1-.24*smooth((-p.z-.006)/.101))*(1-.35*smooth((u/n-.83)/.17)))
    d=V((sample(ctr,min(n,u+.01))-sample(ctr,max(0,u-.01)))[:3]).normalized()
    w=d.cross(guide).normalized()
    if prev is not None:
        along=(prev-d*d.dot(prev)).normalized()
        if w.dot(along)<0:w=-w
        w=along.lerp(w,.12).normalized()
    v=w.cross(d).normalized()
    prev=w
    # Round the front, taper the two edges to a soft blade.
    for i in range(N):
        a=tau*i/N;f=sin(a)
        h=f*(1.08-.08*f*f) if f>0 else .64*f
        vs.append(p+r*(cos(a)*w+depth*h*v))
        if j:
            m=base+j*N+i;l=base+j*N+(i+1)%N
            face((m-N,m,l,l-N),col if i<N//2 else cold,True)
    t=u/n
    for i,sign in enumerate([-1,1]):
        edges[i].append(p+w*(.943*r*sign)+v*(depth*.36*r))
    edgesizes.append(max(.00003,min(r*.18,.00033*(.38+.62*sin(pi*t)**.57))))
    gleam.append(p+r*(w*(.26+.17*sin(5*t))+v*depth*.97))
    highsizes.append(min(r*.13,.00011+.00078*sin(pi*t)**1.6))
 face(tuple(base+i for i in range(N)),cold)
 face(tuple(len(vs)-1-i for i in range(N)),col)
 if fine:
    for E in edges:lock(E[::2]+[E[-1]] if len(E)%2==0 else E[::2],edgesizes[::2]+[.00012] if len(E)%2==0 else edgesizes[::2],ink,.89,6)
    lock(gleam[::2],highsizes[::2],'fffdfd',.85,6)

piece('fringe','雪色中分 · 发旋')
# Curves break the outline of the low crown and roll over the temples.
for s in [-1,1]:
 for i in range(4):
    a=[-6,20,49,64][i]
    strand([(0,-29,143,4),(31,-36+a*.66,137-i*2,12),(63,-52+a,107,21),(95,-47+a,66,23),(102,-36+a*.84,9,18),(100,-25+a,-51,13),(112,9+a,-104,14),(135+a*.61,34+a,-162-i*9,7),(162+a*.76,31+a,-164-i*9,.1)],[hair,pearl,hair,cold][i],s,.67,(.8,-.57,0),'b1a5bc',i in (0,2))
 # Two crossing locks between the ears and the cheeks
 strand([(14,-28,138,7),(59,-53,119,20),(87,-61,65,19),(92,-59,3,14),(90,-58,-42,13),(73,-68,-90,11),(62,-97,-143,8),(78,-118,-189,5),(71,-131,-232,.14)],hair,s,.53,(.38,-1,0))
 strand([(74,-47,76,9),(85,-58,24,13),(78,-62,-31,13),(68,-65,-78,11),(58,-94,-139,7),(66,-112,-176,5),(98,-110,-221,1.8),(102,-102,-245,.08)],pearl,s,.45,(.37,-1,0))
 strand([(30,-73,118,5),(62,-85,74,14),(80,-78,26,14),(85,-68,-13,10),(75,-73,-38,8),(56,-80,-51,.09)],hair,s,.43)
 strand([(72,-70,68,7),(80,-77,18,9),(81,-73,-19,6),(68,-81,-43,4),(49,-81,-49,.12)],pearl,s,.43)
 strand([(46,-70,108,3),(65,-67,71,9),(74,-70,25,12),(79,-72,-14,6),(69,-78,-38,.1)],'Hfdfaff',s,.48)
 # Fine asymmetric curls floating off the main mass.
 for j,path in enumerate([
 [(74,8,86,7),(104,-11,50,6),(123,-25,12,4),(136,-28,-8,3),(153,-18,-15,1.6),(171,2,-9,.1)],
 [(84,5,91,6),(111,0,33,7),(125,-5,-21,4),(141,-6,-41,2.6),(165,2,-45,1.2),(175,4,-32,.1)],
 [(68,52,103,7),(99,69,68,10),(126,39,19,6),(128,44,-29,3.5),(107,32,-59,3),(113,24,-88,2),(137,60,-110,.1)],
 [(90,35,54,10),(108,31,1,9),(119,32,-46,7),(145,39,-79,4),(177,42,-91,2.6),(194,38,-80,1.8),(199,30,-68,.1)]]):
    if j==1 and s==-1 or j==0 and s==1:continue
    strand([(x,y,z-(s+1)*j*2,w) for x,y,z,w in path],pearl,s,.72,ink='766688')
# Parting, with a shadow tucked behind both roots.
for s in [-1,1]:
 strand([(0,-70,128,1),(13,-85,123,6),(35,-96,97,8),(49,-99,59,8),(52,-99,18,.1)],deep,s,.68,ink='c3b7d2')
 strand([(0,-52,137,.45),(19,-73,132,8),(50,-82,103,14),(79,-70,69,19),(92,-62,24,16),(87,-67,-18,11),(62,-82,-48,.1)],pearl,s,.46,(.31,-1,0))
# Sculpted fringe. Tips are placed individually to leave the upper lash readable.
piece('fringe','刘海 · 眉间长短层')
strand([(-4,-73,128,1),(-24,-91,114,12),(-45,-96,80,21),(-54,-99,45,15),(-59,-99,18,6),(-60,-94,4,2.3),(-55,-90,-11,.08)],hair,depth=.36)
strand([(-6,-81,124,1),(-21,-95,99,9),(-35,-105,61,16),(-41,-108,32,11),(-40,-106,10,5),(-34,-100,-6,.1)],pearl)
strand([(-9,-87,119,2),(-19,-100,89,12),(-20,-108,48,13),(-15,-112,18,9),(-8,-113,-7,5),(9,-111,-27,.12)],hair)
strand([(1,-70,131,1),(25,-96,111,13),(43,-103,76,16),(56,-98,46,12),(60,-94,22,7),(62,-91,9,4),(65,-86,-4,.09)],pearl,depth=.38)
strand([(3,-76,128,2),(17,-96,110,11),(25,-106,79,17),(32,-108,46,10),(39,-108,21,6),(50,-99,-7,.1)],hair)
strand([(-1,-81,125,1),(9,-101,102,14),(13,-112,72,17),(15,-114,40,13),(14,-113,14,9),(11,-114,-6,5),(5,-113,-23,.1)],cold)
strand([(-4,-82,120,.7),(2,-99,112,9),(7,-114,86,16),(8,-119,55,17),(10,-120,29,11),(15,-120,12,6),(18,-116,-5,.13)],pearl,depth=.34)
strand([(-4,-85,124,1),(-12,-105,98,11),(-13,-118,66,14),(-12,-122,37,15),(-4,-126,13,12),(6,-123,-9,6),(20,-111,-23,.12)],pearl,depth=.39)
strand([(-7,-88,120,.1),(-14,-108,93,2.7),(-17,-120,58,3.2),(-13,-125,23,2.7),(-8,-127,-1,1.4),(7,-123,-16,.1)],hair)
strand([(2,-113,83,.12),(2,-122,57,1.6),(9,-127,29,1.9),(18,-124,17,1.3),(26,-118,13,.1)],hair,ink='cebfde')
# Single cowlick with a finer counter-curve.
strand([(-4,-74,122,.2),(-15,-61,155,5.2),(-10,-54,176,5.6),(5,-49,187,4.8),(18,-46,188,3.1),(27,-42,183,2.6),(30,-40,176,.1)],pearl,depth=.74,ink='645174')


# Lay a small veil across the temples and round off the separation between part and crown.
for s in (-1,1):
 strand([(-4,-73,124,.4),(14,-80,118,6),(35,-87,96,9),(54,-88,67,8),(67,-82,35,6),(70,-78,9,3.5),(68,-82,-11,.1)],hair,s,.63,ink='c2b4d6')
 strand([(17,-65,129,1),(33,-76,117,6),(57,-70,90,10),(72,-67,59,10),(79,-66,28,8),(74,-69,8,.3)],hair,s,.43,ink='c5bcd5')
 strand([(1,-68,131,.4),(12,-78,129,1.8),(32,-81,118,2.2),(51,-82,98,2.1),(71,-79,69,.18)],pearl,s,.54,ink='c6b7dc')
 strand([(80,-64,16,3),(86,-67,-22,6),(79,-72,-45,4),(69,-76,-57,2.6),(51,-72,-63,.1)],pearl,s,.49)

 # Fine parting under the veil, filling the gap in a rotated profile.
 strand([(4,-59,126,2),(26,-74,114,9),(44,-87,85,16),(58,-87,52,14),(62,-85,24,9),(65,-85,1,.2)],hair,s,.72,ink='d5cbdf')
 strand([(43,-76,98,2),(57,-70,76,11),(72,-60,53,13),(82,-52,21,9),(86,-49,2,.2)],cold,s,.78,ink='c2b4cc')

# Split locks trace the crown in three dimensions, separating just before the temple.
for s in [-1,1]:
 strand([(4,-67,131,1),(34,-78,114,5),(69,-78,82,6),(87,-71,43,5),(94,-61,-4,4),(89,-58,-46,2),(72,-64,-73,.08)],pearl,s,.46,ink='baadcb')
 strand([(22,-60,132,1),(55,-65,111,6),(93,-51,70,10),(104,-44,4,8),(105,-45,-49,6),(95,-59,-89,4),(82,-78,-108,.15)],hair,s,.49,(.32,-1,0),'bfb5cf')
 strand([(2,-58,139,.3),(31,-80,126,2),(65,-87,99,3.4),(91,-74,49,2.1),(105,-60,13,1.1),(114,-46,3,.12)],pearl,s,.68,ink='a195b8')
 strand([(88,-46,41,4),(101,-48,-15,7),(95,-57,-61,8),(70,-80,-98,6),(56,-102,-127,3.1),(56,-115,-154,1.3),(67,-122,-170,.06)],hair,s,.38,ink='c5b9d2')
 strand([(61,-30,104,1),(102,-15,65,3),(116,4,12,3.9),(110,10,-62,3),(116,16,-92,2),(147,24,-109,1.6),(172,26,-100,.08)],pearl,s,.49,ink='a698b9')
 strand([(95,8,30,3),(105,8,-21,4),(115,18,-57,5),(139,16,-91,4.4),(163,12,-104,2.4),(183,6,-97,1.4),(193,4,-83,.09)],pearl,s,.55,ink='9787a7')
# Fine curved part across the fringe.
strand([(-6,-80,124,.3),(-21,-101,96,2.5),(-26,-111,53,3.4),(-23,-116,19,2.7),(-12,-122,-7,1.5),(8,-117,-23,.12)],pearl,depth=.59,ink='bfb2cb')
strand([(1,-88,120,.4),(-7,-109,90,3),(1,-122,54,3.9),(15,-124,25,2.9),(27,-118,17,1.4),(35,-116,15,.12)],pearl,depth=.46,ink='c7bad6')

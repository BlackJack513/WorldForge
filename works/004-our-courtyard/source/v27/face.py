load('portrait')
piece('head','霜角与发冠')
ball(0,.028,.024,.111,.104,.118,cold,56)
ball(0,.009,.057,.105,.103,.095,hair,72)
for s in [-1,1]:
 # Broad pearly plates taper into recurved tips.
 C=[(.084,.022,.069),(.104,.034,.098),(.104,.047,.122),(.099,.052,.15),(.081,.048,.174),(.085,.037,.192),(.105,.024,.21)]
 R=[.032,.034,.031,.024,.014,.007,.00035]
 def horn(u,a):
    p=sample(C,u);d=(sample(C,min(6,u+.015))-sample(C,max(0,u-.015))).normalized()
    axis=V((0,1,0)).cross(d).normalized();b=d.cross(axis)
    r=sample([(v,0,0) for v in R],u)[0]*(1+.059*cos(a*5)+.075*((u*1.5)%1))
    pt=p+r*(axis*cos(a)+b*sin(a))
    return (s*pt.x,pt.y,pt.z)
 n=len(vs)
 for j in range(100):
    for i in range(30):
        a=tau*i/30;u=j/16.5
        vs.append(horn(max(0,min(6,u+.041*cos(3*a+u)*sin(pi*u/6))),a))
        if j:
            m=n+j*30+i;l=n+j*30+(i+1)%30
            face((m-30,l-30,l,m)[::s],['Hd3c8e1','Hfaf7ff','Hfffbff'][min(2,j//18)],False)
 for j in range(1,10):
    u=j/1.65
    line([horn(u+.038*cos(3*a+u),a) for a in (tau*i/30 for i in range(31))],.00067,'96849f')
def tress(P,R,c,flat=.52,side=1,detail=True):
 lock([(side*x,y,z) for x,y,z in P],R,c,flat,14)
load('bangs')
piece('head','六瓣结和耳坠')
# Interwoven white knot over ink shadows.
def rosette(r,coat='45324e'):
 # Six overlapping folded ribbons, alternating under and over their neighbours.
 for c,w,depth in [(coat,.176,0),('fffaff',.106,-.116)]:
    for i in range(6):
        a=i*tau/6+.2
        pts=[(.213,-.125),(.213,.152),(.213,.51),(.127,.722),(-.066,.82),(-.305,.79),(-.477,.62),(-.491,.437),(-.48,.337)]
        P=[V((r*(x*cos(a)-z*sin(a)),r*(depth+.035*cos(j*.78)),r*(z*cos(a)+x*sin(a)))) for j,(x,z) in enumerate(pts)]
        lock(P,[w*r]*len(P),c,.88,12)
def plait(x,y,z,r,theta=0,coat='45324e'):
 n=len(vs);rosette(r,coat)
 for i in range(n,len(vs)):vs[i]=tuple(V((x,y,z))+Z(theta)@V(vs[i]))
# A folded ribbon, outlined around each loop and tucked underneath the adjacent turn.
for i in range(6):
    az=i*tau/6-.24
    R=.028
    P=[(.218,-.127),(.218,.271),(.192,.59),(.064,.794),(-.178,.843),(-.386,.8),(-.548,.655),(-.616,.427),(-.568,.223)]
    def spin(x,z,d):return V((.127,-.062,.027))+Z(.64)@V((R*(x*cos(az)-z*sin(az)),R*d,R*(x*sin(az)+z*cos(az))))
    for d,r,c in [(0,.166,'432f44'),(-.105,.099,'fff9ff')]:
        lock([spin(x,z,d+.122*sin(.46+j*.86)) for j,(x,z) in enumerate(P)],[R*r]*9,c,.74,14)
# The pendant hangs from the knot's lower lobe.
for h in range(2):
    ring(.13,-.059,-.004-h*.011,.0041,.00083,edge,(.48,-1,0),1.36)
ring(.13,-.059,-.026,.0057,.00127,'492e42',(.48,-1,0),1.04)
bead((.13,-.059,-.026),.0033,thread)
lock([(.13,-.059,-.032),(.13,-.052,-.04),(.13,-.052,-.063),(.13,-.052,-.077)],[.0016,.0034,.0057,.006],silver,.69,14)
for i in [-1,0,1]:
    lock([(.13,-.059,-.032),(.13+i*.0027,-.058,-.041),(.13+i*.005,-.057,-.063),(.13+i*.0055,-.056,-.077)],[.00061,.00072,.00081,.00068],edge if i else pearl,.86)
lock([(.129,-.05,-.034),(.119,-.04,-.048),(.135,-.046,-.058)],[.0006,.0019,.0003],silver,.81)
for s,k in [(1,'L'),(-1,'R')]:
 piece('locks'+k+'0','飘发分束')
 for i in range(11):
    a=(i+.15)/10.2;v=sin(3.6*i+.5*s)
    x=.15*a
    P=[(.062*a,.037,.105),(.104*a,.122-.065*a,.038),(.118*a,.134-.067*a,-.084),(x+.018*v,.141-.051*a,-.188),(.19*a+.019*sin(i),.149-.042*a,-.308),(.203*a+.053*v,.127+.016*v,-.411),(.156*a-.041*v,.132+.02*v,-.528+.072*a),(.171*a+.052*sin(i),.149+.039*sin(i),-.655+.087*a+.062*v),(.193*a+.066*v,.135+.039*v,-.729+.127*a+.075*v),(.168*a+.05*v,.108+.039*v,-.763+.138*a+.079*v)]
    R=[.015,.025,.023,.023,.021,.016,.011,.008,.004,.00019]
    tress(P,R,[hair,cold,pearl,'Hece8f7',deep][i%5],.79,s,False)
    lock([(s*(x+.009),y+.76*r,z) for (x,y,z),r in zip(P,R)],[.001,.0014,.0015,.0012,.001,.00093,.00084,.0008,.00058,.0001],pearl,.72)
 for j in range(3):
    a=.014*j
    tress([(.075,.051,.066),(.113,.068,-.055),(.158+a,.089,-.116-a),(.21+a,.097,-.171-a*3),(.218+a,.092,-.226-a*3),(.195+a,.092,-.257-a*3),(.154+a,.093,-.291-a*3),(.148+a,.091,-.332-a*3),(.189+a,.078,-.363-a*3)],[.011,.014,.015,.012,.01,.009,.008,.004,.0001],[hair,cold,pearl,deep][j],.5,s)


# Long overlapping S curls cross the back. Each strand has a fine rim on both sides.
for s,k in [(1,'L'),(-1,'R')]:
 piece('locks'+k+'0','交叠卷发')
 for i in range(5):
    a=.022*i;f=.09*i
    P=[(a*.38,.082,.123),(a*.8,.132-.24*a,.04),(.025+a,.149-.32*a,-.087),(.078+a,.173-.36*a,-.195),(.081+1.36*a,.185-.67*a,-.27-f*.25),(.04+a,.194-.32*a,-.339-f*.21),(-.028+a,.215-.35*a,-.411-f*.32),(-.072+a,.234-.31*a,-.49-f*.33),(-.051+a,.245-.05*a,-.569-f*.31),(.038+a,.251,-.62-f*.39),(.084+a,.266,-.675-f*.41),(.079+a,.263,-.716-f*.42),(.03+a,.24,-.724-f*.41),(.003+a,.238,-.702-f*.41)]
    R=[.017,.027,.026,.023,.017,.016,.017,.019,.016,.012,.01,.006,.003,.00013]
    if s<0:P=[(x+.022,y-.026,z+.021*sin(j*.7)) for j,(x,y,z) in enumerate(P)]
    tress(P,R,[pearl,hair,cold,hair,pearl][i],.57,s,False)
    for side in [-1,1]:
        lock([(s*(x+side*.77*r),y+.39*r,z) for (x,y,z),r in zip(P,R)],[min(.00069,.14*r) for r in R],'b3a6c6' if side==1 else 'ffffff',.91,6)

load('waves')
